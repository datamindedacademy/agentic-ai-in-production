---
layout: default
outline: 60
tag: 'Wrap-up'
clicks: 4
---

# The lab: <span class="dm-accent">break an agent on purpose</span>

<style>
:deep(.dm-step-label) { font-family: inherit; font-size: 20px !important; text-transform: none !important; letter-spacing: 0 !important; color: var(--dm-navy) !important; font-weight: 700; }
:deep(.dm-step-circle) { width: 88px !important; height: 88px !important; font-size: 36px !important; }
:deep(.dm-step) { gap: 12px !important; }
:deep(.dm-step-content) { min-width: 0; }
</style>

<!--
In the lab you take question 2, will it scale, and answer it yourself. You do what we did for the knowledge agent.

[click] Set the target: the traffic you expect,

[click] run the load test,

[click] find the first thing that breaks,

[click] fix it and run again. Is it your stack, your database or your provider's quota? Go and break it.
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 30%"><DmAnchor uid="62" compact current="scale" /></div>

<DmSteps dir="horizontal" class="mt-28 px-4">
<div v-click><DmStep n="1" label="Set the target" /></div>
<div v-click><DmStep n="2" label="Run the load test" /></div>
<div v-click><DmStep n="3" label="Find what breaks first" /></div>
<div v-click><DmStep n="4" label="Fix it, run again" /></div>
</DmSteps>

<svg class="dg mt-4" viewBox="0 0 860 130">
  <defs>
    <marker id="arr-61" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-purple)"/></marker>
  </defs>
  <g v-click="4">
    <path d="M692 10 V70 H265 V14" style="stroke:var(--dm-purple);stroke-width:2.5" class="dg-line" marker-end="url(#arr-61)"/>
    <rect x="430" y="60" width="80" height="20" style="fill:#fff"/>
    <text x="470" y="75" text-anchor="middle" class="dg-cap" style="fill:var(--dm-purple);font-size:12px">REPEAT</text>
    <g v-for="(c, i) in ['your stack', 'your database', 'your provider\'s quota']" :key="i" class="dg-node">
      <rect :x="[225, 395, 565][i]" y="95" :width="[150, 150, 170][i]" height="30" rx="15"/>
      <text :x="[300, 470, 650][i]" y="115" text-anchor="middle" style="font-size:14px">{{ c }}</text>
    </g>
  </g>
</svg>
