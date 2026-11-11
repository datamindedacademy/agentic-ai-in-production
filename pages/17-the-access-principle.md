---
layout: default
outline: 17
tag: 'Is it safe? · access'
clicks: 3
---

# The access <span class="dm-accent">principle</span>

<!--
First the insiders. Picture the agent running with one account that can read every document. An employee asks about salaries.

[click] The agent can see them, so it answers. That's the first incident again in small: data in front of someone who should never see it.

[click] So the goal of this part is one line: the agent may reach what this user may reach, and nothing more.

[click] The trade-off is the one the organisation gave us on day one: as closed as necessary, as open as possible. Too closed and nobody uses the agent. Too open and salaries leak. We get there in three questions, one at a time. First: who is calling?
-->

<div :class="{ 'dg-dim': $clicks >= 2 }" style="transition: opacity 0.3s">
<svg class="dg" viewBox="0 0 860 196" style="display: block; max-height: 9.5rem; margin: 0 auto">
  <defs>
    <marker id="arr-21" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrc-21" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>
  <!-- the employee and the question -->
  <g transform="translate(50 92)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <text x="50" y="118" text-anchor="middle" class="dg-note" style="font-size:13px">Employee</text>
  <rect x="86" y="18" width="210" height="36" rx="18" fill="#fff" stroke="#080635" stroke-width="1.2"/>
  <text x="191" y="42" text-anchor="middle" style="font-size:16px;font-style:italic">"What are the salaries?"</text>
  <path d="M66 92 H316" class="dg-line" marker-end="url(#arr-21)"/>
  <!-- the agent with one account -->
  <g class="dg-solid"><rect x="320" y="66" width="230" height="52" rx="3"/><text x="435" y="98" text-anchor="middle" style="font-size:18px;font-weight:700">Knowledge agent</text></g>
  <g class="dg-key" transform="translate(338 138)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <text x="354" y="142" class="dg-cap" style="font-size:12px">ONE ACCOUNT · EVERY DOCUMENT</text>
  <path d="M550 92 H634" class="dg-line" marker-end="url(#arr-21)"/>
  <!-- every document, the salary report on top -->
  <path d="M650 52 h34 l10 10 v46 h-44 z" fill="#fff" stroke="#b4b4c4" stroke-width="1.6"/>
  <path d="M662 62 h34 l10 10 v46 h-44 z" fill="#fff" stroke="#b4b4c4" stroke-width="1.6"/>
  <path d="M674 72 h34 l10 10 v46 h-44 z" fill="#fff" stroke="#fc6b51" stroke-width="2.2"/>
  <text x="732" y="106" style="font-size:17px;font-weight:700;fill:#fc6b51">Salary report</text>
  <!-- click 1: the answer comes back -->
  <g v-click="1">
    <path d="M696 128 V170 H318" class="dg-line" style="stroke:#fc6b51;stroke-width:2.4" marker-end="url(#arrc-21)"/>
    <rect x="86" y="152" width="226" height="36" rx="18" fill="#fff" stroke="#fc6b51" stroke-width="2"/>
    <text x="199" y="176" text-anchor="middle" style="font-size:16px;font-style:italic;fill:#fc6b51">"Here they are: ..."</text>
  </g>
</svg>
</div>
<div v-click="2" style="margin-top: 0.6rem">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.25; margin-top: 0.4rem; color: var(--dm-navy)">The agent may reach what this user may reach, and nothing more.</p>
</div>
<div v-click="3" style="margin-top: 0.8rem">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.3rem; color: var(--dm-navy)">As closed as necessary, as open as possible.</p>
</div>
