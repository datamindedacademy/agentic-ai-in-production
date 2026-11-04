---
layout: default
outline: 49
tag: From skills to sandboxes
---

# The harness decides what to call, the <span class="dm-accent">sandbox</span> decides what it can touch

<!--
In Agentic AI Foundations you took the harness apart: the loop that calls the model, runs a tool and feeds back the result.

[click] Think of it as an operating system: the model is the CPU, the context window is the memory, and the harness manages tools, planning and sub-agents.

[click] In production there's a second question: where do those tool calls actually run, and what can they touch? That's the sandbox.
-->

<div class="grid grid-cols-2 gap-10 mt-4 items-center">
<div>
<svg class="dg" viewBox="0 0 440 250">
  <defs>
    <marker id="arr-49" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g v-click>
    <g class="dg-group"><rect x="20" y="10" width="400" height="130" rx="6"/></g>
    <text x="32" y="28" class="dg-cap">AGENT HARNESS (OS)</text>
    <g class="dg-node">
      <rect x="36" y="52" width="110" height="44" rx="3"/>
      <text x="91" y="79" text-anchor="middle" style="font-size:13px">Tools</text>
      <rect x="165" y="52" width="110" height="44" rx="3"/>
      <text x="220" y="79" text-anchor="middle" style="font-size:13px">Planning</text>
      <rect x="294" y="52" width="110" height="44" rx="3"/>
      <text x="349" y="79" text-anchor="middle" style="font-size:13px">Sub-agents</text>
    </g>
    <path d="M125 190 V142" class="dg-line" marker-end="url(#arr-49)"/>
    <g class="dg-solid">
      <rect x="50" y="190" width="150" height="44" rx="3"/>
      <text x="64" y="208" class="dg-cap">MODEL</text>
      <text x="64" y="226" style="font-size:14px;font-weight:700">(CPU)</text>
    </g>
    <path d="M315 190 V142" class="dg-line" marker-end="url(#arr-49)"/>
    <g class="dg-solid">
      <rect x="240" y="190" width="150" height="44" rx="3"/>
      <text x="254" y="208" class="dg-cap">CONTEXT WINDOW</text>
      <text x="254" y="226" style="font-size:14px;font-weight:700">(RAM)</text>
    </g>
  </g>
  <g v-click>
    <rect x="28" y="42" width="126" height="64" rx="4" style="fill:none;stroke:var(--dm-purple);stroke-width:2;stroke-dasharray:6 4"/>
    <text x="34" y="122" class="dg-cap">SANDBOX</text>
  </g>
</svg>
</div>
<div v-after class="flex flex-col gap-6">
  <DmCard header="Harness" tone="navy"><div class="text-lg">What to call</div></DmCard>
  <DmCard header="Sandbox" tone="violet"><div class="text-lg">What it can touch</div></DmCard>
</div>
</div>
