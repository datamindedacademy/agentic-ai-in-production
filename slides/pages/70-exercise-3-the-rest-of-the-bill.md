---
layout: default
outline: 70
tag: 'Lab'
---

# Exercise 3: The rest of the bill

<!--
This is the bill you start exercise 3 from, with the finished desk in place. The complaints line went from $78 to $6 a month. The bill went from $390 to $274. Be honest about that drop: $72 of the $116 is the desk. The rest is the difference between two runs, the lookups and the allergens came out cheaper and nothing changed there. What is left of the bill is yours. Take your list of ideas from exercise 1. You have seen two patterns work now: code where there is one right answer, and thinking only where there is something to think about. Where would you cut next? Let the room answer.

Numbers from the trainer's run of 23 November 2026 (exercises/TRAINER.md).
-->

<svg class="dg" viewBox="0 0 860 280" style="margin-top: 0.4rem">
  <text x="0" y="12" class="dg-cap" style="font-size:11px">$ PER MONTH, AT THE START OF EXERCISE 3</text>
  <g v-for="(r, i) in [
      { k: 'lookup', v: 140.92 },
      { k: 'allergens', v: 55.99 },
      { k: 'lookalike', v: 42.56 },
      { k: 'rita', v: 16.94 },
      { k: 'rules', v: 11.25 },
      { k: 'complaint', v: 6.30, was: 78.01 },
    ]" :key="r.k" :transform="`translate(0 ${26 + i * 36})`">
    <text x="0" y="21" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;font-weight:700">{{ r.k }}</text>
    <template v-if="r.was">
      <rect x="120" y="6" :width="r.was * 3.6" height="22" rx="3" style="fill:none;stroke:var(--dm-muted);stroke-width:1.2;stroke-dasharray:4 3"/>
      <text :x="128 + r.was * 3.6" y="22" class="dg-note" style="font-size:13px">was ${{ Math.round(r.was) }}</text>
    </template>
    <rect x="120" y="6" :width="r.v * 3.6" height="22" rx="3" :style="{ fill: r.was ? 'var(--dm-purple)' : 'var(--dm-navy)' }"/>
    <text :x="128 + r.v * 3.6" y="22" :style="{ fontSize: '14px', fontWeight: 700, fill: r.was ? 'var(--dm-purple)' : 'var(--dm-navy)' }">${{ Math.round(r.v) }}</text>
  </g>
  <line x1="0" y1="250" x2="640" y2="250" class="dg-line" style="stroke:var(--dm-card-border)"/>
  <text x="0" y="274" style="font-size:17px;font-weight:700">Bill: $390 → $274 per month</text>
</svg>

<div class="lab-ask" style="margin-top: 1rem">Where would you cut next?</div>
