"""The complaint desk, rebuilt (exercise 2): rules in code, judgement in the model.

Answering a complaint takes four things:

    1. the order                          -> get_order(), code
    2. what the complaint is about        -> the model: this takes reading
    3. the refund rule and the amount     -> decide(), code
    4. a short, friendly reply            -> the model, in the same call as 2

get_order() and decide() are written and tested (uv run pytest). handle() is yours.
"""

import json
import re

from frituur.agent import AgentResult, run_agent
from frituur.tools import query_database


def get_order(order_id: int) -> dict | None:
    """The channel, the lines and the total value of one order."""
    rows = json.loads(query_database(
        f"SELECT channel, product, quantity, unit_price_eur FROM sales WHERE order_id = {int(order_id)}"))["rows"]
    if not rows:
        return None
    return {"order_id": int(order_id), "channel": rows[0][0],
            "lines": [{"product": p, "quantity": q, "unit_price_eur": u} for _, p, q, u in rows],
            "order_value_eur": round(sum(q * u for _, _, q, u in rows), 2)}


def decide(order: dict, kind: str, items: list[str]) -> tuple[str, float]:
    """The refund rules of the house rules, in code. Returns the decision and the amount in EUR.

    kind is what the complaint is about: "item" (a wrong or missing item, named in items),
    "food" (cold or soggy), "late", or "other".
    """
    price = {line["product"].lower(): line["unit_price_eur"] for line in order["lines"]}
    if kind == "item":  # refund the items that are on the order
        amount = round(sum(price.get(str(i).lower(), 0) for i in items), 2)
        return ("refund", min(amount, order["order_value_eur"])) if amount else ("none", 0.0)
    if kind in ("food", "late") and order["channel"] == "delivery_app":
        return "voucher", round(order["order_value_eur"] / 2, 2)
    return ("remake", 0.0) if kind == "food" else ("none", 0.0)


# The offer in words, for the reply.
OFFER = {"refund": "a refund of EUR {amount:.2f}", "voucher": "a voucher of EUR {amount:.2f}",
         "remake": "to make it again for you", "none": "our apologies"}


def handle(question: str, **trace) -> AgentResult:
    """Answer one complaint. The question looks like: Complaint about order 17280: "My fries were cold."

    To do (README.md, exercise 2):
    1. Take the order number out of the question and call get_order().
    2. One model call without tools, run_agent(..., tools=[], **trace): give it the complaint and
       the order, and ask for JSON only: {"kind": ..., "items": [...], "reply": "..."}.
    3. decide() gives the decision and the amount.
    4. Put the reply in result.answer and end it with the line: DECISION: <decision> <amount>
    """
    raise NotImplementedError("exercise 2: write handle() in frituur/desk.py")
