---
layout: default
outline: 45
tag: 'Will it scale?'
practice: true
---

# What we hit: the <span class="dm-accent">tool protocol</span>

<!--
The next thing the load test found was the tool protocol, MCP. This one only showed up under load.

[click] The hit: under load, [state the symptom in one sentence, soft words, until the speaker supplies the number]. Now the cause.

[click] The way we ran it, every agent opened its own session to the tool server and kept it open while it reasoned. One question from one user held one session for the orchestrator, plus one per page, each open for minutes. Picture a call centre where every caller keeps the line open while they think. You run out of lines long before you run out of staff.

[click] And every session started by loading the full list of tool descriptions into that agent's context, 2 to 10 thousand tokens before any work. Every time a line opens, the agent is read the whole tool catalogue before it may ask anything.

[click] Now multiply: sessions per question, by users, by a spike. Skip this click if you are behind. The fix is on the next slide.
-->

<div class="grid gap-6 mt-2 items-start" style="grid-template-columns: 1.7fr 1fr">
<svg class="dg" viewBox="0 0 600 280" style="width: 100%">
  <defs><marker id="arr-45" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g class="dg-node"><rect x="0" y="96" width="94" height="68" rx="2"/></g>
  <text x="8" y="115" class="dg-note" style="font-size:14px">×1</text>
  <text x="8" y="135" style="font-size:14px;font-weight:700">user</text>
  <text x="8" y="153" style="font-size:14px;font-weight:700">message</text>
  <path d="M94 130 H108" class="dg-line" marker-end="url(#arr-45)"/>
  <g class="dg-solid">
    <rect x="112" y="90" width="150" height="80" rx="3"/>
    <text x="122" y="110" class="dg-cap" style="font-size:14px;letter-spacing:0.06em">ORCHESTRATOR</text>
    <text x="122" y="132" style="font-size:15px;font-weight:700">Knowledge agent</text>
    <text x="120" y="150" class="dg-note" style="fill:#e4defc;font-size:14px">+ N sub-agents</text>
  </g>
  <g class="dg-ghost"><rect x="490" y="100" width="110" height="80" rx="3"/></g>
  <text x="500" y="120" class="dg-cap" style="font-size:14px;letter-spacing:0.06em">TOOLS</text>
  <text x="500" y="146" style="font-size:15px;font-weight:700">Tool server</text>
  <g v-click="4">
    <g transform="translate(20 0)">
      <g v-for="o in [16, 8]" :key="o" class="dg-ghost" :transform="`translate(${o} ${o})`">
        <rect x="266" y="28" width="164" height="32" rx="16"/><rect x="266" y="80" width="164" height="32" rx="16"/><rect x="266" y="132" width="164" height="32" rx="16"/><rect x="266" y="184" width="164" height="32" rx="16"/>
      </g>
    </g>
    <text x="545" y="214" text-anchor="middle" style="font-size:18px;font-weight:700;fill:var(--dm-coral)">× users × spike</text>
  </g>
  <g v-click="2">
    <text x="302" y="14" class="dg-cap" style="font-size:14px;letter-spacing:0.06em">MCP SESSIONS · TOOL PROTOCOL</text>
    <g transform="translate(20 0)">
      <path d="M242 104 C 252 70, 252 44, 262 44" class="dg-line" marker-end="url(#arr-45)"/>
      <g class="dg-node"><rect x="266" y="28" width="164" height="32" rx="16"/></g>
      <text x="348" y="48" text-anchor="middle" style="font-size:14px">orchestrator</text>
      <path d="M430 44 C 445 44, 445 108, 468 120" class="dg-line-soft"/>
      <path d="M242 122 C 254 112, 254 96, 262 96" class="dg-line" marker-end="url(#arr-45)"/>
      <g class="dg-node"><rect x="266" y="80" width="164" height="32" rx="16"/></g>
      <text x="348" y="100" text-anchor="middle" style="font-size:14px">sub-agent 1</text>
      <path d="M242 134 C 254 140, 254 148, 262 148" class="dg-line" marker-end="url(#arr-45)"/>
      <g class="dg-node"><rect x="266" y="132" width="164" height="32" rx="16"/></g>
      <text x="348" y="152" text-anchor="middle" style="font-size:14px">sub-agent 2</text>
      <path d="M242 150 C 250 190, 254 200, 262 200" class="dg-line" marker-end="url(#arr-45)"/>
      <rect x="266" y="184" width="164" height="32" rx="16" style="fill:#fff;stroke:#080635;stroke-width:1.2;stroke-dasharray:4 3"/>
      <text x="348" y="204" text-anchor="middle" style="font-size:14px">… sub-agent N</text>
      <path d="M430 96 L468 132 M430 148 L468 144 M430 200 C 445 200, 445 160, 468 156" class="dg-line-soft"/>
    </g>
  </g>
  <g v-click="3">
    <g v-for="y in [28, 80, 132, 184]" :key="y">
      <rect v-for="k in 3" :key="k" x="300" :y="y + 4 + (k - 1) * 8" width="18" height="6" class="dg-block-soft"/>
    </g>
    <text x="286" y="262" style="font-size:15px;font-weight:700">tool list: 2–10k tokens each</text>
  </g>
</svg>
<div class="flex flex-col gap-3">
  <div v-click="1"><div :class="$clicks > 1 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <div class="dm-eyebrow">HIT</div>
    <div class="font-bold" style="font-size:1.7rem;line-height:1.1;color:var(--dm-purple)">Slow, then errors</div>
    <div class="dg-note" style="font-size:0.95rem">tool calls, under load</div>
  </div></div>
  <div v-click="2"><div :class="$clicks > 2 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <div class="dm-eyebrow">CAUSE</div>
    <div class="font-bold">A session per agent, kept open</div>
  </div></div>
  <div v-click="3"><div :class="$clicks > 3 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
    <div class="dm-eyebrow">CAUSE</div>
    <div class="font-bold">Tool descriptions in every context</div>
  </div></div>
</div>
</div>
