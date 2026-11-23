# Three savings, and one change that did not pay (exercise 3)

The complaints are done. The rest of the bill is yours.

Work in this folder, with Phoenix running:

```bash
cd exercises/exercise3
```

This folder starts where exercise 2 ended. The desk is built (`frituur/desk.py`) and the complaints go to it. Everything else is still today's agent. If your own desk worked, nothing changes for you. If it didn't, you are back on track.

## Your goal

**Three changes that bring the bill down and still count, and one change that sounded good and did not pay.**

That last one is not a consolation prize. Knowing what does not work, with the numbers, is what you bring back to your own project.

## Steps

1. Run the bill you start from. Two to three minutes:

   ```bash
   uv run eval run --label start
   ```

   Mine came out at $274 per month. The complaints line went from about $78 to about $6. Where is the money now?

2. Take your list of ideas from exercise 1 (`../exercise1/results.md`). You have seen two patterns work now, so add what they make you think of:

   - Code where there is one right answer, a model where it takes reading.
   - Thinking only where there is something to think about.

3. Pick one. A good first pick is a big line of the bill with an idea that could cut a lot of it. A bad first pick is a clever idea on a line of $11.

4. Then work the same way, every time:

   - **One change.** Write in `results.md` what you expect it to do to the bill and to the quality, before you run it.
   - **Measure.** While you build, run one kind on its own, that's quick:

     ```bash
     uv run eval run --label <what-you-changed> --kind lookup lookalike
     ```

     For a bill you need every question:

     ```bash
     uv run eval run --label <what-you-changed>
     uv run eval compare
     ```

     `eval compare` puts your last run next to the last one before it on the same questions: which questions flipped, and what every line of the bill did.
   - **Keep it or put it back.** Two runs of the same assistant can differ by 10% or more (remember the two baselines of exercise 1). A saving smaller than that is not a saving yet, so run it a second time. And a saving that breaks the bar is not a saving at all.

The lowest bill that counts wins. `hints.md` has leads if your list runs dry.

## Debrief (20 minutes)

Write your final bill in `results.md`, with the three changes you kept. And bring the change that did not pay to the discussion: what you expected, what you measured, and why you think it went that way.
