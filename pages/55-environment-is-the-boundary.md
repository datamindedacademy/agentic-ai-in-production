---
layout: default
outline: 55
tag: From skills to sandboxes
clicks: 4
---

# When the agent writes its own code, <span class="dm-accent">the prompt can't protect you</span>

<!--
Atlas reads. The refund agent presses buttons. Time for the last tile.

[click] Now meet the analyst agent: it writes Python and runs it on company data. Here the prompt can't protect you at all, because the code does whatever it does. So the limits have to come from where it runs.

[click] Put the code in a box with a copy of the data.

[click] Keep the credentials outside the box.

[click] And keep the door to the internet shut, opening it only for approved addresses. Anthropic puts it well: the environment is the hard boundary; the model's own judgement is a bonus. (https://www.anthropic.com/engineering/how-we-contain-claude)
-->

<div class="flex items-center gap-6 mt-6">
<div class="shrink-0" :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s', width: '150px' }">
  <DmIconBadge icon="i-ph-terminal-window-bold" label="Analyst agent" sub="Runs code" tone="dark" />
</div>
<svg class="dg" viewBox="0 0 700 270" style="flex: 1; min-width: 0; width: 0">
  <defs>
    <marker id="arr-55" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g class="dg-group"><rect x="10" y="20" width="360" height="180" rx="6" style="stroke:var(--dm-navy);stroke-width:1.5"/></g>
    <text x="24" y="40" class="dg-cap">SANDBOX</text>
    <g class="dg-node" style="--dm-purple: var(--dm-navy)">
      <rect x="26" y="76" width="160" height="50" rx="3"/>
      <text x="106" y="106" text-anchor="middle" style="font-size:14px">Agent-written code</text>
      <rect x="206" y="76" width="148" height="50" rx="3"/>
      <text x="280" y="106" text-anchor="middle" style="font-size:14px">Data copy</text>
    </g>
    <path d="M186 101 H204" class="dg-line" marker-end="url(#arr-55)"/>
  </g>
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g class="dg-node dg-danger"><rect x="115" y="222" width="150" height="40" rx="3"/></g>
    <text x="190" y="247" text-anchor="middle" style="font-size:14px">Credentials</text>
    <path d="M190 220 V206" class="dg-line-soft" style="stroke:var(--dm-coral)"/>
    <path d="M182 190 L198 206 M198 190 L182 206" style="stroke:var(--dm-coral);stroke-width:2.5;fill:none"/>
    <text x="282" y="246" style="font-size:14px;fill:var(--dm-muted)">stay outside</text>
  </g>
  <g :style="{ opacity: $clicks >= 4 ? 1 : 0, transition: 'opacity 0.3s' }">
    <path d="M370 101 H462" class="dg-line" style="stroke-dasharray:5 4"/>
    <path d="M500 101 H560" class="dg-line" style="stroke-dasharray:5 4" marker-end="url(#arr-55)"/>
    <rect x="466" y="92" width="30" height="24" rx="4" style="fill:var(--dm-purple)"/>
    <path d="M472 92 V84 a9 9 0 0 1 18 0 V92" style="fill:none;stroke:var(--dm-purple);stroke-width:3"/>
    <circle cx="481" cy="103" r="3" style="fill:#fff"/>
    <text x="481" y="140" text-anchor="middle" style="font-size:13px;fill:var(--dm-muted)">Only approved hosts</text>
    <g class="dg-ghost"><rect x="564" y="76" width="126" height="50" rx="3"/></g>
    <text x="627" y="106" text-anchor="middle" style="font-size:14px">Internet</text>
  </g>
</svg>
</div>
