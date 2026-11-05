---
layout: default
outline: 32
tag: Scale and cost
---

# Requests per second is the <span class="dm-accent">wrong ruler</span> for an agent

<!--
A web page answers in milliseconds; an agent thinks for a minute. So requests per second tells you little. This is what a load test looks like instead. Simulated users on the left, your stack in the middle, the model on the right.

[click] You add users step by step.

[click] And you watch how long the slowest 5% of answers take. The trick: run it first with a fake model. That's a tiny server that stands in for the LLM. It waits about as long as the real one would and always sends back the same answer, for free. Now anything that slows down is yours. Waiting time stays flat, then suddenly jumps. That knee is the limit of your own stack.

[click] Then swap in the real model and run it again. Answers are slower, and at some point the provider starts saying "too many requests", the 429. That's your quota, a different limit from the first one, and you fix it with the provider, not in your code.
-->

<svg class="dg" viewBox="0 0 860 350" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-29" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-node"><rect x="60" y="10" width="150" height="48" rx="3"/></g>
  <text x="135" y="40" text-anchor="middle" style="font-size:16px;font-weight:700">Simulated users</text>
  <path d="M210 34 H236" class="dg-line" marker-end="url(#arr-29)"/>
  <g class="dg-node"><rect x="240" y="10" width="250" height="48" rx="3"/></g>
  <text x="365" y="31" text-anchor="middle" style="font-size:16px;font-weight:700">Your stack</text>
  <text x="365" y="50" text-anchor="middle" class="dg-note" style="font-size:13px">gateway · agent · retrieval · database</text>
  <path d="M490 34 H516" class="dg-line" marker-end="url(#arr-29)"/>
  <g v-if="$clicks < 2">
    <g class="dg-ghost"><rect x="520" y="10" width="150" height="48" rx="3"/></g>
    <text x="595" y="40" text-anchor="middle" style="font-size:16px;font-weight:700;fill:var(--dm-muted)">Model</text>
  </g>
  <g v-if="$clicks === 2">
    <rect x="520" y="10" width="150" height="48" rx="3" style="fill:var(--dm-navy)"/>
    <text x="595" y="31" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">Fake model</text>
    <text x="595" y="50" text-anchor="middle" style="font-size:12px;fill:#b3a7f2">same answer, real delay</text>
    <text x="690" y="28" class="dg-cap">RUN 1 FINDS</text>
    <text x="690" y="50" style="font-size:16px;font-weight:700">your stack's limit</text>
  </g>
  <g v-if="$clicks >= 3">
    <rect x="520" y="10" width="150" height="48" rx="3" style="fill:var(--dm-purple)"/>
    <text x="595" y="31" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">Real model</text>
    <text x="595" y="50" text-anchor="middle" style="font-size:12px;fill:#e4defc">your provider</text>
    <text x="690" y="28" class="dg-cap">RUN 2 FINDS</text>
    <text x="690" y="50" style="font-size:16px;font-weight:700;fill:var(--dm-purple)">your quota</text>
  </g>
  <path d="M60 320 V96 M60 320 H612" class="dg-line" marker-end="url(#arr-29)"/>
  <text x="70" y="106" class="dg-cap">ANSWER TIME</text>
  <text x="612" y="342" text-anchor="end" class="dg-cap">TEST TIME</text>
  <g v-click>
    <rect v-for="i in 8" :key="i" :x="64 + (i - 1) * 66" :y="320 - i * 16.3" width="62" :height="i * 16.3" class="dg-block-soft"/>
    <rect x="640" y="130" width="18" height="18" class="dg-block-soft"/>
    <text x="670" y="145" style="font-size:16px;font-weight:700">Users</text>
    <text x="670" y="167" class="dg-note" style="font-size:14px">added step by step</text>
  </g>
  <g v-click>
    <g :class="$clicks > 2 ? 'dg-dim' : ''">
      <polyline points="95,289 161,289 227,287 293,286 359,283 425,260 491,198 557,149" fill="none" style="stroke:var(--dm-navy);stroke-width:3"/>
      <circle cx="425" cy="260" r="7" fill="none" style="stroke:var(--dm-coral);stroke-width:2"/>
      <text x="410" y="250" text-anchor="end" style="font-size:15px;font-weight:700">knee</text>
      <text x="547" y="141" text-anchor="end" class="dg-cap">FAKE MODEL</text>
    </g>
    <path d="M640 207 H658" style="stroke:var(--dm-navy);stroke-width:3"/>
    <text x="670" y="213" style="font-size:16px;font-weight:700">p95 answer time</text>
    <text x="670" y="235" class="dg-note" style="font-size:14px">slowest 5% of answers</text>
  </g>
  <g v-click>
    <polyline points="95,260 161,256 227,252 293,243 359,232 425,222 491,216 557,211" fill="none" style="stroke:var(--dm-purple);stroke-width:3"/>
    <text x="95" y="248" class="dg-cap" style="fill:var(--dm-purple)">REAL MODEL</text>
    <g style="fill:var(--dm-coral)">
      <template v-for="(n, i) in [1, 2, 3, 5, 7]" :key="i">
        <circle v-for="d in n" :key="d" :cx="276 + i * 66 + ((d - 1) % 4) * 11" :cy="[235, 226, 214, 207, 202][i] - Math.floor((d - 1) / 4) * 10" r="4"/>
      </template>
    </g>
    <circle cx="645" cy="275" r="5" style="fill:var(--dm-coral)"/>
    <text x="670" y="281" style="font-size:16px;font-weight:700">429 errors</text>
    <text x="670" y="303" class="dg-note" style="font-size:14px">provider: too many requests</text>
  </g>
</svg>
