"""The assistant after the lab: every job gets the cheapest path that still does it well.

Reference solution. To try it: cp solution/assistant.py frituur/

What changed, against the assistant you started with:
- complaints still go to the desk (frituur/desk.py), as at the start of this exercise
- a price or the opening hours comes from code, but only when the code is sure
- other customer questions go to an agent with a short prompt and three tools. Thinking stays on: this
  agent thinks about 100 tokens per question, and without it allergen answers went wrong
- Rita's questions keep the general agent, thinking included: that is where thinking pays
- the timestamp is gone from the prompt (it broke the cache on every call) and so is the checker
  (it changed no answer, and its alarms were on answers that were right). In its place: a check in
  code that the customer agent looked something up
"""

import json
import re

from frituur import config, desk
from frituur.agent import AgentResult, run_agent
from frituur.tools import get_allergens, get_menu, read_document

CUSTOMER_PROMPT = """You answer customers of Frituur 't Visserke, a Belgian frituur, in the website chat. Be short and friendly.
- Prices and what is on the menu: get_menu.
- Allergens: always get_allergens. It works for menus too. Never guess an allergen.
- Opening hours, how the food is made (vegetarian? vegan?), refunds, renamed products: read the
  document; never guess a rule.
You have no business figures and you never share customer data. If you don't know, say so.
""" + f"Today is {config.TODAY:%A %-d %B %Y}.\n" + (  # the date, not the time: the same all day, so the cache holds
    # A short prompt about a Belgian frituur pulls the model to Dutch: 'Tartaarsaus' failed the allergen bar.
    "Answer in the language of the question: an English question gets an English answer. "
    "Write product names as they are on the menu.")

HOURS = ("Our opening hours: Monday closed. Tuesday to Thursday 11:30-14:00 and 17:00-22:00. "
         "Friday and Saturday 11:30-14:00 and 17:00-01:00. Sunday 11:30-14:00 and 17:00-22:00.")

# Every word the code path understands, besides the words of the product names.
KNOWN = set("""how much is are a an the what what's does do cost costs price of for you open opening closed close
    closing hours on until when time evening lunch monday tuesday wednesday thursday friday saturday sunday
    mondays tuesdays wednesdays thursdays fridays saturdays sundays""".split())


def code_path(question: str) -> str | None:
    """A price or the opening hours, without a model. None means: not sure, let the model answer."""
    text = question.lower()
    words = set(re.findall(r"[a-z0-9']+", text))
    menu = json.loads(get_menu())
    if words - KNOWN - {w for m in menu for w in m["name"].lower().split()}:
        return None  # a word or a number it does not understand: a date, an amount, a second product
    if re.search(r"\b(how much|price|cost|costs)\b", text):
        hits = [m for m in menu if set(m["name"].lower().split()) <= words]
        if len(hits) == 1:
            return f"{hits[0]['name']} costs EUR {hits[0]['price_eur']:.2f}."
    if re.search(r"\b(open|opening|closed|close|closing|hours)\b", text):
        return HOURS
    return None


def answer(question: str, job: str, **trace) -> AgentResult:
    """Answer one question. job is "customer", "complaint" or "rita"."""
    if job == "complaint":
        return desk.handle(question, **trace)
    if job == "customer":
        text = code_path(question)
        if text:
            return AgentResult(question, text)  # no model call: this answer is free
        result = run_agent(question, CUSTOMER_PROMPT, [get_menu, get_allergens, read_document], **trace)
        if result.steps or result.error:
            return result
        # An answer without a tool call is a guess. The general agent takes it: a guard in code, and free
        # when it does not fire.
        retry = run_agent(question, **trace)
        retry.add(result)
        return retry
    return run_agent(question, **trace)


if __name__ == "__main__":  # uv run python -m frituur.assistant, once this file is in frituur/
    assert code_path("How much is a large fries?") == "Fries large costs EUR 4.70."
    assert code_path("Are you open on Mondays?") == HOURS
    assert code_path("How much are 4 small fries?") is None  # a number: the model answers
    assert code_path("Are you open on 1 January?") is None  # a date
    assert code_path("How much is a Bicky Burger with Joppie sauce?") is None  # two products
    assert code_path("Which allergens are in the Bicky Menu?") is None
    print("code_path: ok")
