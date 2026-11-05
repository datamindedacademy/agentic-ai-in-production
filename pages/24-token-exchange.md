---
layout: default
outline: 24
tag: Access and identity
agent: refund
clicks: 3
---

# Give each tool its own token, with <span class="dm-accent">the user's name</span> on it

<!--
The fix is to carry the customer through the whole chain.

[click] The customer signs in, and the agent receives their token. Its `aud` says refund agent: it was made for the agent, not for the payments API, which belongs to another team and only accepts tokens made for it.

[click] The agent swaps it at the identity provider for a new one. This is OAuth token exchange.

[click] The new token opens only the payments API, and it says two things: `sub`, this is the customer, and `act`, the refund agent is acting for them. Now the payments API can ask the question that matters: does this customer own order 4471? MCP's authorisation spec goes the same way: a server only accepts tokens issued for it, and never passes the user's token on.
-->

<svg class="dg" viewBox="0 0 860 230" style="margin-top: 1rem">
  <defs>
    <marker id="arr-22" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <g class="dg-node"><rect x="10" y="20" width="270" height="170" rx="10"/></g>
    <text x="26" y="50" class="dg-cap">CUSTOMER'S TOKEN</text>
    <text x="26" y="104" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">sub: customer</text>
    <text x="26" y="136" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">aud: refund-agent</text>
  </g>
  <g v-click>
    <path d="M284 105 H320" class="dg-line" marker-end="url(#arr-22)"/>
    <g class="dg-solid">
      <rect x="324" y="65" width="170" height="80" rx="4"/>
      <text x="409" y="100" text-anchor="middle" style="font-size:18px;font-weight:700">Token exchange</text>
      <text x="409" y="124" text-anchor="middle" class="dg-cap">IDENTITY PROVIDER</text>
    </g>
  </g>
  <g v-click>
    <path d="M498 105 H534" class="dg-line" marker-end="url(#arr-22)"/>
    <g class="dg-node"><rect x="538" y="10" width="312" height="190" rx="10" style="stroke-width:2.4"/></g>
    <text x="554" y="40" class="dg-cap">NEW TOKEN</text>
    <text x="554" y="92" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">sub: customer</text>
    <text x="554" y="124" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">act: { sub: refund-agent }</text>
    <text x="554" y="156" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">aud: payments-api</text>
  </g>
</svg>

<div v-after class="mt-6">
<DmBanner tone="violet">Does this customer own order 4471?</DmBanner>
</div>
