# Know your bill before you touch it (exercise 1)

You can't cut a bill you haven't read. So first you measure. You change no code in this exercise.

The context is in [the README one folder up](../README.md): the frituur, the six kinds of question, and how the bill is worked out. Read it first.

Work in this folder, with Phoenix running:

```bash
cd exercises/exercise1
```

## Steps

1. Ask one question through each door, and read what the assistant did and what it cost:

   ```bash
   uv run frituur ask "How much is a large fries?"
   uv run frituur ask 'Complaint about order 17280: "My fries were cold when the delivery arrived."' --job complaint
   uv run frituur ask "How much commission did we pay the delivery app for October 2026?" --job rita
   ```

2. Run the baseline. It takes two to three minutes and costs about $0.10:

   ```bash
   uv run eval run --label baseline
   ```

   Mine came out at $338 per month one day and $390 three days later, with 132 and 133 of the 135 answers passed. Same code, same questions. The same assistant does not cost the same twice, so yours will differ too. If the report says the bill does not count, read the answer that failed before you do anything else.

3. Fill in the bill table in `results.md`. Then answer these, with the report and two or three traces in Phoenix:

   - Which line is the biggest? Is that because one question is expensive, or because there are many?
   - How many model calls does a price lookup take? Which of them does the customer need?
   - The report has a column `thinking tokens`. Which kinds think the most? Which of them have something to think about?
   - Read `frituur/assistant.py`. Two things in it were added later, one for a feature and one after an incident. What does each one cost, and what does it buy?

4. Now the important one. Write down every way you can think of to make this bill smaller, in the ideas table in `results.md`. Theory is fine: you don't have to know how to build it yet. For each idea, write which line of the bill it hits and what it could break. Aim for five.

   Keep this list. Exercise 3 starts from it.

Stuck? Read `hints.md`.
