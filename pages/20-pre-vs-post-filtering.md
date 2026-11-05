---
layout: default
outline: 20
tag: Access and identity
clicks: 4
---

# Filter after the search and the answer <span class="dm-accent">can come back empty</span>

<!--
Atlas has those rules. So where does it apply them? The easy way: search everything, then drop what the researcher can't see.

[click] Search returns the top ten documents.

[click] All ten turn out to be forbidden.

[click] The answer is empty, even though allowed documents exist further down the list.

[click] The other way: filter before you search, so only allowed documents are candidates. The results are right, but now the permissions must live inside the search index. Atlas uses both, depending on the kind of search.
-->

<svg class="dg" viewBox="0 0 860 330" style="margin-top: 1rem">
  <defs><marker id="arr-18" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g v-click>
    <text x="10" y="22" class="dg-cap">FOUND BY THE SEARCH</text>
    <g v-for="i in 10" :key="i" class="dg-node"><rect :x="10 + (i - 1) * 56" y="34" width="46" height="46" rx="3"/></g>
  </g>
  <g v-click>
    <path v-for="i in 10" :key="i" :d="`M${16 + (i - 1) * 56} 40 L${50 + (i - 1) * 56} 74 M${50 + (i - 1) * 56} 40 L${16 + (i - 1) * 56} 74`" class="dg-line" style="stroke:var(--dm-muted)"/>
    <text x="10" y="102" class="dg-cap">NOT ALLOWED FOR THIS USER</text>
  </g>
  <g v-click>
    <g class="dg-dim">
      <text x="584" y="22" class="dg-cap">ALLOWED, NEVER RETURNED</text>
      <g v-for="i in 4" :key="i" class="dg-node"><rect :x="584 + (i - 1) * 56" y="34" width="46" height="46" rx="3"/><path :d="`M${594 + (i - 1) * 56} 58 l8 8 l16 -16`" class="dg-line"/></g>
    </g>
    <path d="M265 112 V136" class="dg-line" marker-end="url(#arr-18)"/>
    <g class="dg-node"><rect x="165" y="140" width="200" height="44" rx="4"/></g>
    <text x="265" y="168" text-anchor="middle" style="font-size:16px;font-weight:700">Empty answer</text>
  </g>
  <g v-click>
    <text x="10" y="236" class="dg-cap">FILTER FIRST</text>
    <g v-for="i in 4" :key="i" class="dg-solid"><rect :x="10 + (i - 1) * 56" y="248" width="46" height="46" rx="3"/><path :d="`M${20 + (i - 1) * 56} 272 l8 8 l16 -16`" class="dg-line" style="stroke:#fff"/></g>
    <text x="260" y="278" style="font-size:18px">Permissions in the index</text>
  </g>
</svg>
