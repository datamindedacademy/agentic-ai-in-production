# Bring down the bill

The assistant works. Then the invoice of the model provider arrived.

In this lab you make an agent that already works cheaper, without making it worse. You have about two hours. The model is fixed (`qwen/qwen3.8-flash`), so the savings come from how the assistant is built, not from a cheaper model.

Read this page first. It has the context for all three exercises.

## The frituur and its assistant

Frituur 't Visserke is a Belgian frituur: fries, snacks like the frikandel and the Bicky Burger, a row of sauces. Rita Vermeulen started it as one shop on a market square. It became a franchise of 50 shops, and all 50 share one assistant.

People reach the assistant through three doors. In the code a door is called a `job`:

- **`customer`**: the chat on the website. Prices, opening hours, allergens, the house rules.
- **`complaint`**: the complaint form. A customer complains about an order, and the assistant looks up the order, applies the refund rules and writes a reply with an offer.
- **`rita`**: Rita and her staff ask about the business. Revenue, orders, reviews, suppliers.

Today one agent does all three jobs. It has one long system prompt and four tools, and it gets every question, from "how much is a large fries?" to "what was our revenue in October?".

```mermaid
flowchart LR
    chat["Website chat<br/>job: customer"] --> agent
    form["Complaint form<br/>job: complaint"] --> agent
    app["Rita and her staff<br/>job: rita"] --> agent
    agent["One agent<br/>one system prompt, four tools"] --> answer["Answer"]
    agent <--> tools["get_menu<br/>get_allergens<br/>read_document<br/>query_database"]
    tools <--> world[("The frituur's world<br/>a database and three documents")]
```

An agent works in a loop. The model reads the question and picks a tool, the tool runs, the model reads the result and picks again, until it writes the answer. Every turn of that loop is a model call, and every model call is paid.

The frituur's data is in `world/`: a SQLite database (the menu, orders, customers, reviews, suppliers) and three documents (the house rules, the menu changes, a logbook). Everything in it is made up, so the model can't know an answer from its training. It has to look it up. `world/README.md` describes it all, but you don't need it to start.

## Six kinds of question

Not every question costs the same, and not every question comes in as often. So the lab sorts them into six kinds. Customers ask four of them, and the complaint form and Rita each have one.

| Kind | Job | Per day, 50 shops | Example | Where the answer is |
|---|---|---|---|---|
| `lookup` | customer | 10,000 | How much is a large fries? | The menu or the opening hours, as they are |
| `lookalike` | customer | 2,000 | How much are 4 small fries? | It reads like a lookup, but it takes a sum, a date or an old price |
| `allergens` | customer | 2,500 | Which allergens are in the Bicky Menu? | The allergen table, never a guess |
| `rules` | customer | 500 | Are your fries vegetarian? | The house rules |
| `complaint` | complaint | 3,000 | Complaint about order 17280: "My fries were cold when the delivery arrived." | The order and the refund rules |
| `rita` | rita | 750 | How much commission did we pay the delivery app for October 2026? | The database, with SQL |

Every exercise has the same `questions.yaml`: 45 questions with their answer keys. 7 lookups, 6 look-alikes, 5 allergens, 3 rules, 12 complaints and 12 of Rita's. That's the working set, and you measure every change on it.

One thing to remember: your assistant gets the `job`, not the `kind`. Production knows which door a question came through. It does not know what the question is.

## The bill

The provider bills every model call: the tokens that go in (the system prompt, the tool descriptions, the conversation so far) and the tokens that come out (the answer, and the thinking before it). The cost of one question is the sum of its model calls.

One question costs almost nothing. A price lookup is about $0.00046. But the 50 shops get 10,000 of them a day:

```text
$0.00046 per question × 10,000 questions per day × 30 days = $138 per month
```

That is one line of the bill. Every kind has a line like that, and the bill is the six lines added up:

```text
line of a kind = what one question of that kind costs × how many come in per day × 30
```

So a line can be big for two reasons: the question is dear, or there are many of them. Keep both in mind.

`uv run eval run` works this out for you. It asks all 45 questions three times (135 answers), grades every answer with code against its key, takes the mean cost per question for every kind, and prints the projected monthly bill.

### When a lower bill counts

A cheap assistant that gives wrong answers is not a saving. Your bill only counts if:

- every job passes at least 90% of its answers,
- every allergen answer is right, every time. A wrong allergen answer puts someone in hospital.

### Two rules

- Every model call goes through `run_agent()`. That's how it gets on the bill.
- The assistant may not know the questions. No answers typed in for a question it has seen. At the end of exercise 2 your work gets complaints it has never seen.

## The three exercises

| | Exercise | Minutes | What you do |
|---|---|---|---|
| 1 | [Know your bill before you touch it](exercise1/README.md) | 20 | Measure the bill, read it, and list your ideas to cut it |
| 2 | [Rebuild the complaint desk](exercise2/README.md) | 30 | The first saving, step by step: code for the rules, one model call for the reading |
| 3 | [Three savings, and one change that did not pay](exercise3/README.md) | 50 | The rest of the bill is yours |
| | Debrief | 20 | Final bills, and the changes that did not pay |

Every exercise is its own folder with its own copy of the assistant, and exercise 3 starts from the solution of exercise 2. So if you don't finish one, you lose nothing: the next folder is ready.

## Before you start

In the codespace everything is installed and Phoenix is already running. Phoenix keeps a trace of every question: which model calls were made, with which tools, and what each one cost. Open it from the Ports tab (port 6006).

Check that it works:

```bash
cd exercises/exercise1
uv run frituur ask "How much is a large fries?"
```

If that prints an answer and a cost, you are set.

## Finding your way in Phoenix

One full run is 135 questions, and every one of them leaves a trace. You never have to scroll through all of that.

A trace is one question. On top is the `question` span, with the question and the final answer. Under it there is one `frituur_agent` span per agent that ran, and inside each of those the model calls and the tool calls:

```text
question              the question, the final answer and the grade of the eval
  frituur_agent       one agent run
    Agent.arun        the same run, as the agent framework reports it
      OpenAILike...   a model call
      get_menu        a tool call
      OpenAILike...   a model call
  frituur_agent       a second agent run, if there was one
```

Three ways to get to the trace you need:

- **One question.** `uv run frituur ask "..."` prints a `Trace:` link. That is the quickest way to look at what the assistant does with a question.
- **One run.** `uv run eval run` ends with `All traces of this run:` and a link. It opens only the traces of that run.
- **One kind of trace.** In the project `frituur`, type a filter in the bar above the table:

  ```text
  name == 'question'                                             one row per question
  metadata['question_id'] == 'k03' and name == 'question'        the attempts on question k03
  annotations['eval_result'].label == 'fail'                     the answers that failed
  metadata['run_label'] == 'baseline' and name == 'question'     the run you labelled baseline
  ```

  The question ids are the ones in the report of the eval (`c01`, `k03`, ...). More on filters in the [Phoenix docs](https://arize.com/docs/phoenix/tracing/how-to-tracing/filter-expressions).

What is in an exercise folder:

| Path | What it is |
|---|---|
| `README.md` | What to do in this exercise |
| `frituur/assistant.py` | The assistant. `answer(question, job)` is what production calls. This is the file you change |
| `frituur/agent.py` | `run_agent()`: one agent run with a system prompt, tools and a thinking setting. It returns the answer and what it cost |
| `frituur/system_prompt.md`, `frituur/tools.py` | The prompt and the four tools of today's agent |
| `frituur/desk.py` | The complaint desk (from exercise 2 on) |
| `questions.yaml` | The working set |
| `eval/` | Asks the questions, grades the answers, works out the bill. You don't change it |
| `results.md` | Your worksheet. You fill it in as you go |
| `hints.md` | Two levels of hints. Read the first, try again, and only then read the second |
| `solution/` | One way to end up (exercises 2 and 3). For afterwards |
