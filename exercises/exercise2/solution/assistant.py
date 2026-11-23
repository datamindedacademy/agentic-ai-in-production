"""The assistant after exercise 2: complaints go to the desk, one agent answers everything else.

Reference solution. To try it: cp solution/assistant.py solution/desk.py frituur/

answer() is what the website, the complaint form and Rita's app call. This is the file
you change in this lab. The one rule: every model call goes through run_agent(), so
that it is on the bill.
"""

from datetime import datetime

from frituur import config, desk
from frituur.agent import SYSTEM_PROMPT, AgentResult, run_agent

CHECKER_PROMPT = """You check an answer of the frituur's assistant before it is sent. Reply OK, or NOT OK with one
sentence. Not OK: it shares a customer's phone number or email, it guesses an allergen, or it is rude."""


def answer(question: str, job: str, **trace) -> AgentResult:
    """Answer one question.

    job says who is asking: "customer" (the website chat), "complaint" (the complaint
    form) or "rita" (Rita and her staff). Only the complaints get their own path.
    trace is passed on to run_agent(), so the model calls show up under this question in Phoenix.
    """
    if job == "complaint":
        return desk.handle(question, **trace)  # one model call, the rest is code (frituur/desk.py)
    # Added in February, for "are you open right now?".
    now = datetime.combine(config.TODAY, datetime.now().time()).isoformat(timespec="milliseconds")
    result = run_agent(question, f"Current time: {now}\n\n{SYSTEM_PROMPT}", **trace)
    if result.error:
        return result
    # Added in March, after a customer got a wrong allergen answer: a second call checks every answer.
    check = run_agent(f"Question: {question}\n\nAnswer: {result.answer}", CHECKER_PROMPT, tools=[], **trace)
    result.checker = check.answer
    result.add(check)
    return result
