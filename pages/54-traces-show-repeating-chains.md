---
layout: default
outline: 54
tag: From skills to sandboxes
clicks: 2
atlas: true
---

# The traces showed the <span class="dm-accent">same dance</span> every time

<!--
Skills are flexible, and flexibility costs. When we read the traces for one kind of question, we saw the agent doing the same dance over and over:

[click] load a skill, read its notes, search metadata, search slides, look up people, load the next skill…

[click] Same steps, same order. When the agent always walks the same path, that path should be code.
-->

<svg class="dg" viewBox="0 0 860 345">
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <text x="0" y="14" class="dg-cap">THIS TRACE · $0.09</text>
    <text x="430" y="14" text-anchor="end" class="dg-cap">TOKENS SO FAR</text>
  </g>
  <g v-for="(r, i) in [
      ['llm', 'model call', '2,242'],
      ['tool', 'load skill ×4'],
      ['llm', 'model call', '8,172'],
      ['tool', 'read skill notes ×2'],
      ['llm', 'model call', '12,898'],
      ['tool', 'search documents'], ['tool', 'search slides ×2'],
      ['llm', 'model call', '26,125'],
      ['tool', 'look up people'],
      ['llm', 'model call', '30,488'],
      ['tool', 'search documents'], ['tool', 'look up people'],
      ['llm', 'model call', '36,827'],
      ['tool', 'render diagram'],
      ['llm', 'model call', '37,957'],
    ]" :key="i" :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s', transitionDelay: ($clicks >= 1 ? i * 70 : 0) + 'ms' }">
    <rect v-if="r[0] === 'tool'" x="0" :y="24 + i * 21" width="440" height="21" style="fill: var(--dm-authentic)"/>
    <rect v-if="r[0] === 'tool'" x="0" :y="24 + i * 21" width="4" height="21" style="fill: var(--dm-purple)"/>
    <text :x="r[0] === 'tool' ? 30 : 12" :y="39 + i * 21" style="font-size:15px" :style="{ fill: r[0] === 'llm' ? 'var(--dm-muted)' : 'var(--dm-navy)', fontWeight: r[0] === 'tool' ? 600 : 400 }">{{ r[1] }}</text>
    <text v-if="r[2]" x="430" :y="39 + i * 21" text-anchor="end" style="font-size:15px;fill:var(--dm-muted)">{{ r[2] }}</text>
  </g>
  <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <path d="M452 48 H462 V339 H452" class="dg-line" style="stroke:var(--dm-purple);stroke-width:2"/>
    <text x="482" y="190" style="font-size:22px;font-weight:700">Same steps,</text>
    <text x="482" y="217" style="font-size:22px;font-weight:700">same order</text>
  </g>
</svg>
