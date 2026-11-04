---
layout: default
outline: 31
tag: Scale and cost
atlas: true
---

# Bye bye <span class="dm-accent">MCP</span>, at last

<!--
The second wall was the tool protocol.

[click] With MCP, every request opened new sessions: one for the orchestrator, one per slide page.

[click] Each session meant a handshake,

[click] and pouring every tool description into the context, 2 to 10 thousand tokens.

[click] Now multiply by pages, by 100 users, by a spike.

[click] We replaced it with skills loaded on demand and plain REST calls over a shared connection pool. More about skills in the last section.
-->

<div class="grid gap-6 mt-2 items-center" style="grid-template-columns: 1.7fr 1fr">
<svg class="dg" viewBox="0 0 600 280" :class="$clicks > 4 ? 'dg-dim' : ''">
  <defs><marker id="arr-34" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g class="dg-node"><rect x="0" y="96" width="94" height="68" rx="2"/></g>
  <text x="8" y="115" class="dg-note" style="font-size:14px">×1</text>
  <text x="8" y="135" style="font-size:14px;font-weight:700">user</text>
  <text x="8" y="153" style="font-size:14px;font-weight:700">message</text>
  <path d="M94 130 H108" class="dg-line" marker-end="url(#arr-34)"/>
  <g class="dg-solid">
    <rect x="112" y="90" width="150" height="80" rx="3"/>
    <text x="122" y="110" class="dg-cap" style="font-size:14px;letter-spacing:0.06em">ORCHESTRATOR</text>
    <text x="122" y="132" style="font-size:15px;font-weight:700">Atlas agent</text>
    <text x="120" y="150" class="dg-note" style="fill:#b3a7f2;font-size:14px">+ N vision subagents</text>
  </g>
  <g v-click>
    <text x="302" y="14" class="dg-cap" style="font-size:14px;letter-spacing:0.06em">MCP SESSIONS · TOOL PROTOCOL</text>
    <g class="dg-ghost"><rect x="466" y="100" width="134" height="80" rx="3"/></g>
    <text x="474" y="120" class="dg-cap" style="font-size:14px;letter-spacing:0.06em">RETRIEVAL</text>
    <text x="474" y="142" style="font-size:14px;font-weight:700">FastMCP server</text>
    <text x="474" y="158" class="dg-note" style="font-size:14px">stateful sessions</text>
    <g transform="translate(20 0)">
      <path d="M242 104 C 252 70, 252 44, 262 44" class="dg-line" marker-end="url(#arr-34)"/>
      <g class="dg-node"><rect x="266" y="28" width="164" height="32" rx="16"/></g>
      <text x="348" y="48" text-anchor="middle" style="font-size:14px">orchestrator</text>
      <path d="M430 44 C 445 44, 445 110, 452 118" class="dg-line-soft"/>
      <path d="M242 122 C 254 112, 254 96, 262 96" class="dg-line" marker-end="url(#arr-34)"/>
      <g class="dg-node"><rect x="266" y="80" width="164" height="32" rx="16"/></g>
      <text x="348" y="100" text-anchor="middle" style="font-size:14px">slide-analyst p1</text>
      <path d="M242 134 C 254 140, 254 148, 262 148" class="dg-line" marker-end="url(#arr-34)"/>
      <g class="dg-node"><rect x="266" y="132" width="164" height="32" rx="16"/></g>
      <text x="348" y="152" text-anchor="middle" style="font-size:14px">slide-analyst p2</text>
      <path d="M242 150 C 250 190, 254 200, 262 200" class="dg-line" marker-end="url(#arr-34)"/>
      <rect x="266" y="184" width="164" height="32" rx="16" style="fill:#fff;stroke:#080635;stroke-width:1.2;stroke-dasharray:4 3"/>
      <text x="348" y="204" text-anchor="middle" style="font-size:14px">… page N</text>
      <path d="M430 96 L452 130 M430 148 L452 140 M430 200 C 445 200, 445 160, 452 152" class="dg-line-soft"/>
    </g>
  </g>
</svg>
<div class="flex flex-col gap-3">
  <div v-click><div :class="$clicks > 2 ? 'dg-dim' : ''"><DmBanner tone="navy" icon="i-ph-handshake-bold">Handshake per session</DmBanner></div></div>
  <div v-click><div :class="$clicks > 3 ? 'dg-dim' : ''"><DmBanner tone="navy" icon="i-ph-brackets-curly-bold">Tool descriptions: 2–10k tokens</DmBanner></div></div>
  <div v-click><div :class="$clicks > 4 ? 'dg-dim' : ''"><DmBanner icon="i-ph-x-bold">× pages × users × spike</DmBanner></div></div>
  <div v-click>
    <div class="font-bold text-sm" style="color: var(--dm-purple)">Skills on demand, REST over a shared pool</div>
    <svg class="dg" viewBox="0 0 320 70" style="margin-top: 0.4rem">
      <defs><marker id="arr-34b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
      <g class="dg-solid"><rect x="0" y="12" width="88" height="46" rx="3"/></g>
      <text x="44" y="40" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#fff">Agent</text>
      <path d="M88 35 H112" class="dg-line" marker-end="url(#arr-34b)"/>
      <g class="dg-node"><rect x="116" y="12" width="100" height="46" rx="23"/></g>
      <text x="166" y="40" text-anchor="middle" style="font-size:13px;font-weight:700">Shared pool</text>
      <path d="M216 35 H236" class="dg-line" marker-end="url(#arr-34b)"/>
      <g class="dg-node"><rect x="240" y="12" width="80" height="46" rx="3"/></g>
      <text x="280" y="40" text-anchor="middle" style="font-size:14px;font-weight:700">REST</text>
    </svg>
  </div>
</div>
</div>
