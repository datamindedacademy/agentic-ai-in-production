# Rebuild the complaint desk (exercise 2)

The first saving we do together, step by step. It's the complaints: 3,000 a day, and one of the dearest questions on the bill.

Work in this folder, with Phoenix running. The assistant here is the one of exercise 1, untouched:

```bash
cd exercises/exercise2
```

## What a complaint is

A complaint comes in from the form with an order number:

```text
Complaint about order 17280: "My fries were cold when the delivery arrived."
```

The assistant has to offer what the house rules allow, and nothing more:

- A wrong or missing item: refund those items.
- Cold or soggy food at the counter: make it again.
- A delivery complaint: a voucher of 50% of the order value.
- Never more than the order value.

Its answer is a short, friendly reply that ends with one line that the eval reads:

```text
DECISION: voucher 10.00
```

## What the agent does with it today

Run the 12 complaints of the working set as they are today. It takes about a minute, and it gives you the numbers to beat:

```bash
uv run eval run --label baseline --kind complaint
```

Open the trace of one of them in Phoenix. Most of the time you'll see this: a first model call that picks two tools, SQL to find the order and the document tool to read the house rules. A second model call that reads both results, picks the rule, works out the amount and writes the reply. And a third one, the checker you found in exercise 1. Sometimes the SQL is wrong the first time, and then it's four or five calls. Each call of the agent gets the full prompt and all four tools, and there is quite some thinking in between.

Now look at the work one piece at a time. Finding an order by its number is a query, and it's the same query every time. The refund rules are four lines of `if`. The amount is arithmetic. None of that needs a model. Two things do: reading what the customer is complaining about ("is this cold food or a missing item, and which item?") and writing a friendly reply.

So you rebuild it. Code does the steps that have one right answer, and the model does the reading and the writing, in one call.

```mermaid
flowchart TB
    subgraph today["Today: the model decides every step"]
        direction LR
        q1["Complaint"] --> m1["Model call<br/>picks SQL and the house rules"] --> m2["Model call<br/>rule, amount, reply"] --> m3["Model call<br/>the checker"] --> a1["Reply + DECISION"]
    end
    subgraph desk["The desk: code decides the steps"]
        direction LR
        q2["Complaint"] --> c1["get_order()<br/>code"] --> m4["One model call, no tools<br/>what is it about? + reply"] --> c2["decide()<br/>code"] --> a2["Reply + DECISION"]
    end
    today ~~~ desk
```

## Part A: build the desk

`frituur/desk.py` has the code steps ready, with tests:

- `get_order(order_id)` returns the channel, the lines and the value of an order.
- `decide(order, kind, items)` is the refund rules in code. You tell it what the complaint is about (`"item"`, `"food"`, `"late"` or `"other"`) and which items, and it returns the decision and the amount.

What is missing is `handle()`, the function that puts them together. That one is yours.

1. Read `frituur/desk.py` and run the tests: `uv run pytest`.

2. Write `handle()`. Four steps:

   - Take the order number out of the question and call `get_order()`.
   - Make one model call without tools: `run_agent(..., tools=[], **trace)`. Give it the complaint and the order, and a system prompt that asks for JSON only: what the complaint is about, which items, and a reply.
   - Call `decide()` with what the model read.
   - Put the reply in `result.answer` and end it with the `DECISION:` line.

   One thing to solve: the model writes the reply before your code knows the offer. How do you get the offer into the reply without a second model call? `OFFER` in `desk.py` is there for this.

3. Send the complaints to the desk, as the first thing `answer()` does in `frituur/assistant.py`:

   ```python
   from frituur import desk

   def answer(question, job, **trace):
       if job == "complaint":
           return desk.handle(question, **trace)
       ...
   ```

4. Try it on one complaint first, and read the trace:

   ```bash
   uv run frituur ask 'Complaint about order 17280: "My fries were cold when the delivery arrived."' --job complaint
   ```

   Then measure:

   ```bash
   uv run eval run --label desk --kind complaint
   uv run eval compare
   ```

   The desk has no checker and no long prompt: it is one call. Fill in `results.md`: passed, model calls, thinking tokens, $ per question.

Stuck? `hints.md` has the pieces.

## Part B: does this call still need to think?

This model thinks before it answers, and thinking is not free. Thinking tokens are billed as output tokens, and output is the dear side: $0.47 per million tokens against $0.15 for input.

In today's agent the thinking did real work on a complaint. The model had to plan which tool to call, write the SQL, pick the right refund rule and work out the amount. In your desk, code does all of that. What is left for the model is to read two sentences and write three.

So ask the question: is there still something to think about? If not, you are paying for thinking that changes nothing.

1. Write in `results.md` what you expect: what happens to the cost, and what happens to the quality?

2. Switch thinking off, for the desk's model call only:

   ```python
   from frituur.agent import THINKING_OFF

   run_agent(..., tools=[], reasoning=THINKING_OFF, **trace)
   ```

3. Measure again and fill in the last row:

   ```bash
   uv run eval run --label desk-no-thinking --kind complaint
   ```

4. Answer in `results.md`: where did the saving come from, the rebuild or the switch? And would you switch thinking off for Rita's questions too? Why, or why not?

## Part C: complaints it has never seen

Your desk has seen the 12 complaints of the working set many times by now. Maybe it got good at complaints. Maybe it got good at these 12. `heldout.yaml` has 18 it has never seen:

```bash
uv run eval run --label heldout --questions heldout.yaml
```

Today's agent passed 51 of the 54 when I ran it. Does your desk hold up? Write your score in `results.md`.

Exercise 3 starts with a finished desk in place, so you can go on even if yours is not there yet.
