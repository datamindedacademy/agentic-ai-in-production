# Hints, exercise 1

Two levels. Read the first, try again, and only then read the second.

**Level 1.** A line of the bill is two numbers multiplied: what one question costs and how many of them there are per day. Look at both columns before you decide where to start. Then open one trace of the biggest line in Phoenix and count the model calls: which of them did the customer need?

**Level 2.** A price lookup makes three or four model calls: one to pick the tool, one to write the answer, and one more for the checker. Each call of the agent sends the whole system prompt and all four tool descriptions again. The checker's call is small: it gets only the question and the answer. The `thinking tokens` column shows how many output tokens were thinking: output tokens are the dear ones ($0.47 against $0.15 per million). In `frituur ask`, compare "input tokens" with "from the cache": the cached part is billed at about a tenth.

**For the ideas list.** One question costs: the number of model calls × the tokens of each call × the price of those tokens. Every idea attacks one of those three. Go through them one at a time, for the biggest lines of your bill.
