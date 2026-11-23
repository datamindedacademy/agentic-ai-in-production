---
layout: default
outline: 63
tag: 'Lab'
clicks: 2
---

# The bill, line by line

<!--
Not every question costs the same, and not every question comes in as often. So the lab sorts them into six kinds. Customers ask four of them: lookups, look-alikes that read like a lookup but take a sum or a date, allergens and the house rules. The complaint form and Rita each have one. Look at the volumes: 10,000 lookups a day over 50 shops, 750 questions from Rita.

[click] Every kind is one line of the bill: what one question costs, times how many come in a day, times 30. A price lookup costs about $0.00046. Nothing. Times 10,000, times 30: $138 a month. So a line can be big for two reasons: the question is dear, or there are many of them.

[click] And a lower bill only counts if the assistant is still good: every job passes at least 90% of its answers, and every allergen answer is right, every time. A wrong allergen answer puts someone in hospital. A cheap assistant that gives wrong answers is no saving.
-->

<svg class="dg" viewBox="0 0 860 340" style="margin-top: 0.4rem">
  <text x="0" y="14" class="dg-cap">KIND</text>
  <text x="330" y="14" class="dg-cap">QUESTIONS PER DAY, 50 SHOPS</text>
  <g v-for="(r, i) in [
      { k: 'lookup', ex: 'How much is a large fries?', n: 10000, c: 'var(--dm-purple)' },
      { k: 'complaint', ex: 'My fries were cold.', n: 3000, c: 'var(--dm-navy)' },
      { k: 'allergens', ex: 'Allergens in the Bicky Menu?', n: 2500, c: 'var(--dm-purple)' },
      { k: 'lookalike', ex: 'How much are 4 small fries?', n: 2000, c: 'var(--dm-purple)' },
      { k: 'rita', ex: 'Commission in October?', n: 750, c: 'var(--dm-lilac)' },
      { k: 'rules', ex: 'Are your fries vegetarian?', n: 500, c: 'var(--dm-purple)' },
    ]" :key="r.k" :transform="`translate(0 ${30 + i * 34})`">
    <text x="0" y="20" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;font-weight:700">{{ r.k }}</text>
    <text x="110" y="20" class="dg-note" style="font-size:13px">{{ r.ex }}</text>
    <rect x="330" y="6" :width="r.n * 0.019" height="20" rx="3" :style="{ fill: r.c }"/>
    <text :x="338 + r.n * 0.019" y="21" style="font-size:14px;font-weight:700">{{ r.n.toLocaleString('en-US') }}</text>
  </g>
  <g class="dg-note" style="font-size:12px">
    <rect x="0" y="242" width="12" height="12" rx="2" style="fill:var(--dm-purple)"/><text x="18" y="252">customer</text>
    <rect x="90" y="242" width="12" height="12" rx="2" style="fill:var(--dm-navy)"/><text x="108" y="252">complaint</text>
    <rect x="185" y="242" width="12" height="12" rx="2" style="fill:var(--dm-lilac)"/><text x="203" y="252">rita</text>
  </g>
  <g v-click="1">
    <rect x="0" y="270" width="560" height="64" rx="12" style="fill:var(--dm-surface)"/>
    <text x="18" y="296" style="font-size:18px;font-weight:700">one line = $ per question × per day × 30</text>
    <text x="18" y="321" style="font-family:ui-monospace,Menlo,monospace;font-size:14px;fill:var(--dm-purple)">lookup: $0.00046 × 10,000 × 30 = $138 per month</text>
  </g>
  <g v-click="2">
    <text x="610" y="60" class="dg-cap" style="font-size:12px">THE BILL COUNTS ONLY IF</text>
    <g v-for="(c, i) in ['Every job ≥ 90% right', 'Every allergen answer right']" :key="i" :transform="`translate(610 ${78 + i * 58})`">
      <rect width="250" height="44" rx="22" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.5"/>
      <foreignObject x="12" y="10" width="24" height="24"><div class="i-ph-check-circle-fill" style="font-size:24px;color:var(--dm-purple)" /></foreignObject>
      <text x="44" y="28" style="font-size:15px;font-weight:700">{{ c }}</text>
    </g>
  </g>
</svg>
