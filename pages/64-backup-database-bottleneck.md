---
layout: default
outline: 64
tag: 'Backup'
practice: true
---

# Database <span class="dm-accent">bottleneck</span>

<!--
The first wall in our load test was not the model. It was the database.

[click] We got about 16 searches a second, and then errors. The cause: hybrid search, vector plus keyword, touched all of the roughly 800 partitions for every query. Each query cost about 2,500 capacity units. We had 40,000 provisioned: 40,000 divided by 2,500 is about 16 queries a second.

[click] The fix: we moved to plain PostgreSQL with vector and full-text search. One node, one transaction, no fan-out. Not exciting. Very reliable. Sometimes you just need a Volvo.
-->

<div class="grid grid-cols-2 gap-6 mt-2">
<div v-click>
<div :class="$clicks > 1 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
<div class="dm-eyebrow dg-cap">BEFORE</div>
<svg class="dg" viewBox="0 0 420 190" style="margin-top: 0.5rem">
  <defs><marker id="arr-65" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g class="dg-node"><rect x="0" y="40" width="90" height="56" rx="3"/></g>
  <text x="45" y="73" text-anchor="middle" style="font-size:15px;font-weight:700">1 query</text>
  <path d="M90 68 L124 68" class="dg-line" marker-end="url(#arr-65)"/>
  <path d="M128 68 L162 22 M128 68 L162 42 M128 68 L162 62 M128 68 L162 82 M128 68 L162 102 M128 68 L162 122" class="dg-line-soft"/>
  <g v-for="r in 6" :key="r">
    <rect v-for="c in 17" :key="c" :x="162 + (c - 1) * 15" :y="14 + (r - 1) * 20" width="12" height="16" class="dg-block-soft"/>
  </g>
  <text x="0" y="158" class="dg-cap" style="font-size:15px">~800 PARTITIONS · ALL TOUCHED</text>
  <text x="0" y="184" style="font-size:16px;font-weight:700">40,000 provisioned ÷ 2,500 per query ≈ 16 / s</text>
</svg>
<div class="mt-3">
<Stat value="≈16" label="queries per second, then errors" />
</div>
</div>
</div>
<div v-click>
<div class="dm-eyebrow dg-cap">AFTER</div>
<svg class="dg" viewBox="0 0 420 190" style="margin-top: 0.5rem">
  <defs><marker id="arr-65b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g class="dg-node"><rect x="0" y="40" width="90" height="56" rx="3"/></g>
  <text x="45" y="73" text-anchor="middle" style="font-size:15px;font-weight:700">1 query</text>
  <path d="M90 68 L144 68" class="dg-line" marker-end="url(#arr-65b)"/>
  <g class="dg-solid"><rect x="148" y="8" width="272" height="120" rx="3"/></g>
  <text x="168" y="48" style="font-size:22px;font-weight:700;fill:#fff">PostgreSQL</text>
  <text x="168" y="76" class="dg-cap" style="font-size:15px;fill:#b3a7f2">ONE NODE · NO FAN-OUT</text>
  <text x="168" y="106" style="font-size:16px;fill:#fff">vector + full-text search</text>
</svg>
</div>
</div>
