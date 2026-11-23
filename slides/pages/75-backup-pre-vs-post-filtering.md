---
layout: default
outline: 75
tag: 'Backup'
clicks: 4
---

# Filter before or after the <span class="dm-accent">search</span>

<!--
Every document has an access level, and each user may see only some of them. So when the agent searches, where do you apply that check? The easy way: search everything, then drop what the user can't see.

[click] Search returns the top ten documents.

[click] All ten turn out to be forbidden.

[click] The answer is empty, even though allowed documents exist further down the list. Filter after the search and the answer can come back empty.

[click] The other way: filter before you search, so only allowed documents are candidates. The results are right, but now the permissions must live inside the search index. [speaker: say which search filters before, which after]
-->

<svg class="dg" viewBox="0 0 860 330" style="margin-top: 0.5rem">
  <defs><marker id="arr-63" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g v-for="(l, k) in [{ y: 30, cap: 'FILTER AFTER', t: ['Search all', 'documents'] }, { y: 205, cap: 'FILTER BEFORE', t: ['Only what this', 'user may see'] }]" :key="k" :style="{ opacity: $clicks >= [1, 4][k] ? 1 : 0, transition: 'opacity 0.3s' }">
    <text x="10" :y="l.y - 12" class="dg-cap" style="font-size:13px">{{ l.cap }}</text>
    <text x="10" :y="l.y + 20" style="font-size:15px;font-weight:700">{{ l.t[0] }}</text>
    <text x="10" :y="l.y + 38" style="font-size:15px;font-weight:700">{{ l.t[1] }}</text>
    <path :d="`M146 ${l.y + 23} H182`" class="dg-line" marker-end="url(#arr-63)"/>
    <g v-for="i in 10" :key="i" :transform="`translate(${140 + i * 50} ${l.y})`">
      <path d="M0 0 h28 l10 10 v36 h-38 z" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
      <path d="M28 0 v10 h10" style="fill:none;stroke:#080635;stroke-width:1.5"/>
      <path d="M7 18 h22 M7 26 h22 M7 34 h14" style="stroke:#9a98ad;stroke-width:2"/>
    </g>
  </g>
  <g v-for="i in 10" :key="i" :transform="`translate(${176 + i * 50} 74)`" :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <circle r="10" style="fill:#fc6b51"/>
    <path d="M-4 -4 L4 4 M4 -4 L-4 4" style="stroke:#fff;stroke-width:2.5;stroke-linecap:round"/>
  </g>
  <g v-click="3">
    <text x="700" y="58" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#9a98ad">…</text>
    <g v-for="(n, j) in ['#11', '#12']" :key="n" :transform="`translate(${730 + j * 52} 30)`">
      <path d="M0 0 h28 l10 10 v36 h-38 z" style="fill:#fff;stroke:#080635;stroke-width:1.5"/>
      <path d="M28 0 v10 h10" style="fill:none;stroke:#080635;stroke-width:1.5"/>
      <path d="M7 18 h22 M7 26 h22 M7 34 h14" style="stroke:#9a98ad;stroke-width:2"/>
      <circle cx="36" cy="44" r="10" style="fill:#543edc"/>
      <path d="M31 44 l3.5 3.5 l6.5 -7" style="fill:none;stroke:#fff;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round"/>
      <text x="19" y="72" text-anchor="middle" class="dg-note" style="font-size:13px">{{ n }}</text>
    </g>
    <path d="M440 92 V112" class="dg-line" marker-end="url(#arr-63)"/>
    <g class="dg-node"><rect x="360" y="116" width="160" height="36" rx="4" style="stroke:#fc6b51;stroke-width:2"/></g>
    <text x="440" y="140" text-anchor="middle" style="font-size:16px;font-weight:700">Empty answer</text>
    <text x="536" y="140" class="dg-note" style="font-size:13.5px">Allowed documents were at #11 and beyond</text>
  </g>
  <line x1="0" y1="172" x2="860" y2="172" :style="{ stroke: '#cacdf9', strokeWidth: 1.5, strokeDasharray: '5 5', opacity: $clicks >= 4 ? 1 : 0 }"/>
  <g :style="{ opacity: $clicks >= 4 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g v-for="i in 10" :key="i" :transform="`translate(${176 + i * 50} 249)`">
      <circle r="10" style="fill:#543edc"/>
      <path d="M-5 0 l3.5 3.5 l6.5 -7" style="fill:none;stroke:#fff;stroke-width:2.5;stroke-linecap:round;stroke-linejoin:round"/>
    </g>
    <path d="M440 267 V287" class="dg-line" marker-end="url(#arr-63)"/>
    <g class="dg-solid"><rect x="360" y="291" width="160" height="36" rx="4"/></g>
    <text x="440" y="315" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">Answer</text>
    <text x="536" y="315" class="dg-note" style="font-size:13.5px">Right results, but permissions must live in the index</text>
  </g>
</svg>
