---
layout: default
outline: 35
tag: Scale and cost
---

# The model has already <span class="dm-accent">read this page</span>

<!--
Now put that cache on the agent loop. Remember: every turn re-reads the whole conversation.

[click] The instructions and tools never change, so after turn 1 they sit in the cache.

[click] And every turn starts with the whole previous turn, word for word, so the history is in the cache too. Only the new message is read fresh. That's prompt caching.

[click] The reused part costs a fraction: 10% of the normal price or less on the main providers, and it's faster too. The catch: "exactly the same" means exactly. One changed character early on and everything after it is read again.
-->

<svg class="dg" viewBox="0 0 940 345" style="margin: 0.2rem auto 0; width: 94%">
  <text x="20" y="14" class="dg-note" style="font-size:13px">LLM TOKENS SENT ON EACH TURN</text>
  <path d="M20 300 H570" class="dg-line"/>
  <text x="20" y="338" class="dg-note" style="font-size:13px">TURN OF THE AGENT LOOP</text>
  <g v-for="i in [1, 2, 3, 4, 5, 6, 7, 8]" :key="i">
    <text :x="55 + (i - 1) * 70" y="318" text-anchor="middle" class="dg-note" style="font-size:14px">{{ i }}</text>
    <rect :x="30 + (i - 1) * 70" y="260" width="50" height="40" style="fill:#b4b3c2"/>
    <rect v-if="i > 1" :x="30 + (i - 1) * 70" :y="260 - (i - 2) * 28" width="50" :height="(i - 2) * 28" style="fill:#d6d6df"/>
    <rect v-if="i > 1" :x="30 + (i - 1) * 70" :y="260 - (i - 1) * 28" width="50" height="28" style="fill:#ecebf1"/>
  </g>
  <g style="font-size:15px">
    <text x="600" y="84">New message</text>
    <text x="600" y="182">History</text>
    <text x="600" y="286">Instructions + tools</text>
  </g>
  <g v-click>
    <rect v-for="i in [1, 2, 3, 4, 5, 6, 7, 8]" :key="i" :x="30 + (i - 1) * 70" y="260" width="50" height="40" style="fill:var(--dm-navy)"/>
    <rect x="22" y="254" width="566" height="48" rx="4" style="fill:none;stroke:var(--dm-purple);stroke-width:2"/>
    <text x="600" y="270" class="dg-cap" style="font-size:12px">KEPT</text>
  </g>
  <g v-click>
    <rect v-for="i in [2, 3, 4, 5, 6, 7, 8]" :key="i" :x="30 + (i - 1) * 70" :y="260 - (i - 2) * 28" width="50" :height="40 + (i - 2) * 28" style="fill:var(--dm-lilac);stroke:var(--dm-purple)"/>
    <path d="M752 92 H762 V300 H752" style="fill:none;stroke:var(--dm-purple);stroke-width:2"/>
    <text x="776" y="150" class="dg-cap" style="font-size:12px">REUSED</text>
  </g>
  <g v-click>
    <g class="dg-node"><rect x="772" y="162" width="160" height="60" rx="4"/></g>
    <text x="852" y="200" text-anchor="middle" style="font-size:22px;font-weight:700">≈ 0.1× price</text>
    <text x="600" y="338" class="dg-note" style="font-size:15px">Same answer, only cheaper and faster.</text>
  </g>
</svg>
