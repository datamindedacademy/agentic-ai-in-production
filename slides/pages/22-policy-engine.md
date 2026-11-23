---
layout: default
outline: 22
tag: 'Is it safe? · access'
practice: true
clicks: 4
---

# Who decides <span class="dm-accent">access</span>

<!--
Who decides what you may see? Think of a guest list. The host writes it, your passport says who you are, and the bouncer just compares. Here the business owner writes the rules, the HR system says who everyone is, and the policy engine compares.

[click] A business owner adds the rules in an admin screen.

[click] The HR system provides who everyone is.

[click] And the policy engine from the production picture answers one question for the retrieval API: can this user see these documents? Think rules as code; open source examples are OPA and OpenFGA.

[click] The answer comes back as full, metadata or none, the three levels of the last slide, and the agent only gets what passes.
-->

<div class="flex gap-3" style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.12em">
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-surface); color: var(--dm-muted)">✓ WHO IS CALLING</div>
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-navy); color: #fff">WHAT THEY MAY SEE</div>
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-surface); color: var(--dm-muted)">WHAT THE AGENT MAY DO</div>
</div>

<svg class="dg mx-auto" viewBox="0 0 860 270" style="max-height: 16rem; margin-top: 1.2rem">
  <defs>
    <marker id="arr-26" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrp-26" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <g class="dg-solid">
    <rect x="340" y="108" width="180" height="64" rx="3"/>
    <text x="430" y="138" text-anchor="middle" style="font-size:19px">Policy engine</text>
    <text x="430" y="159" text-anchor="middle" class="dg-note" style="font-size:13px">rules as code</text>
  </g>
  <g v-click="1">
    <g transform="translate(30 50)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="30" y="80" text-anchor="middle" class="dg-note" style="font-size:12px">Owner</text>
    <path d="M46 52 H68" class="dg-line" marker-end="url(#arr-26)"/>
    <g class="dg-node"><rect x="70" y="20" width="180" height="64" rx="3"/></g>
    <text x="160" y="58" text-anchor="middle" style="font-size:17px">Admin screen</text>
    <path d="M250 52 H430 V106" class="dg-line" marker-end="url(#arr-26)"/>
    <text x="340" y="44" text-anchor="middle" class="dg-note" style="font-size:13px">rules</text>
  </g>
  <g v-click="2">
    <g class="dg-node"><rect x="70" y="196" width="180" height="64" rx="3"/></g>
    <text x="160" y="234" text-anchor="middle" style="font-size:17px">HR system</text>
    <path d="M250 228 H430 V174" class="dg-line" marker-end="url(#arr-26)"/>
    <text x="340" y="252" text-anchor="middle" class="dg-note" style="font-size:13px">who everyone is</text>
  </g>
  <g v-click="3">
    <g class="dg-node"><rect x="660" y="108" width="180" height="64" rx="3"/></g>
    <text x="750" y="146" text-anchor="middle" style="font-size:17px;font-weight:700">Retrieval API</text>
    <path d="M658 124 H522" class="dg-line" marker-end="url(#arr-26)"/>
    <text x="590" y="84" text-anchor="middle" style="font-size:13px">Can this user see</text>
    <text x="590" y="101" text-anchor="middle" style="font-size:13px">these documents?</text>
  </g>
  <g v-click="4">
    <path d="M522 156 H658" class="dg-line" style="stroke:#543edc;stroke-width:2.4" marker-end="url(#arrp-26)"/>
    <g style="font-family:ui-monospace,Menlo,monospace;font-size:11px;font-weight:700;letter-spacing:0.05em">
      <rect x="494" y="188" width="52" height="22" rx="5" fill="#8fdb3d"/><text x="520" y="203" text-anchor="middle" fill="#080635">FULL</text>
      <rect x="552" y="188" width="78" height="22" rx="5" fill="#ffd55b"/><text x="591" y="203" text-anchor="middle" fill="#080635">METADATA</text>
      <rect x="636" y="188" width="52" height="22" rx="5" fill="#fc6b51"/><text x="662" y="203" text-anchor="middle" fill="#fff">NONE</text>
    </g>
  </g>
</svg>
