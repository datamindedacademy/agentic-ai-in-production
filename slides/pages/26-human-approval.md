---
layout: default
outline: 26
whatif: acts
tag: 'Is it safe? · access'
clicks: 4
---

# Human approval for <span class="dm-accent">risky shares</span>

<!--
Some actions you don't want any agent to take alone: sharing a confidential document widely, deleting data, emailing a customer.

[click] The agent proposes: share the confidential forecast with 40 people.

[click] The system, not the agent, sees a confidential document going to many people and asks for approval.

[click] The document's owner approves.

[click] Only then does the document system share it. The approval lives in the system, not in the agent asking nicely. One warning: approvals wear people out. We'll see how badly in the last part of this section.
-->

<div class="flex gap-3 justify-center" style="margin-top: 0.6rem">
  <div v-for="c in ['Share confidential document widely', 'Delete data', 'Email a customer']" :key="c" class="px-4 py-2 rounded-lg" style="background: var(--dm-surface); color: var(--dm-muted); font-size: 1.05rem">{{ c }}</div>
</div>

<svg class="dg" viewBox="0 0 860 210" style="margin-top: 1.4rem">
  <defs><marker id="arrp-30" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker></defs>
  <g v-click="1">
    <rect x="100" y="8" width="440" height="194" rx="12" fill="#fff" stroke="#cacdf9" stroke-width="2"/>
    <text x="124" y="40" class="dg-cap" style="font-size:12px">APPROVAL REQUEST</text>
    <text x="124" y="76" style="font-size:18px" fill="#080635">Knowledge agent wants to share</text>
    <text x="124" y="104" style="font-size:18px;font-weight:700" fill="#080635">Forecast (confidential)</text>
    <text x="124" y="132" style="font-size:18px" fill="#080635">with 40 people</text>
    <rect x="330" y="152" width="80" height="32" rx="6" fill="#fff" stroke="#b4b4c4" stroke-width="1.4"/>
    <text x="370" y="173" text-anchor="middle" style="font-size:14px" fill="#4a4868">Reject</text>
    <rect x="420" y="152" width="100" height="32" rx="6" :fill="$clicks >= 3 ? '#8fdb3d' : '#e9edff'"/>
    <text x="470" y="173" text-anchor="middle" style="font-size:14px;font-weight:700" :fill="$clicks >= 3 ? '#080635' : '#4a4868'">✓ Approve</text>
  </g>
  <g v-click="2" transform="rotate(-8 450 104)">
    <rect x="360" y="86" width="180" height="36" rx="4" fill="#fff" fill-opacity="0.85" stroke="#fc6b51" stroke-width="2.4"/>
    <text x="450" y="110" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:15px;font-weight:700;letter-spacing:0.08em" fill="#fc6b51">NEEDS APPROVAL</text>
  </g>
  <g v-click="3">
    <g transform="translate(580 166)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="580" y="196" text-anchor="middle" class="dg-note" style="font-size:13px">Owner</text>
  </g>
  <g v-click="4">
    <path d="M542 60 H658" class="dg-line" style="stroke:#543edc;stroke-width:2.4" marker-end="url(#arrp-30)"/>
    <g class="dg-node"><rect x="660" y="32" width="180" height="56" rx="3"/></g>
    <text x="750" y="66" text-anchor="middle" style="font-size:16px;font-weight:700" fill="#080635">Document system</text>
    <circle cx="718" cy="110" r="9" fill="#8fdb3d"/>
    <path d="M713 110 L717 114 L724 106" stroke="#080635" stroke-width="2" fill="none" stroke-linecap="round"/>
    <text x="734" y="115" style="font-size:14px" fill="#080635">Shared</text>
  </g>
</svg>
