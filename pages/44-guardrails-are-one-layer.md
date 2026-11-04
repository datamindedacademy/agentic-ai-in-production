---
layout: default
outline: 44
tag: Security
atlas: true
---

# You can't be perfect, but you can get <span class="dm-accent">Swiss cheese</span>

<!--
No single defence catches everything. Think of slices of Swiss cheese: each slice has holes, but stack enough of them and the holes rarely line up.

[click] In Atlas the slices are guardrails, the firewall, SQL validation and penetration testing. Guardrails help, and you should have them. But researchers have shown adaptive attacks getting through every published defence they tested.

[click] As Simon Willison puts it: 95% detection is a failing grade in security. A lock that works 95% of the time isn't a lock. So guardrails are one slice, never the wall. The wall is what the agent can reach at all, and that's the next slide.
-->

<div class="grid gap-8 mt-4 items-center" style="grid-template-columns: 7fr 5fr">
<div>
<svg class="dg" viewBox="0 0 600 300">
  <defs>
    <marker id="arr-44" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>
  <circle cx="22" cy="150" r="7" fill="#fc6b51"/>
  <text x="22" y="176" text-anchor="middle" class="dg-cap">BAD ACTORS</text>
  <g class="dg-solid"><rect x="500" y="100" width="90" height="100" rx="8"/><text x="545" y="156" text-anchor="middle" style="font-size:20px;font-weight:700">LLM</text></g>
  <g>
    <rect x="106" y="56" width="28" height="200" rx="3" fill="#080635"/>
    <circle cx="120" cy="90" r="11" fill="#fff"/><circle cx="120" cy="150" r="11" fill="#fff"/><circle cx="120" cy="210" r="11" fill="#fff"/>
    <g v-click="1">
    <text x="120" y="28" text-anchor="middle" style="font-size:14px;font-weight:700">Azure</text>
    <text x="120" y="44" text-anchor="middle" style="font-size:14px;font-weight:700">guardrails</text>
    </g>
  </g>
  <g>
    <rect x="216" y="56" width="28" height="200" rx="3" fill="#080635"/>
    <circle cx="230" cy="80" r="11" fill="#fff"/><circle cx="230" cy="150" r="11" fill="#fff"/><circle cx="230" cy="225" r="11" fill="#fff"/>
    <g v-click="1">
    <text x="230" y="28" text-anchor="middle" style="font-size:14px;font-weight:700">Firewall</text>
    </g>
  </g>
  <g>
    <rect x="326" y="56" width="28" height="200" rx="3" fill="#080635"/>
    <circle cx="340" cy="110" r="11" fill="#fff"/><circle cx="340" cy="170" r="11" fill="#fff"/><circle cx="340" cy="230" r="11" fill="#fff"/>
    <g v-click="1">
    <text x="340" y="28" text-anchor="middle" style="font-size:14px;font-weight:700">SQL</text>
    <text x="340" y="44" text-anchor="middle" style="font-size:14px;font-weight:700">validation</text>
    </g>
  </g>
  <g>
    <rect x="426" y="56" width="28" height="200" rx="3" fill="#080635"/>
    <circle cx="440" cy="80" r="11" fill="#fff"/><circle cx="440" cy="130" r="11" fill="#fff"/><circle cx="440" cy="200" r="11" fill="#fff"/>
    <g v-click="1">
    <text x="440" y="28" text-anchor="middle" style="font-size:14px;font-weight:700">Penetration</text>
    <text x="440" y="44" text-anchor="middle" style="font-size:14px;font-weight:700">testing</text>
    </g>
  </g>
  <path v-click="1" d="M32 150 H80 L120 150 L170 150 L230 150 L290 160 L340 170 L390 150 L440 130 L494 140" stroke="#fc6b51" stroke-width="2.5" fill="none" marker-end="url(#arr-44)" stroke-linejoin="round"/>
</svg>
</div>
<div v-click="2">
<Stat value="95%" label="A detector that misses 1 in 20 attacks fails (Willison)" />
</div>
</div>
