---
layout: default
outline: 54
tag: 'What does it cost?'
practice: true
clicks: 5
---

# From skill chain to one tool

<!--
So far we lowered the price. The bigger lever is fewer turns. Skills are flexible, and flexibility costs turns. When we read the traces for one kind of question, we saw the agent doing the same steps again and again:

[click] load a skill, read its notes, search metadata, search slides, look up people, load the next skill. Look at the right column: tokens climb from about 2 thousand to 38 thousand. That's the growing bar chart from earlier, now from a real trace.

[click] Same steps, same order, for every question of this kind. About 9 cents and over a minute, for one question. Nine cents sounds like nothing. Multiply it by every question like it, from about 6,000 users, every day.

[click] So we wrote one tool that walks that whole path itself. A skill is instructions: the model reads them and decides every step, one turn per step. A tool is code: it runs the whole path in one call.

[click] From about 38,000 tokens per question to about 1,000.

[click] From over a minute to about 20 seconds. Same answers, a fraction of the cost and the wait, and it behaves the same way every time. Skills to discover the path, tools once it is stable.
-->

<DmBill :lit="$clicks ? ['turns', 'tokens'] : ['turns']" />

<div class="flex gap-4 mt-3 items-start">
  <svg class="dg" viewBox="0 0 500 296" style="width: 55%; flex: none">
    <g :class="$clicks >= 3 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
      <g v-click="2" class="dg-ghost">
        <rect x="18" y="30" width="300" height="262" rx="4" style="stroke:#543edc"/>
        <rect x="12" y="24" width="300" height="262" rx="4" style="stroke:#543edc"/>
      </g>
      <rect x="6" y="18" width="300" height="262" rx="4" fill="#fff" stroke="#cdd0d8"/>
      <text x="12" y="11" class="dg-cap" style="fill:#4a4a6a">ONE TRACE</text>
      <g v-click="1">
        <text x="296" y="11" text-anchor="end" class="dg-cap" style="fill:#4a4a6a">TOKENS</text>
        <g v-for="(r, i) in [['m','Model call','~2k'],['t','Load a skill ×4',''],['m','Model call','~8k'],['t','Read skill notes ×2',''],['m','Model call','~13k'],['t','Search metadata',''],['t','Search slides ×2',''],['m','Model call','~26k'],['t','Look up people',''],['m','Model call','~30k'],['t','Search metadata',''],['t','Look up people',''],['m','Model call','~37k'],['t','Render a diagram',''],['m','Model call','~38k']]" :key="i" :class="$clicks >= 2 && (i === 0 || i === 14) ? 'dg-dim' : ''">
          <rect x="12" :y="24 + i * 17" width="228" height="14" :fill="r[0] === 'm' ? '#f2f2f4' : '#fff'" :stroke="r[0] === 'm' ? 'none' : ($clicks >= 2 ? '#543edc' : '#cdd0d8')" stroke-width="1.2"/>
          <text x="20" :y="35 + i * 17" style="font-size:11.5px">{{ r[1] }}</text>
          <text x="296" :y="35 + i * 17" text-anchor="end" style="font-size:11.5px;font-weight:700">{{ r[2] }}</text>
        </g>
      </g>
      <g v-click="2">
        <path d="M326 41 H334 V 262 H326" class="dg-line" style="stroke:#543edc;stroke-width:3" fill="none"/>
        <text x="346" y="124" class="dg-cap" style="font-size:14px">SAME STEPS,</text>
        <text x="346" y="144" class="dg-cap" style="font-size:14px">SAME ORDER</text>
        <text x="346" y="172" class="dg-note">every question</text>
        <text x="346" y="186" class="dg-note">of this kind</text>
        <text x="346" y="212" style="font-size:12px;font-weight:700">≈$0.09 · over a minute</text>
      </g>
    </g>
  </svg>
  <div class="flex-1">
    <svg v-click="3" class="dg" viewBox="0 0 380 108">
      <defs><marker id="arr-56" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
      <path d="M0 54 H38" class="dg-line" marker-end="url(#arr-56)"/>
      <rect x="48" y="6" width="330" height="22" fill="#f2f2f4"/><text x="56" y="21" style="font-size:12px">Model call</text>
      <g class="dg-solid"><rect x="48" y="34" width="330" height="40" rx="3"/><text x="62" y="59" style="font-size:14px;font-weight:700">One tool: walks the whole path</text></g>
      <rect x="48" y="80" width="330" height="22" fill="#f2f2f4"/><text x="56" y="95" style="font-size:12px">Model call</text>
    </svg>
    <div class="small flex flex-col gap-4 mt-5" style="padding-left: 3.2rem">
      <div v-click="4"><Stat value="≈38k → ≈1k" label="tokens per question" /></div>
      <div v-click="5"><Stat value="≈1m10s → ≈20s" label="time to answer" /></div>
    </div>
  </div>
</div>

<style>
.small :deep(.dm-stat-value) { font-size: 2.1rem; margin-bottom: 0.3rem; }
.small :deep(.dm-stat-label) { margin-top: 0.3rem; }
</style>
