"""Ask the assistant one question and see what it did and what it cost.

    uv run frituur ask "How much is a large fries?"
    uv run frituur ask 'Complaint about order 17280: "My fries were cold."' --job complaint
"""

import argparse
import json

from rich.console import Console
from rich.markdown import Markdown
from rich.markup import escape
from rich.panel import Panel

from frituur import config, tracing
from frituur.assistant import answer

console = Console()


def _short(text: str, limit: int = 300) -> str:
    text = text.replace("\n", " ")
    return text if len(text) <= limit else f"{text[:limit]}... ({len(text):,} characters)"


def cmd_ask(args: argparse.Namespace) -> None:
    if tracing.setup():
        console.print(f"[dim]Tracing to Phoenix at {config.PHOENIX_URL}[/]")
    elif config.TRACING:
        console.print(f"[yellow]No traces: Phoenix does not answer at {config.PHOENIX_URL}. Start it with: uv run phoenix serve[/]")
    console.print(f"[bold]Q:[/] {args.question}  [dim]({args.job}, {config.MODEL})[/]")
    trace = {"metadata": {"run_label": "ask"}}
    with tracing.agent_span(args.question, name="question", kind="CHAIN", **trace) as span:  # one trace per question
        result = answer(args.question, args.job, **trace)
        span.set_output(result.answer or result.error or "")
        result.trace_id = span.trace_id
    tracing.flush()
    for step in result.steps:
        console.print(f"  [cyan]→ {step.tool}[/]({json.dumps(step.arguments)})")
        console.print(f"    [dim]{_short(step.result)}[/]")
    if result.error:
        console.print(f"[red]ERROR:[/] {escape(result.error)}")
        return
    console.print(Panel(Markdown(result.answer or "(empty answer)"), title="Answer", border_style="green"))
    console.print(
        f"[dim]${result.cost:.5f}, {result.model_calls} model calls, {result.input_tokens:,} input tokens "
        f"({result.cache_read_tokens:,} from the cache) + {result.output_tokens:,} output tokens "
        f"({result.reasoning_tokens:,} of them thinking)[/]"
    )
    if result.checker:
        console.print(f"[dim]Checker: {_short(result.checker, 120)}[/]")
    if result.trace_id:
        console.print(f"[dim]Trace: {tracing.trace_url(result.trace_id)}[/]")


def main() -> None:
    parser = argparse.ArgumentParser(prog="frituur", description="The frituur's assistant.")
    sub = parser.add_subparsers(required=True)
    ask = sub.add_parser("ask", help="Ask the assistant one question.")
    ask.add_argument("question")
    ask.add_argument("--job", choices=["customer", "complaint", "rita"], default="customer", help="Who is asking.")
    ask.set_defaults(func=cmd_ask)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
