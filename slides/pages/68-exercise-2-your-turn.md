---
layout: default
outline: 68
tag: 'Lab'
clicks: 1
---

# Exercise 2: Your turn

<!--
Two of them. Reading what the customer means, and writing the reply. Finding an order is the same query every time, the refund rules are four lines of if, the amount is arithmetic.

[click] So you rebuild the desk: code does the steps with one right answer, and the model does the reading and the writing in one call, without tools. desk.py has the code steps ready, with tests. What is missing is handle(), the function that puts them together. Then you ask: does that one call still need to think? Switch thinking off for that call, and measure. And last, 18 complaints the desk has never seen. Thirty minutes.
-->

<svg class="dg" viewBox="0 0 860 220" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-68" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-navy)"/></marker>
  </defs>
  <g class="dg-note" style="font-size:12px">
    <rect x="690" y="2" width="12" height="12" rx="2" style="fill:var(--dm-navy)"/><text x="708" y="12">code</text>
    <rect x="760" y="2" width="12" height="12" rx="2" style="fill:var(--dm-purple)"/><text x="778" y="12">model</text>
  </g>
  <g v-for="(lane, li) in [
      { cap: 'TODAY', boxes: [['m', 'Model', 'picks SQL and the rules'], ['m', 'Model', 'rule, amount, reply'], ['m', 'Model', 'the checker']] },
      { cap: 'THE DESK', boxes: [['c', 'Code', 'get_order()'], ['m', 'Model, no tools', 'what is it about? + reply'], ['c', 'Code', 'decide()']] },
    ]" :key="li" :transform="`translate(0 ${30 + li * 110})`" :style="{ opacity: $clicks >= li ? 1 : 0, transition: 'opacity 0.3s' }">
    <text x="0" y="0" class="dg-cap" style="font-size:12px">{{ lane.cap }}</text>
    <rect x="0" y="22" width="110" height="40" rx="20" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.2"/>
    <text x="55" y="47" text-anchor="middle" style="font-size:14px">Complaint</text>
    <g v-for="(b, i) in lane.boxes" :key="i" :transform="`translate(${145 + i * 180} 12)`">
      <path d="M-33 30 H-4" class="dg-line" marker-end="url(#arr-68)"/>
      <rect width="150" height="60" rx="10" :style="{ fill: b[0] === 'c' ? 'var(--dm-navy)' : 'var(--dm-purple)' }"/>
      <text x="75" y="26" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#fff">{{ b[1] }}</text>
      <text x="75" y="45" text-anchor="middle" :style="{ fontSize: '12px', fill: '#e9edff', fontFamily: b[2].endsWith('()') ? 'ui-monospace,Menlo,monospace' : 'inherit' }">{{ b[2] }}</text>
    </g>
    <path d="M657 42 H686" class="dg-line" marker-end="url(#arr-68)"/>
    <rect x="690" y="22" width="170" height="40" rx="20" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.2"/>
    <text x="775" y="47" text-anchor="middle" style="font-size:14px">Reply + DECISION</text>
  </g>
</svg>

<div class="lab-task" style="margin-top: 1rem">Write <code>handle()</code>, measure it, switch thinking off, and run 18 complaints it has never seen.</div>

<div class="lab-meta" style="margin-top: 1rem"><code>exercises/exercise2</code> · 30 minutes</div>
