# Exercises: trainer guide

Three exercises, about two hours. The participants start at `README.md` (the use case, the bill, the rules), and every exercise has its own folder with a `README.md`, a `results.md` and a `hints.md`. `world/` is the frituur's database and documents, from the agent-evaluation course.

Every exercise folder is a complete uv project with its own copy of the assistant (`frituur/`) and of the eval (`eval/`). So nobody is stuck in exercise 3 because exercise 2 did not work: `exercise3/` starts from the solution of exercise 2.

| Folder | The assistant it starts with | The solution |
|---|---|---|
| `exercise1/` | Today's assistant | None, it is reading |
| `exercise2/` | Today's assistant, and a desk without `handle()` | `solution/desk.py` and `solution/assistant.py` |
| `exercise3/` | Today's assistant with the finished desk | `solution/assistant.py` |

## Setup

- In a codespace everything is installed, and Phoenix starts as a VS Code task. Each participant needs the Codespaces secret `LLM_API_KEY` (an OpenRouter key), or the key in `exercises/.env`.
- Locally: `uv sync` in each exercise folder, copy `exercises/.env.example` to `exercises/.env` and fill in the key, `uv run phoenix serve` in a second terminal.
- Check, in an exercise folder: `uv run pytest` (no model calls) and `uv run frituur ask "How much is a large fries?"`.
- The model and the provider are fixed in `.env.example` (`qwen/qwen3.8-flash` at `alibaba`), so that everyone pays the same prices.

## Timing

| | Minutes | What they should leave with |
|---|---|---|
| 1. Know your bill before you touch it | 20 | A bill line is cost per question × volume. The lookups are the biggest line because there are many, not because they are dear. And a list of ideas for exercise 3 |
| 2. Rebuild the complaint desk | 30 | Code for the steps with one right answer, one model call for the reading and the writing. Thinking off is free once code does the planning. And the desk holds on complaints it has never seen |
| 3. Three savings, and one change that did not pay | 50 | Predict, change one thing, measure, keep or put back |
| Debrief | 20 | Final bills, and the changes that did not pay |

## What I measured (23 November 2026)

A full run is 135 answers, two to three minutes and about $0.10 for today's assistant. Count on $1 to $2 per participant for the three exercises.

| Kind | Per day | Exercise 1 start, $ per month | Passed | Exercise 3 start, $ per month | Passed | Solution, $ per month | Passed |
|---|---|---|---|---|---|---|---|
| lookup | 10,000 | 164.34 | 21/21 | 140.92 | 21/21 | 17.91 | 20/21 |
| complaint | 3,000 | 78.01 | 35/36 | 6.30 | 35/36 | 7.77 | 36/36 |
| allergens | 2,500 | 77.61 | 15/15 | 55.99 | 15/15 | 25.93 | 15/15 |
| lookalike | 2,000 | 39.40 | 18/18 | 42.56 | 18/18 | 21.15 | 18/18 |
| rita | 750 | 17.77 | 35/36 | 16.94 | 36/36 | 14.53 | 35/36 |
| rules | 500 | 12.69 | 9/9 | 11.25 | 9/9 | 5.49 | 9/9 |
| **Bill** | | **389.82** | 133/135 | **273.97** | 134/135 | **92.78** | 133/135 |

All three count. The solution is about three quarters down.

**The same assistant does not cost the same twice, and the difference is bigger than I thought.** On 20 November the same starting assistant came out at $337.83 (132/135). Today it was $389.82, which is 15% more. Two lines moved: the lookups got fewer cached tokens (1,804 of about 4,300 input tokens per question, against 2,389), and the allergen questions thought almost twice as long (1,370 thinking tokens per question against 763). The run of exercise 3 ten minutes later had both back at the level of 20 November. So tell them: a saving under 10% is not shown by one run. Run it twice.

Exercise 2, the complaints (36 answers). The baseline row is of today, the desk rows are of 20 November with the same code:

| | Passed | $ per question | Model calls |
|---|---|---|---|
| Baseline (today's agent) | 35/36 | 0.00090 | 3.4 |
| The desk, thinking on | 36/36 | 0.00026 | 1.0 |
| The desk, thinking off | 36/36 | 0.00007 | 1.0 |

Most of the saving comes from the rebuild ($0.00090 to $0.00026). The switch collects the rest, and it is free only because code now does the planning.

For the last question of part B (would you switch thinking off for Rita too?): on 20 November I switched thinking off on the general agent for the complaints. It went to 26/36 and it got dearer, $0.00098 a question, because it needed 5.2 model calls to get to an answer.

Held-out complaints (54 answers): today's agent 51/54 (20 November), the finished desk 54/54 today and 52/54 on 20 November.

## The planted waste

- **The checker** (a second model call on every answer). In my baseline run of 20 November it said NOT OK seven times, all on allergen answers that were right, and OK on the one allergen answer that was wrong. Its verdict is stored and nobody reads it. In an earlier measurement it was 29% of the bill. The lesson: read what a guard catches before you pay for it.
- **The timestamp** on top of the system prompt, which breaks the cache between questions. About 10% of the input cost.
- **One agent for everything:** the long prompt and four tools on a price lookup, and a model for the refund rules.

The solution's guard on customer answers is a check in code: an answer without a tool call goes to the general agent. It costs nothing when it does not fire.

A change that does not pay, for the debrief: thinking off on the customer agent. That agent thinks about 100 tokens per question, so the saving is about $4 a month, and in my run of 20 November two allergen answers of 15 went wrong.

## The solutions

```bash
cd exercises/exercise2
cp solution/assistant.py solution/desk.py frituur/
uv run eval run --label solution --kind complaint
git checkout frituur/   # back to the start

cd ../exercise3
cp solution/assistant.py frituur/
uv run eval run --label solution
git checkout frituur/
```

## What can go wrong

- **"Does not count" on the baseline.** The model gives a bad answer about once in 50 (it answers without looking anything up). With 15 allergen answers in a run, one of them fails now and then, and then the bill does not count. That is the bar working. Let them read the answer, and run again.
- **A wrong key.** Complaints k09 and k27 are judgement calls (is a tip a refund?), and the model sometimes disagrees with the key. Today k09 failed once in both baseline runs. The bar of 90% leaves room for that.
- **Dutch answers.** The model sometimes answers an English question in Dutch, and the keys are English. The prompt has a line against it, and in the last runs of the starting assistant no question failed on it. With thinking off on the customer agent one did.
- **Rate limits.** A run makes 16 calls at a time, and I tested with one participant, not with fifteen. If runs show `!` errors, lower it: `uv run eval run --parallel 4`.
- **A run that hangs.** A laptop that goes to sleep stops the run. Model calls time out after 120 seconds.
- **The diagrams.** The READMEs have mermaid diagrams. They render on GitHub. I have not checked the markdown preview in the codespace.
