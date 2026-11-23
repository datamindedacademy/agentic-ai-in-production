---
layout: default
outline: 60
tag: 'Lab'
clicks: 3
---

# The lab: <span class="dm-accent">bring down the bill</span>

<style>
:deep(.dm-step-label) { font-family: inherit; font-size: 20px !important; text-transform: none !important; letter-spacing: 0 !important; color: var(--dm-navy) !important; font-weight: 700; }
:deep(.dm-step-circle) { width: 88px !important; height: 88px !important; font-size: 36px !important; }
:deep(.dm-step) { gap: 12px !important; }
:deep(.dm-step-content) { min-width: 0; }
.lab-min { margin-top: 0.4rem; text-align: center; font-size: 1rem; color: var(--dm-muted); }
</style>

<!--
In the lab you take question 3, what does it cost, and answer it yourself, on an agent that already works. The model is fixed, so every saving has to come from how the agent is built.

[click] First you read the bill before you touch anything.

[click] Then the first saving together: you rebuild the complaint desk, with code for the rules and one model call for the reading.

[click] And then the rest of the bill is yours: three savings that hold, and one change that sounded good and did not pay. We end with a debrief on your bills.
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 30%"><DmAnchor uid="62" compact current="cost" /></div>

<DmSteps dir="horizontal" class="mt-28 px-4">
<div v-click><DmStep n="1" label="Know your bill" /><div class="lab-min">20 min</div></div>
<div v-click><DmStep n="2" label="Rebuild the complaint desk" /><div class="lab-min">30 min</div></div>
<div v-click><DmStep n="3" label="Three savings, one that did not pay" /><div class="lab-min">50 min</div></div>
</DmSteps>
