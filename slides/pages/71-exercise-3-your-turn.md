---
layout: default
outline: 71
tag: 'Lab'
clicks: 4
---

# Exercise 3: Your turn

<!--
The goal: three changes that bring the bill down and still count, and one change that sounded good and did not pay. That last one is no consolation prize: knowing what does not work, with the numbers, is what you bring back to your own project. Work the same way every time.

[click] Predict: write down what you expect it does to the bill and to the quality.

[click] Change one thing.

[click] Measure: one kind on its own while you build, the whole set for a bill.

[click] Keep it, or put it back. And go round again. Fifty minutes.
-->

<!-- a closed track, one round; a step lands on it per click, the newest violet, the earlier ones navy -->
<svg class="dg" viewBox="0 0 860 240" style="max-height: 15rem; margin: 0.4rem auto 0; display: block">
  <defs>
    <marker id="arr-71" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#cacdf9"/></marker>
  </defs>
  <path d="M110 140 H750 C830 140 830 220 750 220 H110 C30 220 30 140 102 140" style="fill:none;stroke:var(--dm-lilac);stroke-width:6;stroke-linecap:round" marker-end="url(#arr-71)"/>
  <g v-for="(s, i) in [
      { icon: 'i-ph-note-pencil-bold', l: ['Predict'] },
      { icon: 'i-ph-wrench-bold', l: ['Change', 'one thing'] },
      { icon: 'i-ph-scales-bold', l: ['Measure'] },
      { icon: 'i-ph-arrow-u-up-left-bold', l: ['Keep or', 'put back'] },
    ]" :key="i" :transform="`translate(${150 + i * 186} 140)`" :style="{ opacity: $clicks > i ? 1 : 0, transition: 'opacity 0.3s' }">
    <circle r="34" :style="{ fill: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-navy)', transition: 'fill 0.3s' }"/>
    <foreignObject x="-17" y="-17" width="34" height="34"><div :class="s.icon" style="font-size:34px;color:#fff" /></foreignObject>
    <text v-for="(t, j) in s.l" :key="j" :y="-50 - (s.l.length - 1 - j) * 24" text-anchor="middle" :style="{ fontSize: '19px', fontWeight: 700, fill: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">{{ t }}</text>
  </g>
</svg>

<div class="lab-task" style="margin-top: 1rem">Three changes that bring the bill down and still count, and one change that did not pay.</div>

<div class="lab-meta" style="margin-top: 1rem"><code>exercises/exercise3</code> · 50 minutes</div>
