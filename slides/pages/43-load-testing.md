---
layout: default
outline: 43
tag: 'Will it scale?'
practice: true
clicks: 4
---

# Load testing: <span class="dm-accent">open the tap</span>

<!--
A load test is how you try it: simulated users that follow a realistic pattern, and the target is the pass mark.

[click] Here is the pattern we used: 100 simulated users, ramping up in 10 seconds, holding for 60, ramping down in 30. Any load test tool does this. We used Locust.

[click] They go in at the front door, through the same path as a real user. Each simulated user gets its own access token, so every one of them is a real identity, like in the access section. Otherwise a hundred users look like one person to every permission check, and that is not what Monday looks like.

[click] There are two ways to run it. You can test each part alone. That is fine for a chain, where each part only talks to the next one.

[click] Or you open the tap: you push the load through the whole path and you fix the first thing that breaks. Think of the plumbing in a house. Every pipe passes on the bench; the leak shows when you open the tap and water runs through all of them at once. For agents the second way is better, because, as you just saw, the parts call each other in loops and fail together, not alone. Testing the agent container on its own would have missed half the bottlenecks. So what do you watch while the tap is open? That's next.
-->

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-42" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click="4"><g style="opacity:.25">
    <path d="M204 130 H832" style="stroke:#543edc;stroke-width:80;fill:none"/>
    <polygon points="832,82 872,130 832,178" fill="#543edc"/>
  </g></g>
  <g class="dg-solid">
    <rect x="0" y="70" width="200" height="190" rx="3"/>
    <text x="14" y="98" class="dg-cap" style="font-size:15px">LOAD TEST TOOL</text>
  </g>
  <g v-click="1">
    <text x="14" y="136" style="font-size:24px;font-weight:700;fill:#fff">100 users</text>
    <polygon points="14,215 42,160 130,160 186,215" style="fill:#2f2a7a;stroke:#b3a7f2;stroke-width:1.2"/>
    <text x="28" y="238" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">10s</text>
    <text x="86" y="238" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">60s</text>
    <text x="158" y="238" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">30s</text>
    <text x="28" y="254" text-anchor="middle" style="font-size:12px;fill:#b3a7f2">up</text>
    <text x="86" y="254" text-anchor="middle" style="font-size:12px;fill:#b3a7f2">hold</text>
    <text x="158" y="254" text-anchor="middle" style="font-size:12px;fill:#b3a7f2">down</text>
  </g>
  <g v-click="2">
    <text x="250" y="18" class="dg-cap" style="font-size:15px">ONE ACCESS TOKEN PER SIMULATED USER</text>
    <g v-for="i in 6" :key="i">
      <g :transform="`translate(${264 + (i - 1) * 56} 52)`" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
      <g class="dg-key" :transform="`translate(${280 + (i - 1) * 56} 60) scale(0.8)`"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
    </g>
    <text x="604" y="62" style="font-size:18px;font-weight:700;fill:#543edc">… × 100</text>
    <path d="M300 74 V98" class="dg-line-soft"/>
    <path d="M200 130 H246" class="dg-line" marker-end="url(#arr-42)"/>
    <g v-for="(n, i) in ['Entrypoint', 'Orchestration', 'Internal knowledge', 'LLM']" :key="n">
      <g :class="i === 1 ? 'dg-solid' : 'dg-node'"><rect :x="250 + i * 150" y="100" width="124" height="60" rx="3"/></g>
      <text v-if="i !== 2" :x="312 + i * 150" y="136" text-anchor="middle" :style="{ fontSize: '16px', fontWeight: 700, fill: i === 1 ? '#fff' : undefined }">{{ n }}</text>
      <template v-else>
        <text :x="312 + i * 150" y="127" text-anchor="middle" style="font-size:16px;font-weight:700">Internal</text>
        <text :x="312 + i * 150" y="147" text-anchor="middle" style="font-size:16px;font-weight:700">knowledge</text>
      </template>
      <path v-if="i < 3" :d="`M${374 + i * 150} 130 H${398 + i * 150}`" class="dg-line" marker-end="url(#arr-42)"/>
    </g>
  </g>
  <g v-click="3">
    <g :class="$clicks >= 4 ? 'dg-dim' : ''">
      <g v-for="i in 4" :key="i">
        <path :d="`M${250 + (i - 1) * 150} 176 V186 H${374 + (i - 1) * 150} V176`" class="dg-line" style="stroke-width:2;stroke:var(--dm-muted)"/>
      </g>
      <text x="250" y="212" class="dg-cap" style="font-size:15px;fill:var(--dm-muted)">EACH PART ALONE</text>
    </g>
  </g>
  <text v-click="4" x="250" y="262" class="dg-cap" style="font-size:17px;font-weight:700">OPEN THE TAP: THE WHOLE PATH AT ONCE</text>
</svg>
