---
layout: default
outline: 35
whatif: code
tag: 'Is it safe? · attackers and power'
clicks: 3
---

# Agent-written code and the <span class="dm-accent">sandbox</span>

<!--
Last what if: the agent writes a Python report and runs it. July 2025: a compromised coding extension shipped a prompt telling its agent to wipe the home directory and delete cloud resources. No damage was confirmed, but nothing around the agent would have stopped it. A tool can only do what we coded; code can do anything. So the limit has to come from where it runs: a sandbox. Like a children's sandbox: build anything you like, the sand stays in the box.

[click] First wall: the report script runs in a box, on a copy of the data.

[click] Second wall: the credentials stay outside the box. Same rule as token exchange: the agent never holds the key.

[click] Third wall: the door to the internet is shut, and opens only for approved addresses. The environment is the hard boundary, and the model's own judgement is a bonus. How strong should the walls be? That is the backup slide on isolation levels, if you want it. Why build a box at all, why not ask a human before each script? Next slide.

Source for the card: https://www.theregister.com/2025/07/24/amazon_q_ai_prompt/
-->

<div v-if="$clicks < 1" class="ev36" style="width: 94%; margin: 1.5rem auto 0">
  <DmEvidence src="/incidents/40-amazon-q.png" height="14rem" style="width: 100%" />
</div>

<svg v-else class="dg mt-6" viewBox="0 0 700 240" style="display: block; width: 96%; margin-left: auto; margin-right: auto">
  <defs>
    <marker id="arr-40" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g :style="{ opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g class="dg-group"><rect x="10" y="20" width="360" height="130" rx="6" style="stroke:var(--dm-navy);stroke-width:1.5"/></g>
    <text x="24" y="40" class="dg-cap">SANDBOX</text>
    <g class="dg-node" style="--dm-purple: var(--dm-navy)">
      <rect x="26" y="76" width="160" height="50" rx="3"/>
      <text x="106" y="106" text-anchor="middle" style="font-size:14px">Python report</text>
      <rect x="206" y="76" width="148" height="50" rx="3"/>
      <text x="280" y="106" text-anchor="middle" style="font-size:14px">Copy of the data</text>
    </g>
    <path d="M186 101 H204" class="dg-line" marker-end="url(#arr-40)"/>
  </g>
  <g :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g class="dg-node" style="--dm-purple: var(--dm-navy)"><rect x="115" y="186" width="150" height="40" rx="3"/></g>
    <foreignObject x="131" y="195" width="24" height="24"><div class="i-ph-key-bold" style="font-size:22px;color:var(--dm-navy)"></div></foreignObject>
    <text x="162" y="211" style="font-size:14px">Credentials</text>
    <path d="M190 186 V160" class="dg-line-soft" style="stroke:var(--dm-coral)"/>
    <path d="M182 142 L198 158 M198 142 L182 158" style="stroke:var(--dm-coral);stroke-width:2.5;fill:none"/>
    <text x="282" y="210" style="font-size:14px;fill:var(--dm-muted)">stay outside</text>
  </g>
  <g :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }">
    <path d="M370 101 H462" class="dg-line" style="stroke-dasharray:5 4"/>
    <path d="M500 101 H560" class="dg-line" style="stroke-dasharray:5 4" marker-end="url(#arr-40)"/>
    <rect x="466" y="92" width="30" height="24" rx="4" style="fill:var(--dm-purple)"/>
    <path d="M472 92 V84 a9 9 0 0 1 18 0 V92" style="fill:none;stroke:var(--dm-purple);stroke-width:3"/>
    <circle cx="481" cy="103" r="3" style="fill:#fff"/>
    <text x="481" y="140" text-anchor="middle" style="font-size:16px;fill:var(--dm-muted)">Only approved hosts</text>
    <g class="dg-ghost"><rect x="564" y="76" width="126" height="50" rx="3"/></g>
    <text x="627" y="106" text-anchor="middle" style="font-size:14px">Internet</text>
  </g>
</svg>
