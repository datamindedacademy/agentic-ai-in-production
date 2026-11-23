---
layout: default
outline: 69
tag: 'Lab'
---

# Stuck on exercise 2?

<!--
The model writes the reply before the code knows the offer. Let it write a placeholder, {offer}, and fill it in from OFFER in desk.py after decide(). Thinking off goes on the desk's call only: run_agent with reasoning=THINKING_OFF. When the model's JSON is broken, a crash is a fail: solution/desk.py shows one way out.

The numbers I measured: today's agent $0.00090 a complaint, 35 of 36, 3.4 model calls. The desk with thinking on $0.00026, 36 of 36, one call. Thinking off $0.00007, 36 of 36. Most of the saving comes from the rebuild; the switch is free only because code now does the planning. Thinking off on the general agent went to 26 of 36 and got dearer, 5.2 calls per answer.
-->

<ul class="lab-hints">
  <li><b>How does the offer get into the reply?</b>Let the model write <code v-pre>{offer}</code>, and fill it in with code from <code>OFFER</code>.</li>
  <li><b>Where does thinking go off?</b>Only in the desk's model call: <code>reasoning=THINKING_OFF</code>.</li>
  <li><b>The JSON is broken?</b>A crash is a fail. <code>solution/desk.py</code> shows one way.</li>
</ul>
