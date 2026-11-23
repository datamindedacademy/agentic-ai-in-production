# Hints, exercise 2

Two levels. Read the first, try again, and only then read the second.

**Level 1 (the desk).** `handle()` is four steps, and three of them are one line. The model call gets the complaint and the order as text, and a system prompt that says which JSON you want back. `decide()` does the rest. For the offer: let the model write a placeholder where the offer goes, and let your code fill it in.

**Level 2 (the desk).** The pieces:

```python
found = re.search(r"order (\d+)", question)
order = get_order(int(found.group(1))) if found else None
if order is None:
    return run_agent(question, **trace)  # no order to apply the rules to: today's agent takes it
result = run_agent(f"{question}\n\nOrder: {json.dumps(order)}", PROMPT, tools=[], **trace)
if result.error:
    return result  # the call failed: there is no answer to read
read = json.loads(re.search(r"\{.*\}", result.answer, re.S).group())
decision, amount = decide(order, read["kind"], read.get("items") or [])
reply = read["reply"].replace("{offer}", OFFER[decision].format(amount=amount))
result.answer = f"{reply}\nDECISION: {decision} {amount:.2f}"
```

`PROMPT` tells the model what `kind` can be ("item", "food", "late", "other"), that `items` holds only products that are on the order, and that it writes `{offer}` where the offer goes. Then, in `frituur/assistant.py`: `from frituur import desk`, and `if job == "complaint": return desk.handle(question, **trace)` as the first lines of `answer()`.

**Level 2 (when the JSON is broken).** Sometimes the model's answer is not the JSON you asked for. What should the desk do then? A crash is a fail. `solution/desk.py` shows one way.

**Part B (thinking off).** `run_agent(f"...", PROMPT, tools=[], reasoning=THINKING_OFF, **trace)`. Import `THINKING_OFF` from `frituur.agent`. Only in the desk: the general agent stays as it is.

The whole thing is in `solution/`. To try it: `cp solution/assistant.py solution/desk.py frituur/`.
