---
layout: default
outline: 65
tag: 'Lab'
clicks: 4
---

# Exercise 1: Your turn

<!--
Don't guess, measure. You change no code in this exercise.

[click] Ask one question through each door and read what it did and what it cost.

[click] Run the baseline: 135 answers, two to three minutes, about ten cents.

[click] Fill in the bill and read it: which line is the biggest, how many model calls a price lookup takes, which kinds think the most.

[click] And the important one: write down every way you can think of to make this bill smaller. Theory is fine. For each idea, which line it hits and what it could break. Aim for five, and keep the list: exercise 3 starts from it. Twenty minutes.
-->

<!-- an open track; a step lands on it per click, the newest violet, the earlier ones navy -->
<svg class="dg" viewBox="0 0 860 170" style="margin-top: 0.6rem">
  <defs>
    <marker id="arr-65" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#cacdf9"/></marker>
  </defs>
  <path d="M40 120 H830" style="fill:none;stroke:var(--dm-lilac);stroke-width:6;stroke-linecap:round" marker-end="url(#arr-65)"/>
  <g v-for="(s, i) in [
      { icon: 'i-ph-door-open-bold', l: ['Ask through', 'each door'] },
      { icon: 'i-ph-play-bold', l: ['Run the', 'baseline'] },
      { icon: 'i-ph-receipt-bold', l: ['Read', 'the bill'] },
      { icon: 'i-ph-lightbulb-bold', l: ['List five', 'ideas'] },
    ]" :key="i" :transform="`translate(${125 + i * 200} 120)`" :style="{ opacity: $clicks > i ? 1 : 0, transition: 'opacity 0.3s' }">
    <circle r="34" :style="{ fill: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-navy)', transition: 'fill 0.3s' }"/>
    <foreignObject x="-17" y="-17" width="34" height="34"><div :class="s.icon" style="font-size:34px;color:#fff" /></foreignObject>
    <text v-for="(t, j) in s.l" :key="j" :y="-74 + j * 24" text-anchor="middle" :style="{ fontSize: '19px', fontWeight: 700, fill: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">{{ t }}</text>
  </g>
</svg>

<div class="lab-task" style="margin-top: 1.4rem">Measure the bill, read it line by line, and list five ideas to cut it. Change no code.</div>

<div class="lab-meta" style="margin-top: 1.2rem"><code>exercises/exercise1</code> · 20 minutes</div>
