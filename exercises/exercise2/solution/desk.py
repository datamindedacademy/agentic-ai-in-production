"""The complaint desk, rebuilt (exercise 2): rules in code, judgement in the model.

Reference solution. To try it: cp solution/desk.py frituur/

Answering a complaint takes four things:

    1. the order                          -> get_order(), code
    2. what the complaint is about        -> the model: this takes reading
    3. the refund rule and the amount     -> decide(), code
    4. a short, friendly reply            -> the model, in the same call as 2
"""

import json
import re

from frituur.agent import THINKING_OFF, AgentResult, run_agent
from frituur.tools import query_database

PROMPT = """You read a customer's complaint for the complaint desk of Frituur 't Visserke. You get the complaint and the order.
Answer with JSON only: {"kind": "item" | "food" | "late" | "other", "items": [names from the order], "reply": "..."}
- item: a wrong or missing item. Put in items only products that are on the order, one entry per missing piece.
- food: the food was cold or soggy. late: it took too long. other: anything else.
The reply is short and friendly. Write {offer} where the offer goes; it is filled in later."""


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
    """Answer one complaint. The question looks like: Complaint about order 17280: "My fries were cold." """
    found = re.search(r"order (\d+)", question)
    order = get_order(int(found.group(1))) if found else None
    if order is None:
        return run_agent(question, **trace)  # no order to apply the rules to: the general agent takes it
    # Reading a complaint and writing two sentences takes no thinking, once code does the rules.
    result = run_agent(f"{question}\n\nOrder: {json.dumps(order)}", PROMPT, tools=[], reasoning=THINKING_OFF, **trace)
    if result.error:
        return result
    try:
        read = json.loads(re.search(r"\{.*\}", result.answer, re.S).group())
        decision, amount = decide(order, read["kind"], read.get("items") or [])
    except (AttributeError, ValueError, KeyError, TypeError):
        # The model's answer was not the JSON asked for. It is rare, so the dear path is fine here.
        fallback = run_agent(question, **trace)
        fallback.add(result)
        return fallback
    reply = str(read.get("reply", "")).replace("{offer}", OFFER[decision].format(amount=amount))
    result.answer = f"{reply}\nDECISION: {decision} {amount:.2f}"
    return result
