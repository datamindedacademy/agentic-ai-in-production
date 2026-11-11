---
layout: default
outline: 44
tag: 'Will it scale?'
---

# What to measure in a <span class="dm-accent">load test</span>

<!--
Requests per second is the wrong ruler for an agent. A web page answers in milliseconds, an agent thinks for a minute, so requests per second tells you little. This is what a load test looks like instead. Simulated users on the left, your stack in the middle, the model on the right.

[click] You add users step by step, and you watch how long the slowest 5% of answers take. The dashed line is good enough: the target we set at the start, the same 95%.

[click] The trick: run it first with a fake model. That is a tiny server that stands in for the model: it waits about as long as the real one would and always sends back the same answer, for free. Now anything that slows down is yours. Waiting time stays flat, then suddenly jumps, like a motorway that flows at full speed until a few more cars turn it into a jam. That knee is the limit of your own stack. Where the line crosses good enough, look straight down at the users. That is how many your stack holds. For us that first limit was the database. Backup has the story.

[click] Then swap in the real model and run it again. Answers are slower, and at some point the provider starts saying "too many requests", the 429. That is your quota. It is a different limit from the first one, and you fix it with the provider, not in your code.
-->

<svg class="dg" viewBox="0 0 860 350" style="margin-top: 0.2rem">
  <defs>
    <marker id="arr-44" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-node"><rect x="0" y="10" width="170" height="48" rx="3"/></g>
  <text x="85" y="40" text-anchor="middle" style="font-size:16px;font-weight:700">Simulated users</text>
  <path d="M170 34 H196" class="dg-line" marker-end="url(#arr-44)"/>
  <g class="dg-node"><rect x="200" y="10" width="330" height="48" rx="3"/></g>
  <text x="365" y="31" text-anchor="middle" style="font-size:16px;font-weight:700">Your stack</text>
  <text x="365" y="50" text-anchor="middle" class="dg-note" style="font-size:13px">Entrypoint · Orchestration · Internal knowledge</text>
  <path d="M530 34 H556" class="dg-line" marker-end="url(#arr-44)"/>
  <g v-if="$clicks < 2">
    <g class="dg-ghost"><rect x="560" y="10" width="140" height="48" rx="3"/></g>
    <text x="630" y="40" text-anchor="middle" style="font-size:16px;font-weight:700;fill:var(--dm-muted)">Model</text>
  </g>
  <g v-if="$clicks === 2">
    <rect x="560" y="10" width="140" height="48" rx="3" style="fill:var(--dm-navy)"/>
    <text x="630" y="31" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">Fake model</text>
    <text x="630" y="50" text-anchor="middle" style="font-size:12px;fill:#b3a7f2">same answer, real delay</text>
    <text x="712" y="28" class="dg-cap" style="font-size:12px">RUN 1 FINDS</text>
    <text x="712" y="50" style="font-size:15px;font-weight:700">your stack's limit</text>
  </g>
  <g v-if="$clicks >= 3">
    <rect x="560" y="10" width="140" height="48" rx="3" style="fill:var(--dm-purple)"/>
    <text x="630" y="31" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">Real model</text>
    <text x="630" y="50" text-anchor="middle" style="font-size:12px;fill:#e4defc">your provider</text>
    <text x="712" y="28" class="dg-cap" style="font-size:12px">RUN 2 FINDS</text>
    <text x="712" y="50" style="font-size:15px;font-weight:700;fill:var(--dm-purple)">your quota</text>
  </g>
  <path d="M60 320 V96 M60 320 H840" class="dg-line" marker-end="url(#arr-44)"/>
  <text x="70" y="106" class="dg-cap" style="font-size:12px">SLOWEST 5% OF ANSWERS</text>
  <text x="840" y="342" text-anchor="end" class="dg-cap" style="font-size:12px">TEST TIME</text>
  <g v-click>
    <rect v-for="i in 8" :key="i" :x="64 + (i - 1) * 96" :y="320 - i * 6" width="92" :height="i * 6" class="dg-block-soft"/>
    <text x="70" y="268" class="dg-cap" style="font-size:12px">USERS</text>
    <path d="M60 165 H840" style="stroke:var(--dm-navy);stroke-width:2;stroke-dasharray:7 5;fill:none"/>
    <text x="70" y="156" class="dg-cap" style="font-size:12px;fill:var(--dm-navy)">GOOD ENOUGH</text>
  </g>
  <g v-click>
    <g :class="$clicks > 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
      <polyline points="110,236 206,236 302,235 398,234 494,232 590,226 686,196 782,150" fill="none" style="stroke:var(--dm-navy);stroke-width:3"/>
      <circle cx="590" cy="226" r="7" fill="none" style="stroke:var(--dm-navy);stroke-width:2"/>
      <text x="590" y="254" text-anchor="middle" style="font-size:15px;font-weight:700">knee</text>
      <text x="110" y="226" class="dg-cap" style="font-size:12px">FAKE MODEL</text>
      <circle cx="751" cy="165" r="12" fill="none" style="stroke:var(--dm-coral);stroke-width:3"/>
      <path d="M751 177 V270" class="dg-line-soft" style="stroke-width:2;stroke-dasharray:3 4"/>
      <text x="742" y="262" text-anchor="end" style="font-size:14px;font-weight:700">your max users</text>
    </g>
  </g>
  <g v-click>
    <polyline points="110,214 206,204 302,192 398,178 494,164 590,148 686,134 782,120" fill="none" style="stroke:var(--dm-purple);stroke-width:3"/>
    <text x="110" y="190" class="dg-cap" style="font-size:12px;fill:var(--dm-purple)">REAL MODEL</text>
    <g style="fill:var(--dm-coral)">
      <template v-for="(n, i) in [1, 2, 3, 5, 7]" :key="i">
        <circle v-for="d in n" :key="d" :cx="378 + i * 96 + ((d - 1) % 4) * 11" :cy="[178, 164, 148, 134, 120][i] - 10 - Math.floor((d - 1) / 4) * 10" r="4"/>
      </template>
    </g>
    <text x="664" y="98" text-anchor="end" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">429 · too many requests</text>
  </g>
</svg>
