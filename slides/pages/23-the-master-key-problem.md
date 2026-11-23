---
layout: default
outline: 23
whatif: acts
tag: 'Is it safe? · access'
clicks: 5
---

# The master key <span class="dm-accent">problem</span>

<!--
Third question: what may the agent do? So far it only read. Now the first what if: it acts. It shares documents through the document system's sharing API. The sharing API belongs to another team and only accepts tokens made for it. The quick fix is a master key: a service account that may share any document, because the agent serves every employee.

[click] An employee writes: share the salary report with my team. It isn't theirs to share.

[click] The agent calls share with its master key.

[click] The document system sees a valid key and says yes. Like a hotel: a guest asks the cleaner to open room 412. The door sees a valid master key and opens.

[click] And the salary report lands in the inbox of the whole team. The API checked the agent, never the employee. That's the confused deputy: the agent has the power, the employee has the intent. A master key lets anyone borrow the agent's power.

[click] And this really happens. In July 2025 researchers showed it: an agent ran with a database key that skips every per-user check, so text in a support ticket made it read private tables. Dummy data, real mechanism. Source: https://generalanalysis.com/blog/supabase-mcp-blog
-->

<div class="flex gap-3" style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.12em">
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-surface); color: var(--dm-muted)">✓ WHO IS CALLING</div>
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-surface); color: var(--dm-muted)">✓ WHAT THEY MAY SEE</div>
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-navy); color: #fff">WHAT THE AGENT MAY DO</div>
</div>

<div class="flex items-center gap-5 rounded-xl px-7 py-3" style="background: var(--dm-surface); margin-top: 0.8rem">
  <div class="i-ph-share-network-bold" style="color: var(--dm-purple); font-size: 3.4rem"></div>
  <div>
    <div class="text-2xl font-bold" style="color: var(--dm-navy)">Knowledge agent · acts</div>
    <div class="text-base" style="color: var(--dm-muted)">shares documents through the document system</div>
  </div>
  <div class="flex items-center gap-4 ml-auto pl-7" style="border-left: 3px solid var(--dm-purple)">
    <div class="i-ph-key-bold" style="color: var(--dm-purple); font-size: 2.6rem"></div>
    <div style="font-family: ui-monospace, Menlo, monospace; font-size: 14px; letter-spacing: 0.14em; color: var(--dm-purple)">MASTER KEY · ANY DOCUMENT</div>
  </div>
</div>

<div class="relative" style="margin-top: 0.9rem">
<div :style="{ opacity: $clicks >= 5 ? 0.12 : 1, transition: 'opacity .3s' }">
<svg class="dg" viewBox="0 0 860 140">
  <defs>
    <marker id="arr-27" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrc-27" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>
  <g v-click="1">
    <rect x="4" y="2" width="300" height="34" rx="17" fill="#fff" stroke="#080635" stroke-width="1.2"/>
    <text x="154" y="24" text-anchor="middle" style="font-size:14px;font-style:italic" fill="#080635">"Share the salary report with my team"</text>
    <g transform="translate(40 82)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="40" y="112" text-anchor="middle" style="font-size:13px" fill="#080635">Employee</text>
    <text x="40" y="132" text-anchor="middle" style="font-size:13px;font-weight:700" fill="#fc6b51">not theirs to share</text>
  </g>
  <g v-click="2">
    <path d="M60 80 H118" class="dg-line" marker-end="url(#arr-27)"/>
    <g class="dg-solid"><rect x="120" y="56" width="180" height="48" rx="3"/><text x="210" y="86" text-anchor="middle" style="font-size:16px">Knowledge agent</text></g>
    <path d="M300 80 H470" class="dg-line" style="stroke:#fc6b51;stroke-width:2.2" marker-end="url(#arrc-27)"/>
    <text x="385" y="70" text-anchor="middle" style="font-size:13px" fill="#080635">share · master key</text>
    <g transform="translate(385 80)"><circle r="10" fill="#fc6b51"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round"/></g>
  </g>
  <g v-click="3">
    <g class="dg-node"><rect x="472" y="56" width="180" height="48" rx="3"/></g>
    <text x="562" y="86" text-anchor="middle" style="font-size:16px;font-weight:700" fill="#080635">Document system</text>
    <circle cx="530" cy="126" r="9" fill="#8fdb3d"/>
    <path d="M525 126 L529 130 L536 122" stroke="#080635" stroke-width="2" fill="none" stroke-linecap="round"/>
    <text x="546" y="131" style="font-size:14px" fill="#080635">key valid</text>
  </g>
  <g v-click="4">
    <path d="M652 80 H712" class="dg-line" style="stroke:#fc6b51;stroke-width:2.2" marker-end="url(#arrc-27)"/>
    <path d="M674 64 H684 L690 70 V84 H674 Z" fill="#fc6b51"/>
    <g fill="#080635">
      <g transform="translate(740 82)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
      <g transform="translate(784 82)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
      <g transform="translate(828 82)"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    </g>
    <text x="784" y="112" text-anchor="middle" style="font-size:13px" fill="#080635">Whole team</text>
    <text x="784" y="132" text-anchor="middle" style="font-size:13px;font-weight:700" fill="#fc6b51">salary report</text>
  </g>
</svg>
<div v-click="4" style="margin-top: 0.6rem; margin-right: 4rem">
<DmBanner tone="violet">The API checked the agent, never the employee.</DmBanner>
</div>
</div>
<div v-click="5" class="absolute inset-x-0" style="top: -0.4rem">
  <div class="text-center" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; color: var(--dm-purple)">THIS REALLY HAPPENS</div>
  <div style="margin-top: 0.4rem"><DmEvidence src="/incidents/27-supabase-mcp.png" height="11rem" /></div>
</div>
</div>
