---
layout: default
outline: 53
tag: 'What does it cost?'
clicks: 3
---

# The model gateway: budgets and routing

<!--
The third lever needs a definition first. A model gateway is one door between your agents and the model providers: every model call goes through it.

[click] Because everything passes there, it is where you count tokens per user and per team, and enforce the budget from the runaway-cost slide. It is also where the provider keys live. That touches the first term, questions, as a budget.

[click] It is where you pick the model per request: easy requests go to a small model, hard ones to a big one. Who decides what's easy? A rule you write, like "page reading always goes small", or a small model that sorts requests first. That is the price per token again.

[click] One caution: a router is only as good as your evaluation from the last slide, so test the router like a model. And switching models in the middle of a conversation loses the cache; more on that in the trade-offs.
-->

<DmBill :lit="[[], ['questions'], ['questions', 'price'], ['questions', 'price']][$clicks]" />

<svg class="dg" viewBox="0 0 860 212" style="margin-top: 1rem">
  <defs>
    <marker id="arr-54" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-node"><rect x="20" y="75" width="120" height="50" rx="3"/><text x="80" y="105" text-anchor="middle" style="font-size:15px">Agent</text></g>
  <path d="M142 100 H 228" class="dg-line" marker-end="url(#arr-54)"/>
  <g class="dg-solid"><rect x="230" y="50" width="190" height="100" rx="3"/><text x="325" y="94" text-anchor="middle" style="font-size:15px;font-weight:700">Model gateway</text><text x="325" y="116" text-anchor="middle" style="font-size:11px">One door for every model call</text></g>
  <g v-click="1">
    <g class="dg-node"><rect x="230" y="164" width="190" height="28" rx="14"/><text x="325" y="183" text-anchor="middle" style="font-size:12px">budget per user · per team</text></g>
  </g>
  <g class="dg-group"><rect x="480" y="10" width="240" height="182" rx="6"/></g>
  <text x="490" y="28" class="dg-cap">MODEL PROVIDERS</text>
  <g v-if="$clicks < 2">
    <path d="M422 100 H 498" class="dg-line" marker-end="url(#arr-54)"/>
    <g class="dg-ghost"><rect x="500" y="78" width="150" height="44" rx="3"/><text x="575" y="105" text-anchor="middle">Model</text></g>
  </g>
  <g v-click="2">
    <path d="M422 100 C 450 100, 450 70, 498 70" class="dg-line" marker-end="url(#arr-54)"/>
    <path d="M422 100 C 450 100, 450 140, 498 140" class="dg-line" marker-end="url(#arr-54)"/>
    <g class="dg-node"><rect x="500" y="48" width="150" height="44" rx="3"/><text x="575" y="75" text-anchor="middle">Small model</text></g>
    <g class="dg-node"><rect x="500" y="118" width="150" height="44" rx="3"/><text x="575" y="145" text-anchor="middle">Big model</text></g>
    <text x="664" y="75" class="dg-cap">EASY</text>
    <text x="664" y="145" class="dg-cap">HARD</text>
  </g>
</svg>

<div v-click="3" class="flex gap-4 justify-center mt-4">
  <div class="px-4 py-2 rounded-full" style="background: var(--dm-authentic); color: var(--dm-navy)">Test the router like a model</div>
  <div class="px-4 py-2 rounded-full" style="background: var(--dm-authentic); color: var(--dm-navy)">Switching mid-chat loses the cache: see the trade-offs</div>
</div>
