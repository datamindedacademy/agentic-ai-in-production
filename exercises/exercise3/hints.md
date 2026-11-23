# Hints, exercise 3

Two levels. Read the first, try again, and only then read the second.

**Level 1.** Leads, in no order. Measure each one on its own: one change, one run, one line in `results.md`.

- The checker: what did it catch in your baseline run? Read the `checker said NOT OK` column next to the `attempts` column.
- The first line of the system prompt changes on every question. What does that do to the cache?
- A customer who asks for a price gets the same prompt and the same tools as Rita asking for the revenue of October.
- Which kinds of question need thinking, and which don't? You have `job`.
- Does a price need a model at all?

**Level 2.**

- The checker changes no answer: its verdict is stored and nobody reads it. Look at which answers it flagged, and whether they were wrong. Then decide what a guard on allergen answers is worth to you, and where it should sit.
- Prompt caching works on the start of the prompt: everything after the first change is paid in full. Move what changes to the end, or drop it. The model already gets `Today is ...`.
- A customer agent needs a short prompt and three tools (`get_menu`, `get_allergens`, `read_document`), not SQL. Fewer tool descriptions is fewer input tokens on every call. One trap: with a short prompt about a Belgian frituur this model slips into Dutch, and "Tartaarsaus" fails an allergen answer. Tell it that an English question gets an English answer.
- Code can answer "How much is a large fries?" from `get_menu()`. But "How much are 4 small fries?" and "Are you open on 1 January?" look the same to a simple pattern. A code path that is not sure must hand over to the model. Check the `lookalike` line after every change.
- Changes that often do not pay: thinking off on the general agent, trimming a few lines of the prompt, a lower step limit. Thinking off on a small customer agent saves little, because it hardly thinks, and it can cost you an allergen answer: run the allergens more often before you trust it (`--kind allergens --repeats 6`).

`solution/assistant.py` is one way to put it together. To try it: `cp solution/assistant.py frituur/`.
