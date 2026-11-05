---
layout: default
outline: 11
tag: Intro
agent: refund
---

# Give it a till, and <span class="dm-accent">mistakes cost money</span>

<!--
Same picture, a different agent. The refund agent works for customer support: it reads a customer's message and looks up the order, which is reading again, like Atlas.

[click] The new part is the second tool: it pays the refund, through a payments API. Now the agent doesn't only look at the world, it changes it. Think of a cashier: the one who can open the till.

[click] That's more freedom: it picks from tools that change things.

[click] So the extra risk is not a wrong answer, it's a wrong action: it acts on the wrong order, and the money is gone. Atlas can't show us this one, so we borrowed this agent. It comes back at slide 22, when the question becomes what happens if the agent can act, not only read.
-->

<div class="flex items-center gap-4">
  <div class="i-ph-receipt-bold text-5xl" style="color: var(--dm-purple)" />
  <div class="text-3xl font-bold">Refund agent</div>
  <div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; letter-spacing: 0.14em; font-size: 15px; color: var(--dm-purple)">ACTS</div>
</div>

<svg class="dg" viewBox="0 0 860 180">
  <defs><marker id="arr-11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g class="dg-dim">
    <circle cx="20" cy="82" r="7" class="dg-line"/>
      <path d="M20 89 V106 M9 95 H31 M20 106 L11 120 M20 106 L29 120" class="dg-line"/>
      <text x="20" y="138" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>
      <path d="M36 100 H58" class="dg-line" marker-end="url(#arr-11)"/>
      <g class="dg-solid"><rect x="60" y="78" width="130" height="44" rx="3"/><text x="125" y="105" text-anchor="middle" style="font-size:14px">Agent loop</text></g><g class="dg-node"><rect x="60" y="12" width="130" height="38" rx="3"/><text x="125" y="36" text-anchor="middle" style="font-size:14px">LLM</text></g>
      <path d="M125 52 V76" class="dg-line" marker-start="url(#arr-11)" marker-end="url(#arr-11)"/><g class="dg-group"><rect x="240" y="20" width="270" height="150" rx="6"/></g><text x="250" y="36" class="dg-cap">TOOLS</text>
    <path d="M190 100 H238" class="dg-line" marker-end="url(#arr-11)"/><g class="dg-group"><rect x="560" y="20" width="300" height="150" rx="6"/></g><text x="570" y="36" class="dg-cap">WHAT THEY TOUCH</text>
    <g class="dg-node"><rect x="252" y="44" width="246" height="40" rx="3"/><text x="375.0" y="69.0" text-anchor="middle" style="font-size:14px">Look up order</text></g><path d="M498 64 H570" class="dg-line" marker-end="url(#arr-11)"/><g class="dg-node"><rect x="572" y="44" width="276" height="40" rx="3"/><text x="710.0" y="69.0" text-anchor="middle" style="font-size:14px">Orders</text></g>
  </g>
  <g v-click>
    <g class="dg-node"><rect x="252" y="110" width="246" height="40" rx="3" style="fill:#e9edff;stroke-width:2"/><text x="375.0" y="135.0" text-anchor="middle" style="font-size:14px">Pay refund</text></g><path d="M498 130 H570" class="dg-line" marker-end="url(#arr-11)"/><g class="dg-node"><rect x="572" y="110" width="276" height="40" rx="3" style="fill:#e9edff;stroke-width:2"/><text x="710.0" y="135.0" text-anchor="middle" style="font-size:14px">Payments API</text></g>
  </g>
</svg>

<svg class="dg" viewBox="0 0 860 110">
  
  <g class="dg-dim"><text x="0" y="10" class="dg-cap">FREEDOM</text><path d="M0 30 H852" class="dg-line" style="stroke:var(--dm-muted)" marker-end="url(#arr-11)"/><circle cx="130" cy="30" r="8" style="fill:var(--dm-muted)"/><circle cx="430" cy="30" r="8" style="fill:#fff;stroke:var(--dm-muted);stroke-width:1.5"/><circle cx="730" cy="30" r="8" style="fill:#fff;stroke:var(--dm-muted);stroke-width:1.5"/><text x="130" y="62" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">Picks from read-only tools</text><text x="730" y="62" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">Writes its own code</text><text x="0" y="82" class="dg-cap">EXTRA RISK</text><text x="130" y="102" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">Wrong person sees a document</text></g>
  <g v-click><path d="M130 30 H430" style="stroke:var(--dm-purple);stroke-width:3"/><circle cx="430" cy="30" r="11" style="fill:var(--dm-purple)"/><text x="430" y="62" text-anchor="middle" style="font-size:16px;font-weight:700">Picks from tools that change things</text></g>
  <g v-click><text x="430" y="102" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">Wrong order paid, money gone</text></g>
</svg>


