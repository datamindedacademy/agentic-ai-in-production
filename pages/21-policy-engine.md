---
layout: default
outline: 21
tag: Access and identity
atlas: true
clicks: 4
---

# The agent never decides <span class="dm-accent">who sees what</span>

<!--
So who decides? In Atlas:

[click] a business owner adds rules in an admin portal,

[click] the HR system provides who everyone is,

[click] and a policy engine, built on OPA, answers one question for the retriever: can this researcher see these documents?

[click] Atlas only gets what passes. If writing policies as code isn't your thing, relationship-based systems like OpenFGA do the same job.
-->

<svg class="dg" viewBox="0 0 860 340" style="margin-top: 0.4rem">
  <defs>
    <marker id="arr-19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click="1">
    <circle cx="70" cy="44" r="8" class="dg-line"/>
    <path d="M70 52 V74 M59 61 H81 M70 74 L61 92 M70 74 L79 92" class="dg-line"/>
    <text x="70" y="114" text-anchor="middle" style="font-size:15px" class="dg-note">Business owner</text>
    <path d="M100 70 H198" class="dg-line" marker-end="url(#arr-19)"/>
    <text x="149" y="60" text-anchor="middle" style="font-size:15px" class="dg-note">rules</text>
    <g class="dg-node"><rect x="200" y="40" width="160" height="60" rx="3"/></g>
    <text x="280" y="76" text-anchor="middle" style="font-size:18px">Admin Portal</text>
  </g>
  <g v-click="2">
    <g class="dg-node"><rect x="200" y="130" width="160" height="60" rx="3"/></g>
    <text x="280" y="166" text-anchor="middle" style="font-size:18px">HR system</text>
    <text x="440" y="150" text-anchor="middle" style="font-size:15px" class="dg-note">who everyone is</text>
  </g>
  <g v-click="3">
    <g class="dg-solid">
      <rect x="520" y="40" width="280" height="150" rx="3"/>
      <text x="660" y="116" text-anchor="middle" style="font-size:20px">Policy engine</text>
      <text x="660" y="142" text-anchor="middle" style="font-size:14px;opacity:0.7">built on OPA</text>
    </g>
    <path d="M360 70 H518" class="dg-line" marker-end="url(#arr-19)"/>
    <path d="M360 160 H518" class="dg-line" marker-end="url(#arr-19)"/>
    <circle cx="70" cy="262" r="8" class="dg-line"/>
    <path d="M70 270 V290 M59 278 H81 M70 290 L61 308 M70 290 L79 308" class="dg-line"/>
    <text x="70" y="330" text-anchor="middle" style="font-size:15px" class="dg-note">Researcher</text>
    <g class="dg-node">
      <rect x="170" y="250" width="150" height="60" rx="3"/>
      <rect x="500" y="250" width="280" height="60" rx="3"/>
    </g>
    <text x="245" y="274" text-anchor="middle" style="font-size:15px;font-weight:700">Agent</text>
    <text x="245" y="296" text-anchor="middle" style="font-size:15px;font-weight:700">orchestration</text>
    <text x="640" y="286" text-anchor="middle" style="font-size:18px;font-weight:700">Retrieval API</text>
    <path d="M100 270 H168" class="dg-line" marker-end="url(#arr-19)"/>
    <path d="M168 292 H100" class="dg-line" marker-end="url(#arr-19)"/>
    <path d="M320 270 H498" class="dg-line" marker-end="url(#arr-19)"/>
    <path d="M498 292 H322" class="dg-line" marker-end="url(#arr-19)"/>
    <path d="M540 248 V192" class="dg-line" marker-end="url(#arr-19)"/>
    <text x="530" y="226" text-anchor="end" style="font-size:16px" class="dg-note">Can this researcher see these?</text>
  </g>
  <g v-click="4">
    <path d="M760 192 V248" class="dg-line" marker-end="url(#arr-19)"/>
    <text x="750" y="226" text-anchor="end" style="font-size:16px" class="dg-note">full / metadata / none</text>
  </g>
</svg>
