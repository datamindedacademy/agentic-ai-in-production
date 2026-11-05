---
layout: default
outline: 64
tag: Wrap-up
---

# In the lab you'll break an agent <span class="dm-accent">on purpose</span>

<style>
:deep(.dm-step-label) { font-family: ui-monospace, Menlo, monospace; font-size: 13px !important; text-transform: uppercase !important; letter-spacing: 0.06em !important; color: var(--dm-purple) !important; }
:deep(.dm-step-body) { font-size: 15px !important; color: var(--dm-muted) !important; }
:deep(.dm-step-circle) { width: 64px !important; height: 64px !important; font-size: 26px !important; }
:deep(.dm-step) { gap: 12px !important; }
:deep(.dm-step-content) { min-width: 0; }
</style>

<!--
In the hands-on part you do what we did for Atlas.

[click] Define a traffic spike,

[click] run the load test,

[click] find the first thing that breaks,

[click] fix it and run again.

Is it your stack, your database or your provider's quota? Bring the checklist.
-->

<DmSteps dir="horizontal" class="mt-20 px-4">
<div v-click><DmStep n="1" label="Define a traffic spike" /></div>
<div v-click><DmStep n="2" label="Run the load test" /></div>
<div v-click><DmStep n="3" label="Find the first bottleneck">Stack, database or provider quota</DmStep></div>
<div v-click><DmStep n="4" label="Fix it and run again" /></div>
</DmSteps>

<svg class="dg mt-6" viewBox="0 0 860 90">
  <defs>
    <marker id="arr-61" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-purple)"/></marker>
  </defs>
  <path v-click="4" d="M682 10 V50 H258 V14" class="dg-line" style="stroke:var(--dm-purple)" marker-end="url(#arr-61)"/>
  <text v-click="4" x="470" y="78" text-anchor="middle" class="dg-cap" style="fill:var(--dm-purple)">REPEAT</text>
</svg>
