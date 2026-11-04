---
layout: default
outline: 4
tag: Intro
---

# What enterprise <span class="dm-accent">agentic AI</span> actually looks like

<!--
Strip away the hype and this is what's left, for any agent.

[click] An entrypoint, where users talk to it.

[click] Orchestration, which runs the loop you already know.

[click] The LLM, which it calls.

[click] Then the things it reads and writes: internal knowledge, memory, and monitoring.

[click] The padlocks matter: these hold data that not everyone may see. Keep this picture in your head; it's the map for the rest of the session.
-->

<svg class="dg" viewBox="0 -12 860 368">
  <defs>
    <marker id="arr-04" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <g class="dg-node"><rect x="40" y="143" width="150" height="54" rx="3"/></g>
    <text x="115" y="176" text-anchor="middle" style="font-size:16px;font-weight:700">Entrypoint</text>
  </g>
  <g v-click>
    <g class="dg-group"><rect x="250" y="64" width="360" height="214" rx="70"/></g>
    <g class="dg-solid">
      <rect x="345" y="143" width="170" height="54" rx="3"/>
      <text x="430" y="176" text-anchor="middle" style="font-size:16px;font-weight:700">Orchestration</text>
    </g>
    <path d="M190 160 H343" class="dg-line" marker-end="url(#arr-04)"/>
    <path d="M343 182 H192" class="dg-line" marker-end="url(#arr-04)"/>
  </g>
  <g v-click>
    <g class="dg-node"><rect x="670" y="143" width="150" height="54" rx="3"/></g>
    <text x="745" y="176" text-anchor="middle" style="font-size:16px;font-weight:700">LLM</text>
    <path d="M515 160 H668" class="dg-line" marker-end="url(#arr-04)"/>
    <path d="M668 182 H517" class="dg-line" marker-end="url(#arr-04)"/>
  </g>
  <g v-click>
    <g class="dg-node">
      <rect x="345" y="8" width="170" height="54" rx="3"/>
      <rect x="245" y="276" width="150" height="54" rx="3"/>
      <rect x="465" y="276" width="150" height="54" rx="3"/>
    </g>
    <text x="430" y="41" text-anchor="middle" style="font-size:16px;font-weight:700">Internal Knowledge</text>
    <text x="320" y="309" text-anchor="middle" style="font-size:16px;font-weight:700">Memory</text>
    <text x="540" y="309" text-anchor="middle" style="font-size:16px;font-weight:700">Monitoring</text>
    <path d="M395 143 V64" class="dg-line" marker-end="url(#arr-04)"/>
    <path d="M465 64 V141" class="dg-line" marker-end="url(#arr-04)"/>
    <path d="M370 274 V199" class="dg-line" marker-end="url(#arr-04)"/>
    <path d="M490 199 V274" class="dg-line" marker-end="url(#arr-04)"/>
  </g>
  <g v-click>
    <g v-for="p in [[515, 62], [395, 330], [615, 330]]" :key="p[0]" :transform="`translate(${p[0]} ${p[1]})`">
      <circle r="14" fill="#fff" stroke="#543edc" stroke-width="1.2"/>
      <rect x="-6.5" y="-2" width="13" height="9.5" rx="2" fill="#543edc"/>
      <path d="M-3.8 -2 V-4.8 a3.8 3.8 0 0 1 7.6 0 V-2" fill="none" stroke="#543edc" stroke-width="1.9"/>
    </g>
    <g transform="translate(20 20)">
      <circle r="14" fill="#fff" stroke="#543edc" stroke-width="1.2"/>
      <rect x="-6.5" y="-2" width="13" height="9.5" rx="2" fill="#543edc"/>
      <path d="M-3.8 -2 V-4.8 a3.8 3.8 0 0 1 7.6 0 V-2" fill="none" stroke="#543edc" stroke-width="1.9"/>
    </g>
    <text x="42" y="25" style="font-size:14px">holds data not everyone may see</text>
  </g>
</svg>
