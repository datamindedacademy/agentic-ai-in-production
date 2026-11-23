---
layout: default
outline: 41
tag: 'Will it scale?'
clicks: 4
---

# The load target: how many, how fast

<!--
Before any tool, two questions. First: how many people ask at the same moment? Not how many users you have in total, but how many in the busiest minute.

[click] Is it 10, 800 or 10,000? Picture Monday, nine o'clock, right after the launch email. Everybody opens the agent at once.

[click] And here is what that looks like when nobody planned for it: answers take minutes, and some of them fail. A bridge has a sign with the weight it can carry. What does your agent say?

[click] The second question: what is good enough? How long may an answer take, and how many may fail? And the answer depends on the agent. Ours has hundreds of people at once, at a chat pace. An agent that works through a queue cares about items per hour, not seconds.

[click] Close on one sentence, the target. Why 95% and not the average? The average hides the unlucky ones, and they are the ones who complain. A load test without a target cannot fail, so it tells you nothing. Can't we just work that out on paper?
-->

<svg class="dg" viewBox="0 0 860 250" style="width: 78%; margin-top: 0.2rem">
  <g :class="$clicks >= 3 ? 'dg-dim' : ''">
    <text x="100" y="30" class="dg-cap" style="font-size:15px">PEOPLE ASKING IN THE SAME MINUTE</text>
    <path d="M100 150 H820" class="dg-line" style="stroke-width:2"/>
    <g v-if="$clicks >= 1">
      <g v-for="m in [{x: 220, n: '10', l: 'A TEAM'}, {x: 480, n: '800', l: 'A DEPARTMENT'}, {x: 740, n: '10,000', l: 'THE COMPANY'}]" :key="m.n">
        <circle :cx="m.x" cy="150" r="11" fill="#080635"/>
        <text :x="m.x" y="112" text-anchor="middle" style="font-size:36px;font-weight:700">{{ m.n }}</text>
        <text :x="m.x" y="186" text-anchor="middle" class="dg-cap" style="font-size:15px">{{ m.l }}</text>
      </g>
      <rect x="525" y="12" width="170" height="38" rx="19" fill="#543edc"/>
      <text x="610" y="37" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#fff">MONDAY 9:00</text>
      <path d="M610 50 V134" style="stroke:#543edc;stroke-width:3;stroke-dasharray:6 5;fill:none"/>
      <circle cx="610" cy="150" r="15" fill="#543edc"/>
      <text x="610" y="157" text-anchor="middle" style="font-size:19px;font-weight:700;fill:#fff">?</text>
    </g>
    <g v-if="$clicks >= 2">
      <circle cx="48" cy="150" r="40" fill="#fff" stroke="#fc6b51" stroke-width="8"/>
      <text x="48" y="142" text-anchor="middle" style="font-size:13px;font-weight:700">MAX</text>
      <text x="48" y="170" text-anchor="middle" style="font-size:26px;font-weight:700">?</text>
      <rect x="330" y="206" width="240" height="40" rx="20" fill="#fff" stroke="#fc6b51" stroke-width="2"/>
      <text x="450" y="232" text-anchor="middle" style="font-size:18px;font-weight:700">Answers take minutes</text>
      <rect x="590" y="206" width="150" height="40" rx="20" fill="#fff" stroke="#fc6b51" stroke-width="2"/>
      <text x="665" y="232" text-anchor="middle" style="font-size:18px;font-weight:700">Some fail</text>
    </g>
  </g>
</svg>

<div v-if="$clicks >= 3" class="mt-2" :class="$clicks >= 4 ? 'dg-dim' : ''">
  <div class="dm-eyebrow">GOOD ENOUGH?</div>
  <div class="flex gap-4 mt-2">
    <div class="flex items-center gap-3 px-5 py-2 rounded-full font-bold" style="background: var(--dm-surface); font-size: 1.15rem"><div class="i-ph-timer-bold" style="font-size: 1.5rem; color: var(--dm-purple)" />How long may an answer take?</div>
    <div class="flex items-center gap-3 px-5 py-2 rounded-full font-bold" style="background: var(--dm-surface); font-size: 1.15rem"><div class="i-ph-x-circle-bold" style="font-size: 1.5rem; color: var(--dm-purple)" />How many may fail?</div>
  </div>
</div>

<div v-if="$clicks >= 4" class="mt-4 px-6 py-4 rounded-xl text-center font-bold" style="background: var(--dm-authentic); font-size: 1.15rem">
  <span class="blank" /> users at once · 95% of answers within <span class="blank" /> s · fewer than <span class="blank" />% errors
</div>

<style>
.blank { display: inline-block; width: 3rem; border-bottom: 3px dashed var(--dm-purple); margin: 0 0.2rem; }
</style>
