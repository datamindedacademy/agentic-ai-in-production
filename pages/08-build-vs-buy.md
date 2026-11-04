---
layout: default
outline: 8
tag: Intro
atlas: true
---

# Build only what your <span class="dm-accent">users need</span>

<!--
So what did we build? Don't build what you can buy, but never outsource what makes you different.

[click] In Atlas we bought the entrypoint, Teams, and the LLM.

[click] We built the orchestration and the knowledge layer, because that's where the value for the researchers is. Today you can also buy the gateway, the identity layer, the sandbox and the tracing. When in doubt, ask three questions:

[click] does it make us different, how sensitive is the data that flows through it, and what does it cost to switch later?
-->

<div class="grid gap-8 items-center" style="grid-template-columns: 1fr 190px; gap: 1rem">
<svg class="dg" viewBox="20 -22 820 372" style="width:100%">
  <defs>
    <marker id="arr-08" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-dim">
  <g>
    <g class="dg-node"><rect x="40" y="143" width="150" height="54" rx="3"/></g>
    <text x="115" y="176" text-anchor="middle" style="font-size:16px;font-weight:700">Entrypoint</text>
  </g>
  <g>
    <g class="dg-group"><rect x="250" y="64" width="360" height="214" rx="70"/></g>
    <g class="dg-solid">
      <rect x="345" y="143" width="170" height="54" rx="3"/>
      <text x="430" y="176" text-anchor="middle" style="font-size:16px;font-weight:700">Orchestration</text>
    </g>
    <path d="M190 160 H343" class="dg-line" marker-end="url(#arr-08)"/>
    <path d="M343 182 H192" class="dg-line" marker-end="url(#arr-08)"/>
  </g>
  <g>
    <g class="dg-node"><rect x="670" y="143" width="150" height="54" rx="3"/></g>
    <text x="745" y="176" text-anchor="middle" style="font-size:16px;font-weight:700">LLM</text>
    <path d="M515 160 H668" class="dg-line" marker-end="url(#arr-08)"/>
    <path d="M668 182 H517" class="dg-line" marker-end="url(#arr-08)"/>
  </g>
  <g>
    <g class="dg-node">
      <rect x="345" y="8" width="170" height="54" rx="3"/>
      <rect x="245" y="276" width="150" height="54" rx="3"/>
      <rect x="465" y="276" width="150" height="54" rx="3"/>
    </g>
    <text x="430" y="41" text-anchor="middle" style="font-size:16px;font-weight:700">Internal Knowledge</text>
    <text x="320" y="309" text-anchor="middle" style="font-size:16px;font-weight:700">Memory</text>
    <text x="540" y="309" text-anchor="middle" style="font-size:16px;font-weight:700">Monitoring</text>
    <path d="M395 143 V64" class="dg-line" marker-end="url(#arr-08)"/>
    <path d="M465 64 V141" class="dg-line" marker-end="url(#arr-08)"/>
    <path d="M370 274 V199" class="dg-line" marker-end="url(#arr-08)"/>
    <path d="M490 199 V274" class="dg-line" marker-end="url(#arr-08)"/>
  </g>
  <g>
    <g v-for="p in [[515, 62], [395, 330], [615, 330]]" :key="p[0]" :transform="`translate(${p[0]} ${p[1]})`">
      <circle r="14" fill="#fff" stroke="#543edc" stroke-width="1.2"/>
      <rect x="-6.5" y="-2" width="13" height="9.5" rx="2" fill="#543edc"/>
      <path d="M-3.8 -2 V-4.8 a3.8 3.8 0 0 1 7.6 0 V-2" fill="none" stroke="#543edc" stroke-width="1.9"/>
    </g>
  </g>
  </g>
  <g v-click>
    <rect x="50" y="132" width="64" height="22" rx="11" style="fill:#fff;stroke:#543edc;stroke-width:1.4"/><text x="82" y="147" text-anchor="middle" style="font-size:12px;font-weight:700;letter-spacing:0.1em;fill:#543edc">BUY</text>
    <rect x="680" y="132" width="64" height="22" rx="11" style="fill:#fff;stroke:#543edc;stroke-width:1.4"/><text x="712" y="147" text-anchor="middle" style="font-size:12px;font-weight:700;letter-spacing:0.1em;fill:#543edc">BUY</text>
  </g>
  <g v-click>
    <rect x="355" y="132" width="64" height="22" rx="11" style="fill:#080635;stroke:none"/><text x="387" y="147" text-anchor="middle" style="font-size:12px;font-weight:700;letter-spacing:0.1em;fill:#fff">BUILD</text>
    <rect x="355" y="-3" width="64" height="22" rx="11" style="fill:#080635;stroke:none"/><text x="387" y="12" text-anchor="middle" style="font-size:12px;font-weight:700;letter-spacing:0.1em;fill:#fff">BUILD</text>
  </g>
</svg>

<div v-click class="grid gap-8">
  <div class="text-lg leading-snug"><div class="i-ph-seal-check-bold text-4xl mb-1" style="color: var(--dm-purple)" />Does it make us different?</div>
  <div class="text-lg leading-snug"><div class="i-ph-lock-key-bold text-4xl mb-1" style="color: var(--dm-purple)" />How sensitive is the data?</div>
  <div class="text-lg leading-snug"><div class="i-ph-arrows-left-right-bold text-4xl mb-1" style="color: var(--dm-purple)" />What does switching cost?</div>
</div>
</div>
