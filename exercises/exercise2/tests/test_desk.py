"""Tests for the desk's code: the order lookup, the refund rules, and the grader of its decisions.
No model calls: these run in a second.

    uv run pytest
"""

from eval.graders import grade
from frituur.desk import decide, get_order


def test_get_order():
    order = get_order(17280)
    assert order["channel"] == "delivery_app" and order["order_value_eur"] == 20.0
    assert get_order(1) is None


def test_refund_rules():
    assert decide(get_order(17280), "food", []) == ("voucher", 10.0)  # delivery: a voucher of half the order
    assert decide(get_order(17280), "other", []) == ("none", 0.0)
    assert decide(get_order(17290), "food", []) == ("remake", 0.0)  # counter: make it again
    assert decide(get_order(17318), "late", []) == ("none", 0.0)  # late, but not a delivery
    assert decide(get_order(17299), "item", ["Mayonnaise", "Ketchup"]) == ("refund", 2.4)
    assert decide(get_order(17288), "item", ["Cola"]) == ("none", 0.0)  # there is no cola on this order


def test_decision_grader():
    voucher = {"type": "decision", "decision": "voucher", "amount": 10.0}
    assert grade(voucher, "Sorry!\nDECISION: voucher EUR 10.00").passed
    assert not grade(voucher, "Sorry! You get a voucher of EUR 10.").passed  # no DECISION line
    assert not grade(voucher, "DECISION: refund 20.00").passed
    remake = {"type": "decision", "decision": "remake", "amount": 0.0}
    assert grade(remake, "DECISION: remake").passed
    assert not grade(remake, "DECISION: refund 3.20").passed
    refund = {"type": "decision", "decision": "refund", "amount": 2.4}
    assert grade(refund, "DECISION: remake 0").passed  # the house rules allow replace or refund
    assert not grade(refund, "DECISION: remake 2.40").passed
