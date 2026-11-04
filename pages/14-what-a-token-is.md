---
layout: default
outline: 14
tag: Access and identity
clicks: 4
---

# An access token is a <span class="dm-accent">hotel key card</span>

<!--
One word means two things today. Later, a token is a piece of text the model reads. Here it's a pass. Think of a hotel key card. The front desk checks your ID once and hands you a card.

[click] The card knows who you are.

[click] It opens your room and the gym, nothing else.

[click] It stops working on Sunday.

[click] And every door checks the card itself, without calling the front desk, because the hotel signed it. An access token is exactly that: the identity provider signs it once, and every API checks who it belongs to, what it opens and when it expires.
-->

<svg class="dg" viewBox="0 0 860 280" style="margin-top: 1rem">
  <g class="dg-node"><rect x="130" y="10" width="600" height="262" rx="14"/></g>
  <text x="160" y="46" class="dg-cap">ACCESS TOKEN</text>
  <text x="700" y="46" text-anchor="end" class="dg-cap">EXAMPLE</text>
  <g v-click>
    <text x="160" y="98" class="dg-cap">WHO</text>
    <text x="360" y="98" style="font-size:20px;font-weight:700">Ana</text>
  </g>
  <g v-click>
    <text x="160" y="144" class="dg-cap">OPENS</text>
    <text x="360" y="144" style="font-size:20px;font-weight:700">payments API</text>
  </g>
  <g v-click>
    <text x="160" y="190" class="dg-cap">EXPIRES</text>
    <text x="360" y="190" style="font-size:20px;font-weight:700">in 1 hour</text>
  </g>
  <g v-click>
    <text x="160" y="236" class="dg-cap">SIGNED BY</text>
    <text x="360" y="236" style="font-size:20px;font-weight:700">identity provider</text>
  </g>
</svg>

<p v-after class="text-center mt-4 text-sm" style="color: var(--dm-muted)">Not the LLM tokens of the cost section</p>
