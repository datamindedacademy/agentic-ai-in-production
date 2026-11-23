---
layout: default
outline: 66
tag: 'Lab'
---

# Stuck on exercise 1?

<!--
For when someone is stuck; the slide says where to look, the notes say what to tell them. The lookups are the biggest line: one is cheap, and there are 10,000 a day. A price lookup makes three or four model calls: one to pick the tool, one to write the answer, one for the checker. Each call of the agent sends the whole prompt and all four tool descriptions again; the checker's call is small, it gets only the question and the answer. Thinking tokens are output tokens, the dear side: $0.47 against $0.15 per million. The two things added later: the checker, a second model call on every answer, added after a wrong allergen answer, and the timestamp at the top of the prompt, added for "are you open right now?", which breaks the cache. And the same assistant came out at $338 one day and $390 three days later: a saving under 10% is not shown by one run.
-->

<ul class="lab-hints">
  <li><b>Which line to start with?</b>A line is two numbers: $ per question × per day. Look at both.</li>
  <li><b>Which calls did the customer need?</b>Count the model calls in one trace in Phoenix.</li>
  <li><b>Out of ideas?</b>Every idea cuts the calls, the tokens per call or the price per token.</li>
</ul>
