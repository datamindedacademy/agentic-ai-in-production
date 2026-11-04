---
layout: default
outline: 30
tag: Scale and cost
atlas: true
---

# Sometimes you just need a <span class="dm-accent">Volvo</span> (or a PostgreSQL)

<!--
Our first wall was not the model. It was the database.

[click] Hybrid search in Cosmos DB touched all ~800 partitions for every query, about 2,500 request units each. At 40,000 provisioned that's a ceiling of around 16 queries per second, and then errors.

[click] We moved to plain PostgreSQL with vector and full-text search: one node, one transaction, no fan-out. Not exciting. Very reliable. Sometimes you just need a Volvo.
-->

<div class="grid grid-cols-2 gap-6 mt-2">
<div v-click>
<div :class="$clicks > 1 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
<div class="dm-eyebrow dg-cap">BEFORE</div>
<svg class="dg" viewBox="0 0 420 215" style="margin-top: 0.5rem">
  <defs><marker id="arr-33" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g class="dg-node"><rect x="0" y="40" width="90" height="56" rx="3"/></g>
  <text x="45" y="73" text-anchor="middle" style="font-size:15px;font-weight:700">1 query</text>
  <path d="M90 68 L124 68" class="dg-line" marker-end="url(#arr-33)"/>
  <path d="M128 68 L158 20 M128 68 L158 44 M128 68 L158 68 M128 68 L158 92 M128 68 L158 116" class="dg-line-soft"/>
  <g v-for="r in 6" :key="r">
    <rect v-for="c in 17" :key="c" :x="162 + (c - 1) * 15" :y="14 + (r - 1) * 20" width="12" height="16" class="dg-block-soft"/>
  </g>
  <text x="0" y="158" class="dg-cap" style="font-size:15px">~800 PARTITIONS · ALL TOUCHED</text>
  <text x="0" y="184" style="font-size:16px;font-weight:700">2,500 request units each</text>
  <text x="0" y="208" style="font-size:16px;font-weight:700">40,000 request units provisioned</text>
</svg>
<div class="mt-3">
<Stat value="≈16" label="queries per second, then errors" />
</div>
</div>
</div>
<div v-click>
<div class="dm-eyebrow dg-cap">AFTER</div>
<svg class="dg" viewBox="0 0 420 215" style="margin-top: 0.5rem">
  <defs><marker id="arr-33b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g class="dg-node"><rect x="0" y="62" width="90" height="56" rx="3"/></g>
  <text x="45" y="95" text-anchor="middle" style="font-size:15px;font-weight:700">1 query</text>
  <path d="M90 90 L144 90" class="dg-line" marker-end="url(#arr-33b)"/>
  <g class="dg-solid"><rect x="148" y="30" width="272" height="120" rx="3"/></g>
  <text x="168" y="70" style="font-size:22px;font-weight:700;fill:#fff">PostgreSQL</text>
  <text x="168" y="98" class="dg-cap" style="font-size:15px;fill:#b3a7f2">ONE NODE</text>
  <text x="168" y="128" style="font-size:16px;fill:#fff">vector + full-text search</text>
</svg>
<div class="mt-3 text-lg font-bold">PostgreSQL: one node, no fan-out</div>
</div>
</div>
