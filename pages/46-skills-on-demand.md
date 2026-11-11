---
layout: default
outline: 46
tag: 'Will it scale?'
practice: true
clicks: 3
---

# The fix: shared connections, <span class="dm-accent">skills on demand</span>

<!--
Two causes, two fixes, in the same order.

[click] A session per agent, kept open: we use plain calls over a shared connection pool. Nothing is held open while the agent thinks. Back to the call centre: you hang up while you think, and you dial again when you have the next question. Take a line, make the call, give it back.

[click] Every tool description in every context: we use skills. A skill is a small folder of instructions the agent opens only when it needs it, like a recipe book you take off the shelf for one dish. Before, most of the context was tool descriptions. Now the agent sees a one-line index of skills, nothing more.

[click] The agent gets a question, it decides it needs, say, people search, and it loads that skill. Then it searches, following the recipe. The tool list no longer sits in every context, and it made the agent better: before it searches, it reads how to search. After: [speaker: the result in words, from the same load test run again]. One honest thing to remember for the cost section: loading a skill costs a turn.
-->

<div class="grid gap-8 mt-2" style="grid-template-columns: 1fr 1fr">
<div>
  <div class="dm-eyebrow">1 · SESSIONS</div>
  <svg v-click="1" class="dg" viewBox="0 0 420 300" style="margin-top: 0.5rem">
    <defs><marker id="arr-46" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
    <text x="0" y="14" class="dg-cap" style="font-size:14px;fill:var(--dm-muted)">BEFORE</text>
    <g v-for="y in [26, 54, 82, 110]" :key="y">
      <g class="dg-solid"><rect x="0" :y="y" width="84" height="22" rx="3"/></g>
      <text x="42" :y="y + 16" text-anchor="middle" style="font-size:14px;fill:#fff">agent</text>
      <path :d="`M84 ${y + 11} L286 80`" class="dg-line" marker-end="url(#arr-46)"/>
    </g>
    <g class="dg-node"><rect x="290" y="50" width="130" height="60" rx="3"/></g>
    <text x="355" y="86" text-anchor="middle" style="font-size:16px;font-weight:700">Tool server</text>
    <text x="290" y="132" class="dg-note" style="font-size:14px">a session each, held open</text>
    <text x="0" y="178" class="dg-cap" style="font-size:14px">AFTER</text>
    <g v-for="y in [190, 218, 246, 274]" :key="y">
      <g class="dg-solid"><rect x="0" :y="y" width="84" height="22" rx="3"/></g>
      <text x="42" :y="y + 16" text-anchor="middle" style="font-size:14px;fill:#fff">agent</text>
      <path :d="`M84 ${y + 11} L146 242`" class="dg-line" marker-end="url(#arr-46)"/>
    </g>
    <g class="dg-node"><rect x="150" y="219" width="112" height="46" rx="23"/></g>
    <text x="206" y="248" text-anchor="middle" style="font-size:16px;font-weight:700">Shared pool</text>
    <path d="M262 242 H286" class="dg-line" marker-end="url(#arr-46)"/>
    <g class="dg-node"><rect x="290" y="212" width="130" height="60" rx="3"/></g>
    <text x="355" y="248" text-anchor="middle" style="font-size:16px;font-weight:700">Tool server</text>
  </svg>
</div>
<div>
  <div class="dm-eyebrow">2 · TOOL DESCRIPTIONS</div>
  <svg class="dg" viewBox="0 0 420 300" style="margin-top: 0.5rem">
    <defs><marker id="arr-46b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
    <g v-click="2">
      <text x="20" y="14" class="dg-cap" style="font-size:14px;fill:var(--dm-muted)">CONTEXT BEFORE</text>
      <rect x="20" y="24" width="170" height="226" rx="3" style="fill:none;stroke:var(--dm-navy);stroke-width:1.2"/>
      <rect x="26" y="30" width="158" height="28" rx="2" style="fill:var(--dm-navy)"/>
      <text x="105" y="49" text-anchor="middle" style="font-size:14px;fill:#fff">question</text>
      <rect x="26" y="64" width="158" height="180" rx="2" class="dg-block-soft"/>
      <text x="105" y="146" text-anchor="middle" style="font-size:15px;font-weight:700">all tool</text>
      <text x="105" y="166" text-anchor="middle" style="font-size:15px;font-weight:700">descriptions</text>
      <text x="105" y="190" text-anchor="middle" style="font-size:14px">2–10k tokens</text>
      <text x="230" y="14" class="dg-cap" style="font-size:14px">CONTEXT AFTER</text>
      <rect x="230" y="24" width="170" height="226" rx="3" style="fill:none;stroke:var(--dm-navy);stroke-width:1.2"/>
      <rect x="236" y="30" width="158" height="28" rx="2" style="fill:var(--dm-navy)"/>
      <text x="315" y="49" text-anchor="middle" style="font-size:14px;fill:#fff">question</text>
      <rect x="236" y="64" width="158" height="22" rx="2" class="dg-block-soft"/>
      <text x="315" y="80" text-anchor="middle" style="font-size:14px">skill index</text>
    </g>
    <g v-click="3">
      <rect x="236" y="92" width="158" height="56" rx="2" class="dg-block"/>
      <text x="315" y="116" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">people search</text>
      <text x="315" y="136" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">skill</text>
      <path d="M315 250 V262" class="dg-line" marker-end="url(#arr-46b)"/>
      <g class="dg-solid"><rect x="230" y="266" width="170" height="34" rx="3"/></g>
      <text x="315" y="289" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#fff">Search</text>
    </g>
  </svg>
</div>
</div>
