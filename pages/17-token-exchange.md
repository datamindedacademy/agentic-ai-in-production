---
layout: default
outline: 17
tag: Access and identity
---

# Give each tool its own key card, with <span class="dm-accent">the user's name</span> on it

<!--
The fix is to carry the customer through the whole chain. Back to the hotel.

[click] The customer arrives with their own card, made out for the agent.

[click] The agent goes to the front desk, the identity provider, and swaps it. This is OAuth token exchange.

[click] It gets a new card that opens only the payments API, and that says two things: this is the customer, and this agent is acting for them. Now the payments API can ask the question that matters: does this customer own order 4471? MCP's authorisation spec goes the same way: a server only accepts tokens issued for it, and never passes the user's token on.
-->

<svg class="dg" viewBox="0 0 860 200" style="margin-top: 2rem">
  <defs>
    <marker id="arr-20" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <g class="dg-node"><rect x="10" y="30" width="230" height="140" rx="10"/></g>
    <text x="26" y="94" class="dg-cap">CUSTOMER'S LOGIN</text>
    <g class="dg-key" transform="translate(40 125)"><circle r="12"/><path d="M-7 0 a3 3 0 1 0 6 0 a3 3 0 1 0 -6 0 M-1 0 H7 M5 0 V4"/></g>
  </g>
  <g v-click>
    <path d="M244 100 H292" class="dg-line" marker-end="url(#arr-20)"/>
    <g class="dg-solid">
      <rect x="296" y="60" width="200" height="80" rx="4"/>
      <text x="396" y="106" text-anchor="middle" style="font-size:20px;font-weight:700">Token exchange</text>
    </g>
  </g>
  <g v-click>
    <path d="M500 100 H548" class="dg-line" marker-end="url(#arr-20)"/>
    <g class="dg-node"><rect x="552" y="10" width="298" height="180" rx="10" style="stroke-width:2.4"/></g>
    <text x="568" y="42" class="dg-cap">NEW CARD · PAYMENTS API ONLY</text>
    <text x="568" y="92" class="dg-cap">WHO</text>
    <text x="680" y="92" style="font-size:20px;font-weight:700">customer</text>
    <text x="568" y="142" class="dg-cap">ACTING</text>
    <text x="680" y="142" style="font-size:20px;font-weight:700">refund agent</text>
  </g>
</svg>

<div v-after class="mt-8">
<DmBanner tone="violet">Does this customer own order 4471?</DmBanner>
</div>
