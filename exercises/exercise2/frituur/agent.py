"""The agent: a model that can call tools, in a loop.

Every agent, however fancy, comes down to this loop:

    1. send the conversation to the model
    2. did it ask for tools? run them, add their results to the conversation, go to 1
    3. no tools asked for? then its message is the answer

agno (https://docs.agno.com) runs that loop. run_agent() asks one question with a
system prompt, a list of tools and a thinking setting, and returns the answer with
what it cost.

Every model call in this lab goes through run_agent(), so every call is on the bill.
"""

import asyncio
import logging
import time
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

from agno.agent import Agent
from agno.exceptions import StopAgentRun
from agno.models.openai.like import OpenAILike
from agno.run.base import RunStatus

from frituur import config, tracing
from frituur.tools import TOOLS

PROMPT_PATH = Path(__file__).parent / "system_prompt.md"

# How much the model may think before it answers: OpenRouter's `reasoning` request field
# (https://openrouter.ai/docs/guides/best-practices/reasoning-tokens). Pass one of these
# as run_agent(..., reasoning=...). None leaves the model's default, and this model thinks
# by default. A budget is {"max_tokens": 500}.
THINKING_OFF = {"enabled": False}


def _day(d: date) -> str:
    return f"{d:%A} {d.day} {d:%B %Y} ({d.isoformat()})"  # Sunday 1 November 2026 (2026-11-01)


def _last_seven_days(today: date) -> str:
    """'Tuesday 27 October 2026' and so on: models are bad at working out weekdays."""
    return "\n".join(f"- {_day(today - timedelta(days=n))}" for n in range(1, 8))


def load_system_prompt() -> str:
    """The system prompt, from system_prompt.md. Write {today} or {last_seven_days}
    in it, and they're filled in with the frituur's date (config.TODAY)."""
    prompt = PROMPT_PATH.read_text().strip()
    return prompt.replace("{today}", _day(config.TODAY)).replace("{last_seven_days}", _last_seven_days(config.TODAY))


SYSTEM_PROMPT = load_system_prompt()

TOO_MANY_STEPS = "(the agent stopped: too many steps)"

# agno logs every provider error and every failing tool call, with a stack trace.
# They're expected here: run_agent() returns them in result.error, or sends them to
# the model, and the CLI shows them once.
logging.getLogger("agno").disabled = True  # not setLevel: agno resets the level on every run


@dataclass
class Step:
    """One tool call: which tool, with which arguments, and what it returned."""

    tool: str
    arguments: dict
    result: str


@dataclass
class AgentResult:
    """Everything about answering one question: the answer, how the agent got there,
    and what it cost."""

    question: str
    answer: str
    steps: list[Step] = field(default_factory=list)
    model: str = config.MODEL
    seconds: float = 0.0
    model_calls: int = 0
    input_tokens: int = 0  # all input tokens, the cached ones included
    cache_read_tokens: int = 0  # the part of the input the provider had cached: billed at about a tenth
    output_tokens: int = 0  # all output tokens, the thinking included
    reasoning_tokens: int = 0  # the part of the output that was thinking
    cost: float = 0.0  # in USD, as billed by OpenRouter
    checker: str = ""  # what the checker call said about this answer, if there was one
    error: str | None = None
    trace_id: str | None = None
    span_id: str | None = None

    def add(self, other: "AgentResult") -> None:
        """Put another model call (a checker, a classifier) on this question's bill."""
        for name in ("model_calls", "input_tokens", "cache_read_tokens", "output_tokens", "reasoning_tokens",
                     "cost", "seconds"):
            setattr(self, name, getattr(self, name) + getattr(other, name))


class _Model(OpenAILike):
    """agno's model for any OpenAI-compatible endpoint, plus the step limit: at most
    config.MAX_STEPS model calls per question, a guard rail against runaway costs.
    agno has none: its tool_call_limit doesn't stop a model that keeps asking for
    tools, and a tool hook never sees a tool the model made up. run_agent()
    makes a new model for every question, so the count starts at zero."""

    model_calls: int = 0

    async def ainvoke(self, *args, **kwargs):
        if self.model_calls >= config.MAX_STEPS:
            raise StopAgentRun(TOO_MANY_STEPS)
        self.model_calls += 1
        return await super().ainvoke(*args, **kwargs)


def run_agent(
    question: str,
    system_prompt: str = SYSTEM_PROMPT,
    tools: list = TOOLS,
    reasoning: dict | None = None,
    metadata: dict | None = None,
    session_id: str | None = None,
) -> AgentResult:
    """Answer one question. tools=[] is one model call without tools.

    If Phoenix is running, the whole run is one trace; metadata (e.g. the run
    label and question id) is attached to it so you can filter on it."""
    if not config.API_KEY:
        raise SystemExit("No API key found. Copy exercises/.env.example to exercises/.env and fill in LLM_API_KEY.")
    agent = Agent(
        model=_Model(
            id=config.MODEL,
            base_url=config.BASE_URL,
            api_key=config.API_KEY,
            max_tokens=config.MAX_TOKENS,  # per model call
            timeout=120,  # seconds per try, and the client tries three times: a call that hangs ends as an error
            extra_body={**_provider_routing(), **({"reasoning": reasoning} if reasoning else {})},
        ),
        system_message=system_prompt,  # sent as is: agno adds nothing to it
        tools=tools,
        telemetry=False,  # agno sends usage data to agno by default
    )
    started = time.perf_counter()
    with tracing.agent_span(question, metadata, session_id, system_prompt) as span:
        run = asyncio.run(_arun_for(agent, question, session_id))
        stopped = run.content == TOO_MANY_STEPS
        m = run.metrics
        result = AgentResult(
            question=question,
            answer=TOO_MANY_STEPS if stopped else run.content or "(the model returned nothing)",
            # from the messages, not run.tools: agno empties that when the step limit stops a run
            steps=[Step(s.tool_name, s.tool_args or {}, str(s.content)) for s in run.messages or [] if s.role == "tool"],
            model_calls=agent.model.model_calls,
            input_tokens=m.input_tokens if m else 0,
            cache_read_tokens=(m.cache_read_tokens or 0) if m else 0,
            output_tokens=m.output_tokens if m else 0,
            reasoning_tokens=(m.reasoning_tokens or 0) if m else 0,
            cost=(m.cost or 0.0) if m else 0.0,
            trace_id=span.trace_id,
            span_id=span.span_id,
        )
        if run.status == RunStatus.error and not stopped:  # network errors, rate limits, prompt too long...
            result.error, result.answer = result.answer, ""
            span.set_error(result.error)
        span.set_output(result.answer)
    result.seconds = round(time.perf_counter() - started, 1)
    return result


async def _arun_for(agent: Agent, question: str, session_id: str | None):
    try:
        return await agent.arun(question, session_id=session_id)
    finally:
        # Close the model's connection while this event loop still runs. Left open, it
        # gets closed later on another question's loop, and prints "Event loop is closed".
        if agent.model.async_client is not None:
            await agent.model.async_client.close()


def _provider_routing() -> dict:
    """Extra request fields that pin the OpenRouter provider (see config.PROVIDER)."""
    if not config.PROVIDER or "openrouter.ai" not in config.BASE_URL:
        return {}
    return {"provider": {"order": [config.PROVIDER], "allow_fallbacks": False}}
