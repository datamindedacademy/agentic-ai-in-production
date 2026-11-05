---
layout: default
outline: 44
tag: Security
atlas: true
---

# The classic fronts need classic, <span class="dm-accent">boring</span> security

<!--
Quickly, how Atlas covers the first three.

[click] The backend has no public address: users only come in through the bot service and the gateway, operators through a VPN.

[click] The firewall filters bad requests.

[click] And rate limits at the gateway stop one client from flooding everything. Nothing fancy. All of it has to be there.
-->

<div class="mt-2">
<div v-click="1">
<div :class="$clicks > 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
<svg class="dg" viewBox="0 0 900 190">
  <defs>
    <marker id="arr-41" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <circle cx="45" cy="50" r="10" class="dg-line"/>
  <path d="M45 60 V82 M32 70 H58" class="dg-line"/>
  <text x="45" y="108" text-anchor="middle" style="font-size:18px;font-weight:700">User</text>
  <path d="M80 70 H128" class="dg-line" marker-end="url(#arr-41)"/>
  <g class="dg-node"><rect x="130" y="40" width="140" height="60" rx="4"/></g>
  <text x="200" y="76" text-anchor="middle" style="font-size:18px;font-weight:700">Bot Service</text>
  <path d="M270 70 H528" class="dg-line" marker-end="url(#arr-41)"/>
  <g class="dg-node"><rect x="530" y="40" width="140" height="60" rx="4"/></g>
  <text x="600" y="76" text-anchor="middle" style="font-size:18px;font-weight:700">Gateway</text>
  <path d="M670 70 H758" class="dg-line" marker-end="url(#arr-41)"/>
  <g class="dg-node"><rect x="760" y="30" width="130" height="80" rx="4"/></g>
  <text x="825" y="66" text-anchor="middle" style="font-size:18px;font-weight:700">Backend</text>
  <text x="825" y="90" text-anchor="middle" style="font-size:14px">no public address</text>
  <circle cx="45" cy="150" r="10" class="dg-line"/>
  <path d="M45 160 V172 M32 165 H58" class="dg-line"/>
  <text x="70" y="157" style="font-size:18px;font-weight:700">Operator</text>
  <path d="M170 152 H825 V112" class="dg-line" marker-end="url(#arr-41)" fill="none"/>
  <text x="480" y="143" text-anchor="middle" style="font-size:16px">VPN</text>
  <g v-click="2">
    <rect x="350" y="40" width="120" height="60" rx="4" fill="#543edc"/>
    <text x="410" y="76" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">Firewall</text>
  </g>
</svg>
</div>
</div>
<div v-click="3" class="mt-4">
<svg class="dg" viewBox="0 0 900 170">
  <defs>
    <marker id="arr-41b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <text x="170" y="24" text-anchor="middle" style="font-size:18px;font-weight:700">Many requests</text>
  <g class="dg-line-soft" fill="none">
    <path d="M30 50 H250" marker-end="url(#arr-41b)"/><path d="M30 70 H250" marker-end="url(#arr-41b)"/><path d="M30 90 H250" marker-end="url(#arr-41b)"/>
    <path d="M30 110 H250" marker-end="url(#arr-41b)"/><path d="M30 130 H250" marker-end="url(#arr-41b)"/><path d="M30 150 H250" marker-end="url(#arr-41b)"/>
  </g>
  <g class="dg-node"><rect x="270" y="30" width="170" height="130" rx="4"/></g>
  <text x="355" y="90" text-anchor="middle" style="font-size:18px;font-weight:700">Gateway</text>
  <text x="355" y="114" text-anchor="middle" style="font-size:14px">rate limit</text>
  <path d="M440 80 H600" class="dg-line" marker-end="url(#arr-41b)"/><path d="M440 110 H600" class="dg-line" marker-end="url(#arr-41b)"/>
  <text x="650" y="100" style="font-size:18px;font-weight:700">Few get through</text>
</svg>
</div>
</div>
