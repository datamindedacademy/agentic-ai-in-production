---
layout: default
outline: 28
tag: Scale and cost
atlas: true
---

# The first thing you need is to be able to <span class="dm-accent">load test it</span>

<!--
So before launch you want to know where it breaks. We used Locust:

[click] 100 simulated users, ramping up in 10 seconds, holding for 60, ramping down in 30.

[click] Each simulated user gets its own token, so the test goes through the full path: bot channel, gateway, firewall, agent, retrieval. Testing the agent container on its own would have missed half the bottlenecks. This is what you'll do in the lab.
-->

<svg class="dg" viewBox="0 0 860 320" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-31" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-solid">
    <rect x="10" y="60" width="200" height="220" rx="3"/>
    <text x="24" y="88" class="dg-cap" style="font-size:15px">LOCUST</text>
  </g>
  <g v-click>
    <text x="24" y="130" style="font-size:24px;font-weight:700;fill:#fff">100 users</text>
    <polygon points="24,210 54,150 138,150 192,210" style="fill:#2f2a7a;stroke:#b3a7f2;stroke-width:1.2"/>
    <text x="39" y="236" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">10s</text>
    <text x="96" y="236" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">60s</text>
    <text x="165" y="236" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">30s</text>
    <text x="39" y="260" text-anchor="middle" style="font-size:14px;fill:#b3a7f2">up</text>
    <text x="96" y="260" text-anchor="middle" style="font-size:14px;fill:#b3a7f2">hold</text>
    <text x="165" y="260" text-anchor="middle" style="font-size:14px;fill:#b3a7f2">down</text>
  </g>
  <g v-click>
    <text x="230" y="22" class="dg-cap" style="font-size:15px">ONE ACCESS TOKEN PER SIMULATED USER</text>
    <rect x="230" y="32" width="70" height="26" class="dg-block"/>
    <rect x="300" y="32" width="90" height="26" style="fill:#7a68e6"/>
    <rect x="390" y="32" width="60" height="26" class="dg-block-soft"/>
    <path d="M284 58 V138" class="dg-line-soft"/>
    <path d="M210 170 H230" class="dg-line"/>
    <g v-for="(n, i) in ['Bot channel', 'Gateway', 'Firewall', 'Agent', 'Retrieval']" :key="n">
      <g :class="i === 3 ? 'dg-solid' : 'dg-node'"><rect :x="230 + i * 128" y="140" width="108" height="60" rx="3"/></g>
      <text :x="284 + i * 128" y="176" text-anchor="middle" :style="{ fontSize: '16px', fontWeight: 700, fill: i === 3 ? '#fff' : undefined }">{{ n }}</text>
      <path v-if="i < 4" :d="`M${338 + i * 128} 170 H${358 + i * 128}`" class="dg-line" marker-end="url(#arr-31)"/>
    </g>
  </g>
</svg>
