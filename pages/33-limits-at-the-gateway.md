---
layout: default
outline: 33
clicks: 2
tag: Scale and cost
---

# Give every user a prepaid card, <span class="dm-accent">checked at the gateway</span>

<!--
Counting requests isn't enough, because one request can be a thousand tokens or a hundred thousand. Think prepaid phone card: you count what's spent, not how many calls.

[click] Put a gateway between your agent and the model,

[click] and give it token limits per minute and a monthly quota per user or per team. Azure API Management has a policy for exactly this; LiteLLM does budgets per key, team and user. In Atlas we started with request limits; token budgets are the next step.
-->

<div style="display: grid; margin-top: 3rem">
  <div class="text-center" style="grid-area: 1 / 1; align-self: center; transition: opacity 0.3s" :style="{ opacity: $clicks < 1 ? 1 : 0 }">
    <div class="i-ph-credit-card-bold text-7xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 text-lg">Count what's spent, not how many calls</div>
  </div>
  <svg v-click class="dg" viewBox="0 0 860 300" style="grid-area: 1 / 1">
    <defs><marker id="arr-36" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
    <g :class="$clicks > 1 ? 'dg-dim' : ''">
      <g class="dg-node"><rect x="20" y="20" width="170" height="64" rx="4"/></g>
      <text x="105" y="58" text-anchor="middle" style="font-size:16px;font-weight:700">Agent</text>
      <path d="M190 52 H300" class="dg-line" marker-end="url(#arr-36)"/>
      <path d="M554 52 H664" class="dg-line" marker-end="url(#arr-36)"/>
      <g class="dg-node"><rect x="668" y="20" width="172" height="64" rx="4"/></g>
      <text x="754" y="58" text-anchor="middle" style="font-size:16px;font-weight:700">Model</text>
    </g>
    <g class="dg-solid">
      <rect x="304" y="14" width="250" height="76" rx="4"/>
      <text x="324" y="38" class="dg-cap">ENFORCED</text>
      <text x="324" y="66" style="font-size:18px;font-weight:700">LLM gateway</text>
    </g>
    <g :style="{ opacity: $clicks > 1 ? 1 : 0, transition: 'opacity 0.3s' }">
      <path d="M429 90 V130" class="dg-line"/>
      <g class="dg-node"><rect x="299" y="130" width="260" height="44" rx="22" style="stroke:var(--dm-navy)"/></g>
      <text x="429" y="158" text-anchor="middle" style="font-size:15px;font-weight:700">Tokens per minute</text>
      <g class="dg-node"><rect x="299" y="188" width="260" height="44" rx="22" style="stroke:var(--dm-navy)"/></g>
      <text x="429" y="216" text-anchor="middle" style="font-size:15px;font-weight:700">Monthly quota</text>
      <g class="dg-node"><rect x="299" y="246" width="260" height="44" rx="22" style="stroke:var(--dm-navy)"/></g>
      <text x="429" y="274" text-anchor="middle" style="font-size:15px;font-weight:700">Per user and team</text>
    </g>
  </svg>
</div>
