---
layout: default
outline: 21
tag: 'Is it safe? · access'
clicks: 3
---

# Three access <span class="dm-accent">levels</span>

<!--
We know who is calling. Second question: what may they see? Yes or no is too blunt for documents. Take one salary report. The same document gives three answers, depending on who asks.

[click] The payroll team gets full access: the whole document. The rule reads: payroll team has full access to salary reports.

[click] HR managers get metadata only: they see that the report exists, who wrote it and when, so they know who to ask.

[click] Everyone else gets no access: for them, the report doesn't exist. Each rule combines who you are with what the document is, and business owners write them, not engineers. These three levels are one choice, not a standard. Your domain may need other levels, so design them with the business.
-->

<div class="flex gap-3" style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.12em">
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-surface); color: var(--dm-muted)">✓ WHO IS CALLING</div>
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-navy); color: #fff">WHAT THEY MAY SEE</div>
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-surface); color: var(--dm-muted)">WHAT THE AGENT MAY DO</div>
</div>

<svg class="dg mx-auto" viewBox="0 0 860 282" style="max-height: 15rem; margin-top: 1rem">
  <text x="430" y="16" text-anchor="middle" class="dg-cap">ONE SALARY REPORT</text>
  <g v-click="1">
    <g transform="translate(145 48)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="145" y="84" text-anchor="middle" style="font-size:17px;font-weight:700" fill="#080635">Payroll team</text>
    <path d="M80 98 H192 L210 116 V238 H80 Z" fill="#fff" stroke="#080635" stroke-width="2"/>
    <text x="92" y="124" style="font-size:13px;font-weight:700" fill="#080635">Salary report</text>
    <text x="92" y="141" style="font-size:11px" fill="#4a4868">author · date</text>
    <line x1="92" y1="149" x2="198" y2="149" stroke="#cacdf9"/>
    <g fill="#080635" opacity="0.55"><rect x="92" y="158" width="106" height="6" rx="2"/><rect x="92" y="172" width="94" height="6" rx="2"/><rect x="92" y="186" width="106" height="6" rx="2"/><rect x="92" y="200" width="80" height="6" rx="2"/><rect x="92" y="214" width="100" height="6" rx="2"/></g>
    <rect x="110" y="250" width="70" height="28" rx="6" fill="#8fdb3d"/>
    <text x="145" y="269" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;font-weight:700;letter-spacing:0.06em" fill="#080635">FULL</text>
  </g>
  <g v-click="2">
    <g transform="translate(430 48)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="430" y="84" text-anchor="middle" style="font-size:17px;font-weight:700" fill="#080635">HR managers</text>
    <path d="M365 98 H477 L495 116 V238 H365 Z" fill="#fff" stroke="#080635" stroke-width="2"/>
    <text x="377" y="124" style="font-size:13px;font-weight:700" fill="#080635">Salary report</text>
    <text x="377" y="141" style="font-size:11px" fill="#4a4868">author · date</text>
    <line x1="377" y1="149" x2="483" y2="149" stroke="#cacdf9"/>
    <rect x="377" y="156" width="106" height="70" rx="4" fill="#e9edff"/>
    <rect x="422" y="190" width="16" height="13" rx="2" fill="#543edc"/>
    <path d="M425 190 V185 a5 5 0 0 1 10 0 V190" fill="none" stroke="#543edc" stroke-width="2.5"/>
    <rect x="375" y="250" width="110" height="28" rx="6" fill="#ffd55b"/>
    <text x="430" y="269" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;font-weight:700;letter-spacing:0.06em" fill="#080635">METADATA</text>
  </g>
  <g v-click="3">
    <g transform="translate(715 48)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="715" y="84" text-anchor="middle" style="font-size:17px;font-weight:700" fill="#080635">Everyone else</text>
    <path d="M650 98 H762 L780 116 V238 H650 Z" fill="none" stroke="#b4b4c4" stroke-width="2" stroke-dasharray="6 5"/>
    <text x="715" y="172" text-anchor="middle" style="font-size:13px" fill="#4a4868">not in the results</text>
    <rect x="655" y="250" width="120" height="28" rx="6" fill="#fc6b51"/>
    <text x="715" y="269" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;font-weight:700;letter-spacing:0.06em" fill="#fff">NO ACCESS</text>
  </g>
</svg>

<div v-click="3" style="margin-top: 1rem" class="text-center"><p style="color: var(--dm-muted)">One way to cut it. Define yours for your domain.</p></div>
