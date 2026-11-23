---
layout: default
outline: 24
whatif: acts
tag: 'Is it safe? · access'
clicks: 4
---

# Token <span class="dm-accent">exchange</span>

<!--
The fix is to carry the employee through the whole chain, as we did for reading. Remember the front desk? The employee signs in, and the agent receives their token. Its `aud` says knowledge agent: it was made for the agent, not for the document system, which only accepts tokens made for it.

[click] The agent goes back to the desk, the identity provider, and swaps it for a new one. This is OAuth token exchange. In the hotel: the desk swaps your room card for a card to the spa next door.

[click] The new token opens only the document system's door. It still has your name on it, that's `sub`, plus "brought by the knowledge agent", that's `act`.

[click] Now the document system can ask the question that matters: may this employee share the salary report?

[click] So the rule: give each tool its own token, with the user's name on it.
-->

<svg class="dg" viewBox="0 0 860 184" style="margin-top: 1rem">
  <defs>
    <marker id="arr-28" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g>
    <g transform="translate(26 100)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="26" y="132" text-anchor="middle" class="dg-note" style="font-size:13px">Employee</text>
    <g class="dg-node"><rect x="60" y="50" width="240" height="100" rx="10"/></g>
    <text x="78" y="76" class="dg-cap" style="font-size:12px">EMPLOYEE'S TOKEN</text>
    <text x="78" y="108" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">sub: employee</text>
    <text x="78" y="134" style="font-family:ui-monospace,Menlo,monospace;font-size:16px">aud: knowledge-agent</text>
  </g>
  <g v-click="1">
    <path d="M300 100 H336" class="dg-line" marker-end="url(#arr-28)"/>
    <g class="dg-solid">
      <rect x="338" y="40" width="170" height="120" rx="4"/>
      <text x="423" y="72" text-anchor="middle" style="font-size:19px;font-weight:700">Token exchange</text>
      <text x="423" y="92" text-anchor="middle" class="dg-cap" style="font-size:11px">IDENTITY PROVIDER</text>
    </g>
    <g transform="translate(423 142)" fill="#fff"><rect x="-26" y="0" width="52" height="6" rx="2"/><path d="M-20 0 a20 20 0 0 1 40 0 z"/><circle cx="0" cy="-23" r="3.5"/></g>
  </g>
  <g v-click="2">
    <path d="M508 100 H544" class="dg-line" marker-end="url(#arr-28)"/>
    <g class="dg-node"><rect x="546" y="30" width="310" height="140" rx="10" style="stroke-width:2.4"/></g>
    <text x="564" y="56" class="dg-cap" style="font-size:12px">NEW TOKEN</text>
    <text x="564" y="90" style="font-family:ui-monospace,Menlo,monospace;font-size:15px">sub: employee</text>
    <text x="564" y="120" style="font-family:ui-monospace,Menlo,monospace;font-size:15px">act: { sub: knowledge-agent }</text>
    <text x="564" y="150" style="font-family:ui-monospace,Menlo,monospace;font-size:15px">aud: document-system</text>
  </g>
</svg>

<div v-click="3" style="margin-top: 1rem">
<DmBanner tone="violet">May this employee share the salary report?</DmBanner>
</div>

<p v-click="4" style="font-size: 1.25rem; font-weight: 700; color: var(--dm-navy); margin-top: 1rem">Give each tool its own token, with the user's name on it</p>
