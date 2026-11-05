---
layout: default
outline: 46
tag: Security
atlas: true
---

# You can't be perfect, but you can get <span class="dm-accent">Swiss cheese</span>

<!--
No single defence catches everything. Think of slices of Swiss cheese: each slice has holes, but stack enough of them and the holes rarely line up.

[click] In Atlas the slices are guardrails, the firewall, SQL validation and penetration testing, which finds holes before attackers do.

[click] Each slice stops a different attack: the guardrails catch a jailbreak prompt, the firewall a scanner, SQL validation a query that tries to write.

[click] Guardrails help, and you should have them. But no slice is complete: researchers have shown adaptive attacks getting through every published defence they tested. As Simon Willison puts it: 95% detection is a failing grade in security. A lock that works 95% of the time isn't a lock. So guardrails are one slice, never the wall. The wall is what the agent can reach at all, and that's the next slide.
-->

<div class="grid gap-6 mt-16 items-center" style="grid-template-columns: 9fr 4fr">
<div>
<svg class="dg" viewBox="-130 0 730 300">
  <g class="dg-solid"><rect x="500" y="100" width="90" height="100" rx="8"/><text x="545" y="156" text-anchor="middle" style="font-size:20px;font-weight:700">LLM</text></g>
  <text x="545" y="88" text-anchor="middle" class="dg-cap">WHAT THEY WANT</text>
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
    <text x="230" y="44" text-anchor="middle" style="font-size:14px;font-weight:700">Firewall</text>
    </g>
  </g>
  <g>
    <rect x="326" y="56" width="28" height="200" rx="3" fill="#080635"/>
    <circle cx="340" cy="110" r="11" fill="#fff"/><circle cx="340" cy="150" r="11" fill="#fff"/><circle cx="340" cy="230" r="11" fill="#fff"/>
    <g v-click="1">
    <text x="340" y="28" text-anchor="middle" style="font-size:14px;font-weight:700">SQL</text>
    <text x="340" y="44" text-anchor="middle" style="font-size:14px;font-weight:700">validation</text>
    </g>
  </g>
  <g>
    <rect x="426" y="56" width="28" height="200" rx="3" fill="#080635"/>
    <circle cx="440" cy="80" r="11" fill="#fff"/><circle cx="440" cy="150" r="11" fill="#fff"/><circle cx="440" cy="200" r="11" fill="#fff"/>
    <g v-click="1">
    <text x="440" y="28" text-anchor="middle" style="font-size:14px;font-weight:700">Penetration</text>
    <text x="440" y="44" text-anchor="middle" style="font-size:14px;font-weight:700">testing</text>
    </g>
  </g>
  <g v-click="2">
    <g :class="$clicks > 2 ? 'dg-dim' : ''">
    <circle cx="-60" cy="112" r="6" fill="#fc6b51"/>
    <text x="-60" y="98" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fc6b51">Jailbreak prompt</text>
    <path d="M-52 112 L101 112" stroke="#fc6b51" stroke-width="2.5" fill="none" stroke-linejoin="round"/>
    <path d="M95 106 l12 12 M107 106 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
    <circle cx="-60" cy="62" r="6" fill="#fc6b51"/>
    <text x="-60" y="48" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fc6b51">Scanner</text>
    <path d="M-52 62 L120 90 L211 115" stroke="#fc6b51" stroke-width="2.5" fill="none" stroke-linejoin="round"/>
    <path d="M205 109 l12 12 M217 109 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
    <circle cx="-60" cy="215" r="6" fill="#fc6b51"/>
    <text x="-60" y="201" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fc6b51">Write query</text>
    <path d="M-52 215 L120 210 L230 225 L321 205" stroke="#fc6b51" stroke-width="2.5" fill="none" stroke-linejoin="round"/>
    <path d="M315 199 l12 12 M327 199 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
    </g>
  </g>
</svg>
</div>
<div v-click="3">
<Stat value="95%" label="detection is a failing grade (Willison)" />
</div>
</div>
