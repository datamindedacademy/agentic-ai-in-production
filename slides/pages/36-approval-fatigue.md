---
layout: default
outline: 36
tag: 'Is it safe? · attackers and power'
clicks: 2
---

<!-- Sources: https://www.anthropic.com/engineering/how-we-contain-claude (roughly 93% of permission prompts approved); https://www.anthropic.com/engineering/claude-code-sandboxing (sandboxing reduces permission prompts by 84%) -->

# Approval fatigue

<!--
Why not just ask a human before every action? You know how that ends: like cookie banners, everybody clicks yes. Asking stops being a control.

[click] The makers of a coding agent measured it: users approved about 93% of the permission prompts. People stop reading.

[click] After they added an operating-system sandbox, prompts dropped by 84%, and the ones left mean something. So keep approvals for the few actions that matter, like the wide share of a confidential document, and let the box carry the rest. That is why the sandbox matters.
-->

<p class="mt-2 mb-0" style="font-size: 1.3rem; color: var(--dm-muted)">Ask a human before every action?</p>

<div class="grid gap-12 mt-6" style="grid-template-columns: 2fr 3fr; align-items: center">
  <svg class="dg" viewBox="0 0 360 260" style="width: 100%">
    <g :style="{ opacity: $clicks >= 2 ? 0.25 : 1, transition: 'opacity 0.3s' }">
    <g v-for="i in 4" :key="i" :transform="'translate(' + (i - 1) * 18 + ' ' + (i - 1) * 18 + ')'">
      <rect x="4" y="4" width="280" height="130" rx="8" style="fill: #fff; stroke: var(--dm-navy); stroke-width: 1.5"/>
      <text x="22" y="40" style="font-size: 17px; font-weight: 700">Allow this action?</text>
      <rect x="22" y="84" width="80" height="32" rx="4" style="fill: var(--dm-purple)"/>
      <text x="62" y="105" text-anchor="middle" style="font-size: 14px; fill: #fff; font-weight: 700">Yes</text>
      <rect x="114" y="84" width="80" height="32" rx="4" style="fill: #fff; stroke: var(--dm-muted); stroke-dasharray: 4 3"/>
      <text x="154" y="105" text-anchor="middle" style="font-size: 14px; fill: var(--dm-muted)">No</text>
    </g>
    </g>
    <g transform="translate(72 72)">
      <rect x="4" y="4" width="280" height="130" rx="8" :style="{ fill: '#fff', stroke: $clicks >= 2 ? 'var(--dm-coral)' : 'var(--dm-navy)', strokeWidth: $clicks >= 2 ? 3 : 1.5 }"/>
      <text v-if="$clicks < 2" x="22" y="40" style="font-size: 17px; font-weight: 700">Allow this action?</text>
      <text v-else x="22" y="36" style="font-size: 17px; font-weight: 700"><tspan x="22">Share this report with</tspan><tspan x="22" dy="22">the whole company?</tspan></text>
      <rect x="22" y="84" width="80" height="32" rx="4" style="fill: var(--dm-purple)"/>
      <text x="62" y="105" text-anchor="middle" style="font-size: 14px; fill: #fff; font-weight: 700">Yes</text>
      <rect x="114" y="84" width="80" height="32" rx="4" style="fill: #fff; stroke: var(--dm-muted); stroke-dasharray: 4 3"/>
      <text x="154" y="105" text-anchor="middle" style="font-size: 14px; fill: var(--dm-muted)">No</text>
    </g>
  </svg>
  <div class="flex flex-col gap-10">
    <div v-click="1" :class="{ 'dg-dim': $clicks >= 2 }">
      <Stat value="93%" label="of permission prompts approved" />
    </div>
    <div v-click="2">
      <Stat value="84%" label="fewer permission prompts with a sandbox" />
    </div>
  </div>
</div>
