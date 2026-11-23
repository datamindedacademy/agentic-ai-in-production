---
layout: default
outline: 51
tag: 'What does it cost?'
clicks: 4
---

# Caching as a lever

<!--
The first lever is the price per token. Remember the book where you start again from page one at every turn? A cache is a bookmark: what you already read is not read again, as long as nobody changed those pages. The provider keeps its work on the start of your prompt, and when the next request starts exactly the same, that part comes from the cache.

[click] The instructions and tools never change, so after turn 1 they sit in the cache.

[click] And every turn starts with the whole previous turn, word for word, so the history is in the cache too. Only the new message is read fresh.

[click] The part from the cache costs a fraction of the normal price, and it is faster too. The answer is the same; only the work is less.

[click] The catch: the bookmark only holds if every page before it is unchanged. Change one character early on and everything after it is read again at full price. That catch comes back in the trade-offs at the end of this section. The rules to keep the start stable are in the backup.
-->

<DmBill :lit="['price']" />

<svg class="dg" viewBox="0 0 860 262" style="margin-top: 0.6rem">
  <g class="dg-dim">
    <line x1="50" y1="232" x2="600" y2="232" class="dg-line"/>
    <g v-for="t in 8" :key="t">
      <rect :x="60 + (t - 1) * 66" :y="232 - 50" width="46" height="50" fill="#080635"/>
      <rect v-if="t > 1" :x="60 + (t - 1) * 66" :y="232 - 50 - (t - 1) * 18" width="46" :height="(t - 1) * 18" fill="#cdd0d8"/>
      <rect :x="60 + (t - 1) * 66" :y="232 - 50 - (t - 1) * 18 - 18" width="46" height="18" fill="#543edc"/>
      <text :x="83 + (t - 1) * 66" y="250" text-anchor="middle" class="dg-note">Turn {{ t }}</text>
    </g>
  </g>
  <g v-click="1">
    <rect x="60" y="182" width="46" height="50" fill="#080635"/>
    <rect v-for="t in 7" :key="t" :x="60 + t * 66" y="182" width="46" height="50" fill="#cacdf9"/>
    <rect x="660" y="34" width="14" height="14" fill="#cacdf9"/><text x="682" y="46" style="font-size:14px">From cache</text>
  </g>
  <g v-click="2">
    <rect v-for="t in 7" :key="t" :x="60 + t * 66" :y="182 - t * 18" width="46" :height="t * 18" fill="#cacdf9"/>
    <rect v-for="t in 8" :key="'f' + t" :x="60 + (t - 1) * 66" :y="182 - (t - 1) * 18 - 18" width="46" height="18" fill="#080635"/>
    <rect x="660" y="62" width="14" height="14" fill="#080635"/><text x="682" y="74" style="font-size:14px">Read fresh</text>
  </g>
  <g v-click="3">
    <g class="dg-node"><rect x="660" y="100" width="200" height="34" rx="17"/><text x="760" y="122" text-anchor="middle" style="font-size:14px;font-weight:700">a fraction of the price</text></g>
    <text x="660" y="156" class="dg-note" style="font-size:13px">Same answer, cheaper and faster.</text>
  </g>
  <g v-click="4">
    <rect x="522" y="38" width="46" height="162" fill="#080635"/>
    <path d="M514 200 H574" style="stroke:#fc6b51;stroke-width:3"/>
    <text x="580" y="197" style="font-size:12px;font-weight:700;fill:#fc6b51">1 character</text>
    <text x="580" y="212" style="font-size:12px;font-weight:700;fill:#fc6b51">changed</text>
    <g class="dg-node"><rect x="660" y="184" width="200" height="30" rx="15"/><text x="760" y="204" text-anchor="middle" style="font-size:13px">Matches from the start only</text></g>
  </g>
</svg>
