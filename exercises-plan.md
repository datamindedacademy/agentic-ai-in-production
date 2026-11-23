# Lab plan: cut the bill, keep the quality

Working document for the hands-on part of Agents in production. The lab is built in `exercises/` (section 16), not committed. Each item is marked **Decided** (Jesus said so, or Jesus and Niels agreed on 19 November), **Checked** (verified in code or docs, or measured in a spike), **Proposed** (Claude's suggestion, not yet agreed) or **Open**.

Last updated: 2026-11-20, fifth pass, after the build. Inputs: `agent-evaluation` at `origin/main` (commit `71c88af`, 19 November 17:17), the Jesus and Niels meeting of 19 November, Jesus's answers of 20 November, and the spikes in sections 10, 11, 13, 14 and 15.

## What changed in this version

Sections 3 to 9 are rewritten around what the spikes measured. Sections 10 to 15 are the log of the spikes and stay as they were written: where an estimate there and a later measurement disagree, the later one counts.

- **Decided, unchanged:** the lab does not start from an eval exercise, the Pareto competition is the capstone's, no MLflow, the same setup as the eval repo.
- **Proposed, new:** the jobs are customer chat, a complaint desk and Rita's questions. The nightly closing report leaves the lab.
- **Proposed, new:** the model is fixed on the mid tier, and thinking (on, a budget, off) is the dial that the model choice was meant to be.
- **Proposed, new:** exercise 2 is a guided rebuild of the complaint desk, because that is where the same switch has two outcomes.
- **Checked:** which levers pay and which do not, in section 4.
- **Checked, fourth pass:** the thinking result holds on 30 complaints, and the whole lab is measured in one run, start and end (section 15). The tables in sections 3, 4 and 6 use those numbers. Two things came out worse than assumed: the checker call and the allergen bar.

## 1. Goal

Participants take an agent that works and is too expensive, and make it cheaper while keeping its quality, using everything from the earlier courses: tracing and evaluation, context engineering, harness engineering.

- **Decided:** the focus is cost, not scale or security.
- **Decided:** about 2 hours.
- **Decided:** the strategies are open. Routing, cheaper models, classifiers, code instead of model calls, sub-agents: all allowed.
- **Decided:** a light competition at the end. The full Pareto competition is the capstone's, on another use case, so this lab is also the rehearsal for it.
- **Decided (meeting):** the storyline continues the frituur. The assistant has run for a while, it works, and the bill is too high.
- **Proposed:** the one message is "every saving is a trade, so prove each one on the same eval", which continues the eval lab's "don't wing it, prove every change with data".

Audience: technically beginners, but they have done the foundations, context engineering and agent evaluation courses. Niels expects most of them to finish eval exercises 1 to 4 and not reach the bonuses 5 to 7.

## 2. Stack

| Piece | Status | Notes |
|---|---|---|
| Agno as the harness | **Decided** | `agno>=3.2.1`, used the way the eval repo uses it: `OpenAILike` with a small subclass that enforces the step limit, the prompt in `system_prompt.md`, tools as plain functions. |
| OpenRouter as the provider | **Decided** | One key per participant for the whole academy, entered once as the Codespaces secret `LLM_API_KEY`. |
| Setup | **Decided** | The same as the eval repo: Codespaces devcontainer, uv, opencode on the participant's key, Phoenix as a VS Code task, one complete uv project per exercise with `README.md`, `results.md` and `hints.md`. Read here as: an `exercises/` folder in this repo built the same way. |
| Phoenix for traces | **Decided** (follows from the setup) | Known to participants. |
| MLflow | **Dropped** | |
| Harbor | **Dropped** | |
| The `eval` CLI and graders | **Proposed** | Reuse `eval run`, `eval compare`, `eval gate` and the grader types. Participants already know them. |

### Cost without a new tool

- The number: add `cost`, `cache_read_tokens` and `reasoning_tokens` to `AgentResult` and to the `eval run` and `eval compare` output. A few lines, because Agno already has them.
- The picture: one `eval plot` command that draws cost against pass rate for the runs in `runs/`.

### Checked on 20 November

- **Agno passes OpenRouter's cost through.** In agno 3.2.1, `agno/models/openai/chat.py` lines 1025 to 1037 read `usage.cost`, `prompt_tokens_details.cached_tokens` and `cache_write_tokens` into the metrics, and `OpenAILike` and `OpenRouter` both inherit that. Read from the source, not yet seen on a live call.
- **The eval repo records only tokens.** `AgentResult` has `input_tokens` and `output_tokens`. No cost, no cached tokens, no tokens per question.
- **Phoenix computes cost from a price table** ([docs](https://arize.com/docs/phoenix/tracing/how-to-tracing/cost-tracking)). It is an estimate. The billed amount is OpenRouter's `cost`, so the CLI number is the one that counts.
- **Agno's `tool_call_limit` does not stop a model that keeps asking for tools**, according to Niels's code comment. The step limit lives in his `_Model` subclass.
- **Giving Agno a `Skills` object adds its skill tools to every request**, also from the code comments. "Move it to a skill" has a fixed cost per call, which is a good trade-off to let participants measure.

## 3. The use case

**Decided:** not the eval exercise as it is. The use case grows. **Proposed:** how it grows, below.

### Why it has to grow

The eval use case has no believable bill. Rita asks perhaps twenty questions a day, which is cents per day on almost any model, and nobody optimises cents. The first term of the deck's formula is the number of questions, and the eval world does not have one. So the augmentation should bring **volume**, and with it **different kinds of work that deserve different treatment**.

The spikes added a second requirement. With the model fixed, no cut cost any quality in three spikes in a row, so there was nothing to trade. The use case also needs **one job where a cheap setting breaks**.

### Proposed: the assistant got two more jobs

A year later. The assistant answered Rita's questions well, so it was given more to do: it now also answers customers and handles complaints. It is still one agent, with one prompt that kept growing, every tool on every call, and thinking switched on for everything.

**Where participants start.** The volumes are placeholders, per shop per day.

```mermaid
flowchart LR
    C["Customers<br/>300 questions a day"]
    K["Complaints<br/>60 a day"]
    R["Rita and staff<br/>15 questions a day"]
    A["ONE AGENT<br/>mid model, thinking on<br/>one long prompt<br/>every tool on every call"]
    M["Menu and allergens"]
    D["Documents<br/>opening hours, rules, refunds"]
    S["Orders and reviews<br/>SQL database"]
    C --> A
    K --> A
    R --> A
    A --> M
    A --> D
    A --> S
```

| Job | Who asks | Per shop per day | What it needs | The cure, as measured | Deck |
|---|---|---|---|---|---|
| Customer chat | Customers, on the website or WhatsApp: opening hours, prices, what is in a menu, allergens, the refund rule | 300: 240 lookups, 50 allergens, 10 rules | Mostly lookups. Allergens are the exception: a wrong answer hurts someone. | A careful code path for prices and opening hours: the lookups line goes from $3.44 to $1.18 a month | Slide 55 |
| Complaint desk | Customers with a complaint about an order. Every complaint gets a decision (refund, voucher, remake or nothing, with an amount) and a reply. | 60 | A fixed chain (fetch the order, apply the refund rules) with one step of judgement (what is this complaint about) | Code does the chain and the money, one model call reads the complaint, thinking off: the complaints line goes from $1.63 to $0.13 a month | Slides 54 and 55 |
| Rita's questions | Rita and staff: the analysis questions of the eval lab | 15 | Real reasoning over the database | Leave it alone. Thinking stays on. | Slide 56 |

**Where a good team could end up.** One possible end state, not the reference solution. Each arrow is a saving that has to be proven on the eval.

```mermaid
flowchart LR
    Q["Question<br/>with its job"] --> X{"Which job?"}
    X -->|customer| K{"What kind<br/>of question?"}
    K -->|"price, opening hours"| P["Code path<br/>no model call"]
    K -->|"anything else"| H["Customer agent<br/>short prompt, three tools"]
    X -->|complaint| F["Code fetches<br/>the order"]
    F --> J["One model call, thinking off<br/>reads the complaint, writes the reply"]
    J --> Z["Code applies<br/>the refund rules"]
    X -->|Rita| B["General agent<br/>thinking on"]
```

Why this one:

- **The bill has two large lines with different cures.** Lookups are 48% of the starting bill because there are many of them. Complaints are 23% because each one is heavy and goes through the general agent. Allergens are 22%, and most of that is the checker call (section 6).
- **One switch fights.** Thinking off looks like the obvious saving. On the general agent it breaks a third of the complaint answers and makes a complaint 19% dearer. After the rebuild it makes a complaint ten times cheaper with quality held (section 15).
- **Quality has a hard floor.** Allergen answers must pass every time, and a complaint decision is money: the case and the amount are checked by code.
- **It is the story Jesus described at the start:** it has run for a year, it got more to do, it works, how do we do it better.

What it costs to build:

- **No new data.** Menu, allergens, documents, orders and reviews cover all three jobs. The feedback table has 316 rows linked to orders, and the refund rules are in the house rules.
- **One small new grader:** the last line of a complaint answer is `DECISION: <case> <amount>`, and code checks both against the database. Everything else uses the existing grader types.
- **A question file** with a kind per question. A first version of 63 questions exists in the spike: 13 lookups of which 6 look-alikes (section 4), 5 allergens, 3 rules, 30 complaints, 12 of Rita's. The complaints are written by hand on real orders, because the comments in the data are templates ("Missing sauce in my order.").
- **A starting agent,** on the eval repo's skeleton. A first version exists in the spike, with a script that runs the whole lab on the start and on one end state.

The closing report leaves the lab. Once a day, it is $0.02 a month. Its numbers can go on a slide as the saving that is real per question (one tool halves the cost of a report) and invisible in the bill.

One consequence to accept or avoid: a customer chat that can run SQL over the revenue is something the security half of this course would flag. **Proposed:** every question carries its job, the starting agent ignores it, and giving each job only its own tools is then both a saving and the safer design. One sentence in the debrief, no security exercise.

### Alternatives

- **A team of agents as the starting point.** Too much to read for beginners, and every run gets slower. The light version is in: one planted checker call that re-reads every answer (open question 1).
- **Customer conversations** (proposal C in section 12). Not spiked. The cache will probably hide the saving, as it did for prompt trimming, and it needs a new runner. Not in the first version.
- **Rita's deep open questions** (proposal D). Hard to grade with code. Better in the capstone.
- **External APIs and code execution.** Neither, for the reasons in section 12.

### What "it works" means

**Checked:** the starting agent on the mid model passes 187 of 189 attempts in the whole-lab run: 62 of 63 on customer chat, 90 of 90 on the complaint desk, 35 of 36 on Rita's questions (section 15). The quality bar per job is that measured baseline minus the noise, not 100%.

## 4. The bill and the planted waste

The deck's formula is the spine: questions × turns × tokens per turn × price per token. The table lists the waste in the starting agent, largest first, with what the spikes measured. Amounts are per shop per month at the placeholder volumes.

| Waste | Lever | Measured | Size |
|---|---|---|---|
| Price and opening-hours questions go through the model | A code path with no model call (slide 55) | Without look-alikes $2.59 → $0.33 (sections 11 and 14). With look-alikes and a careful path, in the whole lab, $3.44 → $1.18 (section 15). | Large |
| Complaints go through the general agent | Code fetches the order and applies the refund rules, one model call reads the complaint (slides 54 and 55) | $0.00073 → $0.00034 per complaint, and $0.00007 with thinking off (section 15) | Large |
| Thinking is on for every call | Thinking per job | Off on the general agent: the desk drops to 62 of 90 and a complaint costs 19% more. Off on the customer agent: 21% cheaper, and one look-alike starts failing. | Small alone, large after the rebuild. The one that fights. |
| A checker call re-reads every answer | Read what it catches before paying for it: drop it, or give it the tool results | $2.07 of the $7.15 starting bill. It changes no answer, and all 7 of its alarms were on correct allergen answers (section 15). | Large |
| One prompt and tool list for every job, with a year of pasted notes | A prompt and tools per job | An allergen question $0.00044 → $0.00037. The input halves, but the cache had already billed the prefix at a tenth of the price. | Small on a provider that caches |
| **Decided:** a timestamp with millisecond precision on top of the system prompt. **Proposed:** a customer question needs the time ("are you open right now?"), so deleting the line fails a question. | Stable prefix: move the time below the stable part, or round it | About 10% of the input cost on the short prompt (section 10). Not measured alone on the long one. | Small |
| A tool that returns far too much (the whole menu, raw rows) | Aggregate in SQL, trim the result | Not measured | Unknown |

The starting bill used in this plan ($7.15) is the lean agent plus the checker call. The pasted notes and the timestamp are not in it.

**Checked: look-alike questions.** Six questions that look like a lookup and are not ("what did a medium fries cost in March?", "are you open on 1 January?"). The code path as first written answered all six in code and got all six wrong, every time. A careful one gets none wrong and costs $1.14 a month more. So the largest lever is a trade as well (section 15).

**Checked: what does not pay in this world.**

- **Chains of lookups do not make a long, dear path.** The model asks for several tools in one turn, SQL folds the joins into one query, and the resent history is billed at the cached price. A complaint through the general agent takes 2.2 model calls, not six (section 13).
- **Trimming the system prompt** is mostly hidden by the cache.
- **One tool for the nightly report** halves a cost that is two cents a month.

**Decided:** an answer cache (storing whole answers to repeated questions) is out of the first version. If a team builds one anyway, its bill does not count.

## 5. Model policy

**Proposed,** following Jesus's question of 20 November (fix the model, then work on the architecture): every call runs on one pinned model, `qwen/qwen3.8-flash` on Alibaba, and participants do not change it. The dial is thinking: on (the default), a token budget, or off, set per call through OpenRouter's `reasoning` field ([docs](https://openrouter.ai/docs/guides/best-practices/reasoning-tokens)).

This narrows one line of section 1, where cheaper models are listed among the allowed strategies. Taken as agreed, to be corrected (section 9).

Why:

- **A list of three models has a one-line winner.** In section 10 the mid model scored about as well as the strong one at a fifth of the cost, and cost the same per question as the cheap one.
- **Thinking does what the model choice was meant to do:** a cheap setting that works where the work is easy and breaks where it is hard (section 14).
- **Runs are fast.** 90 attempts take 72 to 108 seconds, 8 in parallel, and the limit of 20 requests a minute for new accounts did not show on this model.
- **Bills are comparable.** Everyone is on the same provider, which caches without any change to the code.

What it costs:

- **"A model per job" is not practised here.** The capstone can have it.
- **The lab depends on how one model behaves at one provider:** it thinks by default, may be switched off, and takes a token budget but no effort levels (OpenRouter's model list, 20 November). Check again the week before.
- **opencode still runs on `qwen4-max` on the same key,** so the limit of 20 requests a minute applies to opencode only.

Still to measure: the spend of the whole lab per key, including opencode.

## 6. Scoring and the light competition

**Decided:** the full Pareto competition is the capstone's. **Proposed:** everything below.

There is no single blended score. Cost is one number, the projected monthly bill. Quality is a bar you clear or do not clear. The winner is the lowest bill among the agents that clear the bar.

```mermaid
flowchart TD
    R["eval run<br/>every question, 3 repeats"]
    R --> C1["COST<br/>mean billed cost per question<br/>all model calls counted"]
    C1 --> C2["times questions per day<br/>of that kind, times 30"]
    C2 --> C3["Sum over all kinds<br/>= projected monthly bill"]
    R --> Q1["QUALITY<br/>pass rate per job"]
    R --> Q2["Customer allergen questions<br/>every repeat must pass"]
    Q1 --> G{"Every job at or<br/>above its bar?"}
    Q2 --> G
    G -->|yes| OK["The bill counts<br/>lowest bill wins"]
    G -->|no| NO["Does not count<br/>whatever the bill"]
    C3 --> OK
```

### The cost side: projected monthly bill

1. Every question in the question file has a kind (customer lookup, customer allergens, customer rules, complaint, Rita). A traffic file says how many questions of each kind come in per day.
2. For each question, the cost is the mean over the repeats of what OpenRouter billed for all the model calls that question needed.
3. For each kind: the mean cost of its questions, times its questions per day, times 30.
4. The bill is the sum over the kinds.

The starting agent, **measured** in the whole-lab run of section 15 (mid model, thinking at default, a checker call on every answer). The volumes are still placeholders.

| Kind | Per day, per shop | Cost per question | Per month, per shop | of which checker |
|---|---|---|---|---|
| Customer lookups | 240 | $0.00048 | $3.44 | $0.75 |
| Complaint desk | 60 | $0.00090 | $1.63 | $0.27 |
| Customer allergens | 50 | $0.00105 | $1.58 | $0.93 |
| Rita's questions | 15 | $0.00072 | $0.32 | $0.06 |
| Customer rules and refunds | 10 | $0.00059 | $0.18 | $0.07 |
| **Projected monthly bill** | 375 | | **$7.15** | $2.07 |

```mermaid
pie showData title Starting agent, monthly bill per kind in USD, per shop
    "Customer lookups" : 3.44
    "Complaint desk" : 1.63
    "Customer allergens" : 1.58
    "Rita's questions" : 0.32
    "Customer rules and refunds" : 0.18
```

This is the picture exercise 1 should produce: the cheapest question is the largest line, and an allergen answer costs twice as much as anything else, because the checker thinks hard about each one.

**Open: the size of the bill.** $7.15 a month is $0.64 per 1,000 questions, and nobody optimises seven dollars. The story needs a factor: the assistant runs for a franchise of 50 shops, which gives about $358 a month at the start and about $165 at the measured end state. The factor only multiplies the traffic file; the data stays one shop.

### The quality side: a bar per job

- **Pass rate per job**, counted as in the eval lab: passed attempts over all attempts.
- **Each job has its own bar:** the starting agent's measured pass rate for that job, minus a margin for noise.
- **Customer allergen questions pass on every repeat.** `eval gate` already does all-must-pass.
- **A complaint passes** when the case and the amount on its `DECISION` line are right.

Cost is weighted by traffic. Quality is not: weighted by traffic, Rita's job could fail completely and the pass rate would drop by four points.

### Reading a result

Two agents measured as a whole, per shop per month (section 15):

| Agent | Monthly bill | Customer | Complaint desk | Rita | Allergens all pass | Counts? |
|---|---|---|---|---|---|---|
| Starting agent | $7.15 | 62/63 | 90/90 | 35/36 | yes | yes, it sets the bars |
| End state: routed, careful code path, desk rebuilt, thinking off for customers and desk, checker on allergens only | $3.29 | 60/63 | 89/90 | 35/36 | no, 14 of 15 | not as the rule is written |

The $3.86 saved is three levers of about the same size: $1.50 from the desk, $1.51 from the code path and thinking off on lookups, $1.02 from the checker. The end state misses the allergen bar on one answer that came back in Dutch, which is a gap in the prompt and the grader and not a cost of the savings (section 15).

Two cheap moves that do not count, each measured on its own job:

- **Thinking off on the general agent:** the complaint desk drops from 87 to 62 of 90, and a complaint gets 19% dearer.
- **A greedy code path:** lookups drop to 21 of 39, for $1.14 a month less.

```mermaid
quadrantChart
    title Each run is one point (positions are a sketch)
    x-axis Low monthly bill --> High monthly bill
    y-axis Low pass rate --> High pass rate
    quadrant-1 Works but too expensive
    quadrant-2 The goal
    quadrant-3 Cheap and wrong
    quadrant-4 Expensive and wrong
    Starting agent: [0.9, 0.9]
    Thinking off on the general agent: [0.92, 0.35]
    Greedy code path: [0.3, 0.4]
    End state: [0.4, 0.86]
```

The horizontal line stands for the quality bar. Teams move left along the top. `eval plot` draws this from the runs in `runs/`, and it is the picture they compete on in the capstone.

### The rest

- **Winner:** teams read their bill out and the trainer writes it on a slide. No shared server.
- **Every model call has to be counted.** A classifier called outside the agent would not show in Agno's run metrics. The lab needs one helper that all model calls go through, or the trainer checks the spend on the key.
- **No answer cache (decided).** This is a different cache from the provider's prompt cache: here the participant would store whole answers and skip the model. The eval asks the same wording on every repeat, so repeats two and three would be free, while real customers phrase things differently.
- **Questions stay visible.** Niels on Jan's hackathon: with a hidden benchmark most groups stopped improving after half an hour.
- **Held-out check at the end:** the trainer runs the top two or three agents on a handful of unseen questions, so a lookup table of known answers cannot win. This is also what punishes a greedy code path.
- **Noise:** the starting agent gave $6.59 to $7.54 over three repeats, about 7% either way. A saving smaller than that cannot be proven with three repeats. The checker's thinking is the noisiest part of the bill.

## 7. Shape of the two hours

**Proposed**, in the form of the eval lab.

| Exercise | Time | What happens |
|---|---|---|
| 1. Read the bill | 20 min | Baseline run. Cost per question, per kind and per month. Which line is the largest, and why? Which question is the dearest? The first trace is read with the whole class. |
| 2. One switch, two outcomes | 30 min | Guided. Switch thinking off for the whole agent: the bill does not move and the complaint desk breaks. Read one wandering trace (eleven calls, stopped by the step limit). Then rebuild the desk from a skeleton: code fetches the order and applies the refund rules, one model call reads the complaint. Switch thinking off again: ten times cheaper, quality held. |
| 3. Cut the bill | 50 min | Open. The goal is **three proven savings and one change that did not pay**, not the lowest possible number. `hints.md` ranks the levers. |
| 4. Numbers and debrief | 20 min | Bills on the slide, held-out check on the top teams. The order of the work is the lesson: first the structure, then the cheap setting (slide 56). |

Rules taken from the eval lab and the meeting:

- Everyone does exercises 1 and 2. Exercise 3 is where people go at their own speed.
- Before every run, write in `results.md` what you expect for cost and for quality.
- Hints come in two levels, and the trainer can show them on a slide after 20 minutes.
- opencode may write the code. Choosing the lever and proving it is the participant's work.

Levers for `hints.md` in exercise 3, with the size seen in the spikes:

- A code path for prices and opening hours. Large. The look-alike questions decide how greedy it can be.
- The checker: read its verdicts first. It is 29% of the starting bill, changes no answer, and its alarms are false. Keeping it on allergens only still costs $1.05 a month.
- Thinking off for the customer agent, on for Rita: 21% off the customer kinds, and one look-alike starts failing.
- A prompt and a tool list per job. Small, because of the cache: this is the candidate for "did not pay".
- Round or move the timestamp. Small.
- Trim what the tools return. Not measured.

## 8. Risks

- **It rests on one model at one provider, measured on one day.** The thinking result is confirmed on 30 complaints (section 15), but if Alibaba changes the default for thinking, the cache or the price, the numbers move. Pin it, and run the reference solution again the week before.
- **The allergen bar does not hold yet.** One allergen answer in 15 came back in Dutch in the end state, and the grader has one known false fail on a correct answer. A bar of "every repeat passes" needs a line on language in the prompt and keys that accept both spellings, and then a new run.
- **Iteration speed.** The whole lab takes 403 seconds on the starting agent and 196 on the end state. Fifty minutes of open work is then seven runs at best. A working set of 12 complaints, with the other 18 held out, and a baseline that is handed out would bring a run to about two minutes. Not measured.
- **The look-alikes weigh too much.** They are 6 of 13 lookup questions, so 46% of the lookup traffic. They need their own kind and volume.
- **Answer keys written by the people who saw the answers.** Three look-alike keys were widened after correct answers failed, two complaint keys are arguable, and the careful code path was written knowing the questions. The held-out questions have to come from someone else.
- **The runner has no timeout on model calls.** A run hung for two hours when a laptop slept. Codespaces does not sleep, but a stalled call would do the same.
- **Small savings drown in the noise.** Prompt trimming and the timestamp are each around 10%, which is close to the spread between runs. Either more repeats on the busy kinds, or "you cannot prove this one" is itself the finding.
- **The bill is small.** Without the factor of 50 it is seven dollars a month.
- **The rebuilt desk has two rare failures:** an answer cut off by the token limit while thinking (section 13) and one broken JSON answer with thinking off (section 14). Structured outputs are listed as supported for this model and not tried.
- **Too much for two hours.** Niels's first version of the eval lab did not fit its time. Thirty minutes for a guided rebuild by beginners is a guess.
- **opencode solves it for them.** The "I expect" column and the debrief are the counterweight.
- **The deck.** Slide 60 bridges to a load-testing lab. With cost as the focus, that slide has to change.
- **Build effort:** the question file with kinds and the traffic file, the hand-written complaints with their keys, the starting agent, the desk skeleton, cost, cached and thinking tokens in the eval output, the projected bill, the plot command, the held-out questions, the solutions.

No longer a risk: the rate limit on the strong models (section 10), because the lab does not use them.

## 9. Open questions and next steps

Taken as agreed after Jesus's "yes, go with this" of 20 November, to be corrected if that was not meant: the three jobs with the closing report out, the model fixed on the mid tier with thinking as the dial, a franchise of 50 shops for the size of the bill, exercise 2 as a guided rebuild of the desk, a bar per job, no customer conversations.

**Decided** by Jesus on 20 November ("go with your recommendations, aim for minimalism"):

1. **The checker call** is planted as it is: a check that someone added after an incident and whose log nobody reads. The lesson is "read what a guard catches before paying for it".
2. **The allergen bar:** every repeat passes.
3. **Look-alikes** are their own kind, 40 a day per shop next to 200 plain lookups.
4. **The working set for exercise 3** is 12 complaints, with the other 18 held out.

Done after that, in this order: one more pass on the spike and one more whole-lab run, then the build of `exercises/`. Both are in section 16, with what is still open.

## 10. Spike results (20 November)

**Checked**, on a scratch copy of the eval repo's exercise 5 with its reference solution (four tools, clean prompt), patched to record cost, cached tokens and model calls. 19 questions × 3 repeats = 57 attempts per model, 8 in parallel unless noted. One run per model, so differences of a few points are noise. Total spend: about $0.50.

| Tier | Model and provider | List price per million, in / out | Pass rate | Gate | Hill | Held-out | Cost per question | Input tokens per question, of which cached | Run time |
|---|---|---|---|---|---|---|---|---|---|
| Cheap | `qwen/qwen3-32b` on DeepInfra | $0.08 / $0.28 | 50/57 = 88% | 6/6 | 37/39 | 7/12 | $0.00053 | 3,388, 0 cached | 237 s |
| Mid | `qwen/qwen3.8-flash` on Alibaba | $0.15 / $0.47 | 53/57 = 93% | 3/6 | 38/39 | 12/12 | $0.00059 | 5,395, 3,449 cached | 106 s |
| Strong | `qwen/qwen4-max` on Alibaba | $1.425 / $4.275 | 56/57 = 98% | 6/6 | 38/39 | 12/12 | $0.00290 | 3,620, 2,484 cached | 519 s, one at a time |
| Strong, second try | `anthropic/claude-sonnet-5.5` on Anthropic | $2 / $10 | 14/15, then rate-limited | | | | $0.0108 | 4,728, 0 cached | not finished |

What it shows:

1. **Cost reporting works.** `run.metrics.cost` was filled on every successful attempt on all four models, and it matches the list prices. `cache_read_tokens` is filled where the provider caches.
2. **"It works" holds on the strong model:** 98%, all held-out questions passed, one flaky question (q04, 2 of 3).
3. **The cheap model fails the hard slice and passes the easy one:** 7 of 12 on the held-out analysis questions, 6 of 6 on the gate, 37 of 39 on the rest. That is the split the three jobs need.
4. **The mid model breaks a three-model allow-list.** It scores about as well as the strong one at a fifth of the cost, and costs the same per question as the cheap one, because the cheap model spends about 830 reasoning tokens per question and gets no caching. With these three, "put everything on the mid model" is a one-line change that wins the lab. Its only failure is q14 (the weather question, 0 of 3), and the one answer read there does decline, so that looks like the grader and not the model.
5. **The bill is small.** At the three-jobs volume (316 questions a day, 9,480 a month) the strong Qwen model costs about $27 a month with this agent, and Sonnet about $102. The starting agent needs weight (a longer prompt, more turns, the checker call) for the bill to mean something.
6. **New accounts are limited to 20 requests a minute per model on the strong models.** Both `qwen4-max` and `claude-sonnet-5.5` returned "new accounts are limited to 20 requests per minute for this model" (49 and 42 of 57 attempts lost). The two cheaper models ran at 30 to 80 requests a minute without errors. One at a time, a full run on the strong model takes almost 9 minutes. How long an account counts as new is not checked. opencode in the eval setup uses `qwen4-max` on the same key, so it shares that limit.
7. **The three models do not cache the same way.** Alibaba cached about two thirds of the input tokens on both Qwen models with no change to the code. DeepInfra's `qwen3-32b` cached nothing (its endpoint lists no cache price). Sonnet cached nothing without explicit cache markers.
8. **The timestamp trap is weak at this prompt size.** On the mid model, a millisecond timestamp on top of the system prompt, changed on every model call, moved the cached share from 66% to 57% and the cost per 1,000 input tokens from about $0.000103 to $0.000114, roughly 10%. A timestamp set once per question did even less. Probable reason, not verified: the tool definitions come before the system prompt in what the provider caches, so only the part after them is lost. The trap needs a long system prompt to matter, and it does nothing on a provider that does not cache.

What this changes:

- **Model policy (section 5):** an allow-list of two, the cheap and the strong model, unless the hard questions are made harder so that a mid model also fails some.
- **Iteration speed (section 8):** the rate limit is now the largest risk. Either the baseline on the strong model is pre-computed and handed out, or the accounts must be old enough, or the strong model must be one without this limit.
- **The timestamp trap (section 4):** keep it, but measure it on the real starting agent, on a provider that caches, before promising a saving in exercise 2.

A first version of the three-jobs question file and starting agent is measured in section 11.

## 11. Base against desired architecture, model fixed (20 November)

**Checked.** Question: with the model fixed on the mid tier, do the architecture changes alone move the bill? Setup: `qwen/qwen3.8-flash` on Alibaba for every call, 30 questions (7 customer lookups, 5 allergens, 3 rules, 3 closing reports, 12 of Rita's from the eval repo) × 3 repeats = 90 attempts per version, one run each. Bill = mean cost per question of a kind × the placeholder volumes of section 6 × 30 days. Spend: about $0.16.

Three versions:

- **Lean base:** one agent, the clean prompt plus a paragraph for the three jobs, all four tools, the job ignored.
- **Heavy base:** lean, plus about 5,000 characters of pasted notes and documents, a millisecond timestamp on top of the prompt, and a checker call on every answer.
- **Desired:** routed by job. Prices and opening hours answered by code, falling through to the model when unsure. A customer agent with a 450-character prompt and three tools. A report agent with one `closing_report(day)` tool. Rita's questions on the clean four-tool agent.

| Kind | Per day | Lean base, $ per month | Heavy base | Desired | What changed in desired |
|---|---|---|---|---|---|
| Customer lookups | 240 | 2.34 | 4.27 | 0.33 | 6 of 7 questions answered by code |
| Customer allergens | 50 | 0.66 | 1.52 | 0.56 | short prompt, three tools |
| Customer rules | 10 | 0.12 | 0.18 | 0.13 | short prompt, three tools |
| Closing report | 1 | 0.02 | 0.03 | 0.01 | one tool; cost per report $0.00071 → $0.00037 |
| Rita | 15 | 0.29 | 0.40 | 0.31 | nothing |
| **Bill** | 316 | **3.43** | **6.41** | **1.34** | |
| Pass rate | | 89/90 | 89/90 | 90/90 | |

Spread over the three repeats: lean $3.01 to $3.68, heavy $6.23 to $6.57, desired $1.28 to $1.44.

What it shows:

1. **Yes, architecture alone moves the bill:** 61% down from the lean base, 79% down from the heavy base, with no loss of quality.
2. **One lever does almost all of it.** The code path on customer lookups is $2.01 of the $2.09 saved from the lean base (96%). A team that finds it is done; a team that does the other three changes and not this one saves about $0.10.
3. **Trimming the prompt and the tools barely pays on a provider that caches.** For allergen questions the input fell from 4,734 to 2,005 tokens, but the tokens billed at full price only from 2,072 to 1,937, because the cache already took the prefix at a tenth of the price. Cost per question: $0.00044 → $0.00037.
4. **The one-tool report halves the cost of a report and nothing in the bill,** because it runs once a day.
5. **The checker call is the largest planted waste:** $1.39 of the $2.98 that the heavy base adds. The pasted notes and the timestamp together are the other $1.59; they are not measured apart. Part of it is longer answers: the tone notes made the model chattier, and output costs three times input.
6. **Nothing fights.** No change cost any quality, so slide 56 has no example here.
7. **The bill is $1 to $6 a month.** Too small to care about as an amount; it needs a bigger shop (a chain) or a "per 1,000 questions" framing ($0.36 lean, $0.68 heavy, $0.14 desired).

Limits: I wrote the code path knowing the seven lookup questions, so its hit rate (6 of 7) is optimistic. Few questions per kind. One run.

What this changes, **proposed**:

- **Fixing the model on the mid tier works,** but the lab as drawn is then one obvious move. To make the other levers pay:
- **Give the fixed chain volume.** A second busy job that is a fixed chain, for example an order confirmation for each delivery order (the delivery app alone brought 474 orders in September, and all channels together 34 to 145 a day on the three days checked): fetch the order, fetch the allergens, write the message.
- **Put the waste where the cache does not reach:** tool results (a tool that returns the whole menu or hundreds of rows), conversation history in multi-turn customer chats, and long answers. Not the system prompt.
- **Add look-alike questions that punish a greedy code path,** for example "what did a medium fries cost in March?" or "are you open on 11 November?". Then the code path is a trade-off and slide 56 has its example.
- **Keep the checker call** if a planted call is wanted (open question 2): it is the one planted waste that clearly shows.

## 12. Proposals for a harder problem (20 November, to be checked by Jesus, then spiked)

**Outcome:** B was spiked in section 13, and its estimate below (five to seven calls, six times a lookup) was wrong: 2.2 calls, 2.3 times a lookup. B stays in the lab for another reason (section 14). A, C and D are not spiked.

**Proposed**, all of it. The finding behind them: in section 11 every question costs about the same ($0.0003 to $0.0007, two to three model calls), so the bill is only volume, and one lever on the busiest kind wins. The lab needs at least one kind of question that is dear per question because its path is long, next to the kind that is dear because it is frequent. Then the bill has two big lines with two different cures.

Volume, for all proposals: Rita's frituur becomes a small chain. The factor is set after the spike so that the starting bill lands at a few hundred euros a month.

### A. Same three jobs, more weight

- **Change:** chain volume, look-alike questions that punish a greedy code path, one tool that returns far too much (the whole menu, hundreds of rows).
- **Levers that pay:** code path, size of tool results.
- **What fights:** the code path against the look-alikes.
- **Build:** smallest. A few questions and one fat tool.
- **Weak point:** paths stay two to three calls long. It does not give the long-running path.

### B. A complaint desk: a long fixed chain with one step of judgement

- **Change:** a new job. Every complaint gets a decision and a reply: read the feedback, find the order and its lines, read the refund rule, check the logbook for that day, work out the amount (delivery complaints at most 50% of the order value, in vouchers), write the reply.
- **Base:** one agent loops through it with the general tools. Expected five to seven model calls, each resending everything before it. Not measured.
- **Desired:** code fetches the order and applies the money rule; one model call reads the complaint, picks the case and writes the reply. That is slides 54 and 55 in one job.
- **What fights:** doing the judgement in code too. This only bites if the complaints are messy; today's comments are templates ("Missing sauce in my order."), so about ten need rewriting.
- **Grading:** the case and the amount, both checked by code.
- **Data:** already there. 316 feedback rows linked to orders, 41 rated 2 or lower; the refund rule is in the house rules.
- **Build:** medium. One question file with keys from the database, rewritten complaints, no new tools for the base.
- **Estimate, not measured:** at about $0.00025 per call a complaint costs around six times a lookup, so 30 to 40 complaints a day weigh as much in the bill as 240 lookups.

### C. Customer conversations

- **Change:** customer chats become four to six turns; the whole history, tool results included, is resent every turn.
- **Levers that pay:** trimming the history, dropping old tool results.
- **What fights:** follow-up questions that point back ("and the second one?"), and the cache: trimming the history changes the prefix, so a shorter prompt can cost more. A real slide 56 case.
- **Weak point:** the cache may hide the whole saving, as it did for prompt trimming in section 11. Needs a spike before anything is built.
- **Build:** medium. Scripted conversations, a runner that keeps a session. The Agno history options are not checked yet.

### D. Rita's deep questions

- **Change:** open questions such as "why was last week worse than the week before?", eight to fifteen steps with no fixed path.
- **Levers that pay:** a step limit, better tools, trimming context.
- **Weak point:** open answers are hard to grade with code, runs are slow and noisy, and it is the hardest one for beginners. Closest to real agent cost, and a better fit for the capstone.

### External APIs and code execution

Recommendation: neither.

- **External API:** it adds a network, keys and answers that change, in a room with twenty people, and what it costs is not on the model bill. The one lesson it carries, a tool that returns a fat payload, comes for free with a local tool that returns too much (proposal A).
- **Code execution:** its lesson is "let code do the counting, not the model". The SQL tool already teaches that. A sandbox is a security topic and a setup risk in Codespaces.
- **What would change this:** if the spike on B shows the long path is still cheap, a slow or paid tool is the next thing to try.

### Recommendation

B on top of A. Jobs: customer chat (lookups, allergens, rules), the complaint desk, Rita. The nightly report leaves the bill and becomes the trainer's worked example in exercise 2, where its halved cost per report is easy to show. C only if its spike shows a saving. D to the capstone.

Spike order: first B (does the base really take five or more calls, what does one complaint cost, how much does the cache hide, what does the code-plus-one-call version cost), then a short check of C's cache question.

## 13. Spike on proposal B, the complaint desk (20 November)

**Checked.** `qwen/qwen3.8-flash` on Alibaba, 12 complaints written for this spike on real orders (3 delivery vouchers, 2 remakes, 4 item refunds, 3 with no money), × 3 repeats = 36 attempts per version, one run each. Each answer ends with a `DECISION: <case> <amount>` line that code checks against the database.

| Version | Model calls | Input tokens, of which cached | Output tokens | Cost per complaint | Pass |
|---|---|---|---|---|---|
| Base: the merged agent, four general tools | 2.2 | 5,403, 2,631 cached | 660 | $0.00077 | 36/36 |
| Base on narrow tools (order header with product ids, one product per call, no SQL) | 3.1 | 6,462, 4,636 cached | 780 | $0.00071 | 36/36 |
| One tool: a desk agent, `get_order`, the four refund rules in the prompt | 2.0 | 1,246, 0 cached | 270 | $0.00031 | 36/36 |
| Workflow: code fetches the order and applies the money rules, one model call reads the complaint | 1.0 | 345, 0 cached | 606 | $0.00034 | 35/36, 1 error |

For comparison, a customer lookup on the lean base costs $0.00033.

What it shows:

1. **B does not give a long path.** The estimate in section 12 (five to seven calls, six times a lookup) was wrong: 2.2 calls and 2.3 times a lookup. The model asks for the order and the house rules in one turn, and SQL folds the joins into one query.
2. **Narrow tools do not make it dear either.** Taking SQL away adds one call, and the bill does not go up, because the resent history is billed at the cached price.
3. **Architecture still pays: 60% down with one tool and a short prompt.** Half of it is the smaller prompt and tool list, half is shorter output.
4. **The one-call workflow is not cheaper on average, because of thinking.** A typical run costs about $0.00013, but 4 of the 36 runs spent 2,900 to 4,000 output tokens on answers shorter than 160 characters, and one of them hit the 4,000-token limit and returned nothing. That these tokens are hidden reasoning is my reading of the numbers; the runner did not record reasoning tokens. Once the input is small, output is most of the cost.
5. **Nothing fights, again.** Every version passes everything. On this model every architecture change so far has been free.

What this means, **proposed**:

- **Long paths do not come from chains of lookups in this world.** Three things flatten them: tool calls in parallel, SQL, and the cache on resent history. Only open-ended work (proposal D) or multi-turn chats (proposal C) are left as sources of long paths.
- **The costs that did show up are weight per call and thinking:** the merged prompt with four tool descriptions against a prompt and tools for one job, and output tokens at three times the price of input.
- **The missing piece is a trade-off, more than a long path.** With the model fixed on the mid tier, no cut has cost any quality in three spikes. The only quality drop measured so far is the cheap model on Rita's hard questions (section 10).
- **Next spike worth doing:** a limit on thinking. It is the one lever seen here that could both move the bill and break the hard questions. How OpenRouter exposes it is not checked yet.

## 14. Spike on a limit on thinking (20 November)

**Checked.** How it is set: OpenRouter takes a `reasoning` field on the request, with `enabled`, `effort` or `max_tokens`; reasoning tokens are billed as output and count against `max_tokens`. The public model list says per model what is allowed. `qwen/qwen3.8-flash` thinks by default, may be switched off, and takes a token budget but no effort levels. `qwen/qwen4-max` takes effort levels (`xhigh`, `high`, `low`, `none`). Agno reports the thinking tokens in `run.metrics.reasoning_tokens`.

Setup: `qwen/qwen3.8-flash` on Alibaba, three settings (default, a budget of 500 tokens, off), on the lean three-jobs agent of section 11 (90 attempts) and the complaint desk of section 13 (36 attempts per version). One run each.

| | Thinking at default | Budget of 500 | Off |
|---|---|---|---|
| Lean three-jobs agent, bill per month | $3.59, 89/90 | $3.54, 89/90 | $3.14, 90/90 |
| Complaint desk, base (merged agent, general tools), per complaint | $0.00074, 2.2 calls, 35/36 | $0.00065, 2.3 calls, 36/36 | **$0.00099, 4.8 calls, 24/36** |
| Complaint desk, workflow (code plus one model call), per complaint | $0.00026, 36/36 | $0.00013, 36/36 | **$0.00007, 35/36** |

What it shows:

1. **The same switch has opposite outcomes, depending on the architecture.** Off on the general agent: the complaint desk loses a third of its answers and gets a third dearer. Off on the workflow: ten times cheaper than the base at default, with quality held. This is the trade-off the lab was missing.
2. **Without thinking, the general agent wanders, and that is the long path.** Calls per complaint go from 2.2 to 4.8, and 5 of 36 attempts run into the limit of ten steps. Input tokens go from 5,200 to 14,200 per complaint.
3. **The other failures are wrong rules:** a refund for a cola that is not on the order (twice), a cash refund for cold food at the counter, a voucher where a refund is due. Two of the twelve failures are arguable against my answer key: the house rules allow replacing a missing item, the key wants the refund.
4. **The runaway output of section 13 was thinking.** At default, 410 of the workflow's 451 output tokens per complaint are thinking, and one attempt spent 3,173. A budget of 500 cuts that tail and cost no quality in this run.
5. **On the easy jobs, thinking off is a small free win:** the lean bill goes from $3.59 to $3.14 with every question passed. That is at the edge of the spread between runs (section 11: $3.01 to $3.68).
6. **One workflow attempt with thinking off returned broken JSON.** The model lists structured outputs as supported; not tried.

Limits: one run per setting, 12 complaints, an answer key that is strict on two cases.

What this means, **proposed**:

- **Keep the complaint desk (B),** as the job where judgement lives, and no longer as a long path. With lookups it gives the bill two lines with different cures.
- **Fix the model on the mid tier and make thinking the dial.** It plays the part the model choice was meant to play: a cheap setting that works where the work is easy and breaks where it is hard.
- **Exercise 2, "two levers, two outcomes", gets its example:** switch thinking off on the starting agent and watch the complaint desk break and cost more; then restructure and switch it off again.
- **The order of the work becomes a lesson:** first the architecture, then the thinking.
- **Keep the limit on steps visible in the numbers.** Five attempts burned eleven calls each before it stopped them.

## 15. Confirmation spikes and the whole lab in one run (20 November)

**Checked.** Two Opus agents did the work in parallel on the scratch spike; I recomputed the totals from the run files and checked the new complaint keys against their orders. Everything on `qwen/qwen3.8-flash` at Alibaba, 3 repeats. Spend: about $0.80 for all of it.

### The thinking result, on 30 complaints

18 hand-written complaints were added to the 12 (8 vouchers, 7 remakes, 7 refunds, 8 with no money due). The key now accepts a replacement as well as a refund for a missing item, as the house rules do. 90 attempts per cell.

| Complaint desk, per complaint | Thinking at default | Budget of 500 | Off |
|---|---|---|---|
| General agent | $0.00073, 2.3 calls, 87/90 | $0.00064, 2.2 calls, 85/90 | **$0.00087, 4.2 calls, 62/90** |
| Rebuilt desk (code plus one model call) | $0.00034, 87/90 | $0.00016, 88/90 | **$0.00007, 85/90** |

1. **It holds.** Off on the general agent: 62 of 90 against 87 of 90, and the repeats do not overlap (20 to 22 passes against 28 to 30).
2. **It is 19% dearer, not 34%.** All of the extra cost is the 11 attempts that ran into the step limit, at $0.00197 each. The off attempts that passed cost slightly less than at default. So the sentence for the lab is "without thinking it sometimes gets lost, and getting lost is what costs".
3. **The 28 failures:** 11 ran into the step limit, 13 applied the wrong rule (a voucher for a phone order, a refund for an item that is not on the order), 4 added up the order wrong.
4. **Off on the rebuilt desk is ten times cheaper than the general agent at default.** Three of its five failures are broken or cut-off JSON. Structured outputs are still not tried.
5. **A budget of 500 was the best setting on both** in this run.
6. **Two keys are still arguable** (k09, k27: a complaint about an item that is not on the order). The house rules do not say the item must be on the order. Counting them as passes does not change the result.

### Look-alike questions

Six customer questions that look like a lookup and are not (c08 to c13): a past price, four small fries, a burger with a sauce under its old name, the saving of a menu, 1 January, a day the shop was closed for a broken fryer. Keys come from the database and the documents.

| Routed version, thinking at default, no checker | Code path as it was | Careful code path |
|---|---|---|
| Lookup attempts answered in code | 36 of 39 | 18 of 39 |
| Wrong answers from code | 18, every look-alike every time | 0 |
| Lookups passed | 21/39 | 39/39 |
| Lookups, per month | $0.24 | $1.38 |

The largest lever is now a trade: the greedy path is $1.14 a month cheaper and gets almost half the lookups wrong. Limits: three keys were widened after seeing correct answers that the first key rejected, and the careful path was written knowing all thirteen questions.

### The checker call on its own

1. **It is large:** $1.68 a month on top of the lean agent, and $2.07 of the $7.15 in the whole-lab run below.
2. **It changes no answer,** because nothing acts on its verdict.
3. **Its alarms are false.** In the whole-lab run it said "not OK" 7 times, all on allergen answers that were correct. It sees the question and the answer, not the tool results, so every allergen claim looks like a guess to it. That reason is my reading.
4. **Checking an allergen answer costs more than writing it:** $0.00056 against $0.00040 per question, because the checker thinks hard about each one.
5. **Checking only allergens keeps half the cost:** $1.05 a month in the end state.

### Thinking off for the customer agent only

Routed version: the customer kinds go from $2.08 to $1.65 a month (21%). The look-alike with the old sauce name fails 2 of 3 times without thinking. So this switch is a small trade as well.

### The whole lab in one run

`lab.py start|end`, 63 questions (13 lookups, 5 allergens, 3 rules, 30 complaints, 12 of Rita's) × 3 repeats = 189 attempts. **Start:** the lean agent for everything, complaints through the general agent, a checker call on every answer. **End:** routed by job, careful code path, thinking off for the customer agent and the desk, checker on allergens only, Rita untouched.

| Kind | Per day | Start, $ per month | of which checker | Start, passed | End, $ per month | End, passed |
|---|---|---|---|---|---|---|
| Customer lookups | 240 | 3.44 | 0.75 | 38/39 | 1.18 | 37/39 |
| Complaint desk | 60 | 1.63 | 0.27 | 90/90 | 0.13 | 89/90 |
| Customer allergens | 50 | 1.58 | 0.93 | 15/15 | 1.52 | 14/15 |
| Rita | 15 | 0.32 | 0.06 | 35/36 | 0.35 | 35/36 |
| Customer rules | 10 | 0.18 | 0.07 | 9/9 | 0.10 | 9/9 |
| **Bill** | 375 | **7.15** | 2.07 | 187/189 | **3.29** | 184/189 |

1. **54% down, with the allergen checker kept.** Without it the end state is $2.24, 69% down.
2. **Three levers of about the same size:** the desk $1.50, the code path with thinking off on lookups $1.51, the checker $1.02 (or $2.07 if it goes completely).
3. **The end state does not clear the allergen bar as written.** One allergen answer of 15 failed: it came back in Dutch with the Dutch spelling of mayonnaise. Two more answers in the end run were in Dutch (one on Rita's path, which was not changed). Nothing in any prompt says which language to answer in, so this is a gap in the prompt and the grader, not a cost of the savings. It has to be closed before the bar means anything.
4. **Noise:** the start gave $6.59 to $7.54 over the three repeats. The end gave $2.77 to $4.08, almost all of it the checker's thinking; without the checker $2.15 to $2.40.
5. **Run time:** 403 seconds for the start and 196 for the end, with both running at the same time. Too slow for an open exercise of 50 minutes.
6. **The runner has no timeout on model calls.** The first attempt at these runs hung for almost two hours when the laptop went to sleep.

What this changes, **proposed**:

- **The checker stays in as planted waste, with a different lesson:** read what a guard catches before paying for it. "Check only allergens" is no longer the answer.
- **The prompt gets one line on language, and the allergen keys accept both spellings,** then the whole lab is run once more.
- **Look-alikes get their own kind and volume.** Today they are 6 of 13 lookup questions, so they weigh as 46% of 240 lookups a day, which is too much.
- **A small working set for exercise 3:** 12 complaints instead of 30, with the other 18 as the held-out check, and the baseline run handed out.
- **A timeout on model calls** in the runner.

## 16. The last spike pass and the build (20 November)

**Changed on 23 November.** `exercises/lab/` is gone. There is one folder per exercise now (`exercises/exercise1/`, `exercise2/`, `exercise3/`), each a complete uv project with its own README, like in the eval repo. `exercises/README.md` is the participants' context page and the trainer guide is `exercises/TRAINER.md`. Exercise 2 is now "rebuild the complaint desk" in three parts (build it, switch thinking off in it, run the held-out complaints), and exercise 3 starts from the solution of exercise 2. The numbers of 23 November are in the trainer guide: start $389.82, exercise 3 start $273.97, solution $92.78. The text below describes the build of 20 November.

### The spike, second version

Per shop per month, volumes 200 lookups, 40 look-alikes, 50 allergens, 10 rules, 15 Rita, 60 complaints a day, with the language line, a timeout of 120 seconds and 12 complaints in the working set.

| | Passed | Bill | Run time |
|---|---|---|---|
| Start, working set | 129/135 | $7.59, of which the checker $2.21 | 145 s |
| End, working set | 131/135 | $2.45, of which the checker on allergens $0.79 | 97 s |
| Start, 18 held-out complaints | 50/54 | | |
| End, 18 held-out complaints | 51/54 | | 7 s |

The run time is now short enough for an open exercise. The allergen bar did not hold in either run: one question's key was too strict (it failed answers that also named the safe sauces), and with thinking off the customer agent answered once in Dutch.

### What is built

`exercises/lab/` is one uv project on the eval repo's skeleton, with `README.md`, `hints.md` and `results.md`, and `exercises/README.md` is the trainer guide. The plan said one project per exercise: the four exercises work on the same assistant, so I made one. Not committed.

- `frituur/assistant.py` is the file participants change: the general agent with the timestamp and the checker. `frituur/desk.py` is the skeleton for exercise 2. `solution/` holds one end state.
- `uv run eval run` asks the 45 questions three times, grades with code and prints the bill for 50 shops, with a verdict on whether it counts. `uv run eval compare` puts two runs side by side.
- Left out: the answer cache, an LLM judge, skills and MCP in the agent, a leaderboard. The competition is the bill each team reads out.

### Measured in the lab itself

| Kind | Per day | Start, $ per month | Start, passed | Solution, $ per month | Solution, passed |
|---|---|---|---|---|---|
| lookup | 10,000 | 136.64 | 21/21 | 16.27 | 21/21 |
| complaint | 3,000 | 79.13 | 35/36 | 6.19 | 36/36 |
| allergens | 2,500 | 57.42 | 14/15 | 25.12 | 15/15 |
| lookalike | 2,000 | 36.12 | 18/18 | 18.89 | 18/18 |
| rita | 750 | 17.19 | 35/36 | 14.39 | 36/36 |
| rules | 500 | 11.33 | 9/9 | 4.87 | 9/9 |
| **Bill** | | **337.83** | 132/135 | **85.72** | 135/135 |

Exercise 2 on the 12 complaints, three times each: baseline 35/36 at $0.00088 a question, general agent with thinking off 26/36 at $0.00098, rebuilt desk with thinking on 36/36 at $0.00026, rebuilt desk with thinking off 36/36 at $0.00007. Held-out complaints: start 51/54, solution 52/54.

Three things changed during these runs:

1. **Two allergen keys.** The tartare question now uses the menu name, and the mustard question no longer forbids naming the safe sauces. Both had failed answers that were right or that asked back.
2. **The solution keeps thinking on for the customer agent.** With thinking off it came to $82.21 and failed 2 of 15 allergen answers and 2 of 18 look-alikes. With thinking on it thinks about 100 tokens per question, so the switch is worth about $4 a month. This is the lab's example of a change that does not pay.
3. **The solution has a guard in code:** a customer answer without a tool call goes to the general agent. After that, 50 of 50 allergen answers passed.

### Still open

- **The allergen bar is noisy for the starting assistant.** The model gives a bad answer about once in 50. With 15 allergen answers in a run, a baseline now and then "does not count". The trainer guide says so. The alternative is at most one miss.
- **Rate limits with a full room** are not tested: one participant, 16 calls at a time.
- **Complaints k09 and k27** have keys that can be argued with.
- **No held-out questions** for the kinds other than complaints.

## Sources

- OpenRouter, reasoning tokens (request field, billing, per-model options in the model list): https://openrouter.ai/docs/guides/best-practices/reasoning-tokens

- `agent-evaluation`, `origin/main` at `71c88af`: `exercises/README.md` (trainer guide and measurements), `exercises/exercise5/` (agent, solution, eval, `questions.yaml`), `.devcontainer/`, `opencode.json`
- Meeting, Jesus and Niels, 19 November 2026 (transcript)
- agno 3.2.1 source, `agno/models/openai/chat.py` lines 1025 to 1037 (usage, cached tokens and cost)
- [Phoenix cost tracking](https://arize.com/docs/phoenix/tracing/how-to-tracing/cost-tracking)
- [Agno metrics](https://docs.agno.com/sessions/metrics/agent)
- [Agno skills](https://docs.agno.com/skills/overview)
- [Agno team routing](https://docs.agno.com/teams/delegation)
- [OpenRouter prompt caching](https://openrouter.ai/docs/guides/best-practices/prompt-caching)
- [OpenRouter usage accounting](https://openrouter.ai/docs/cookbook/administration/usage-accounting)
