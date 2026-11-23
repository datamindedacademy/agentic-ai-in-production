---
layout: default
outline: 34
tag: 'Is it safe? · attackers and power'
clicks: 3
practice: true
---

# SQL behind <span class="dm-accent">three locks</span>

<!--
Tools are rigid. Sometimes you want the agent to ask questions nobody foresaw, and SQL is perfect for that. You just do not want it loose in your database. The knowledge agent writes SQL freely, and none of the three locks is in the prompt: a prompt is a suggestion, remember. They sit outside the model.

[click] A read-only identity: it stops any change to the data, like a delete.

[click] Only the views we chose: it stops reading what was never meant to be shown, like a salaries table.

[click] A check before the query runs: it stops anything that is not a plain read. When a query bounces, the error comes back with a hint and the agent fixes it. Doing this well is the Talk to your data module; the principle is what matters here.
-->

<svg class="dg mt-2" viewBox="0 0 860 312">
  <defs>
    <marker id="arr-35n" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arr-35c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>
  <g class="dg-node"><rect x="0" y="50" width="120" height="190" rx="8"/></g>
  <text x="60" y="140" text-anchor="middle" style="font-size:15px;font-weight:700">Knowledge</text>
  <text x="60" y="158" text-anchor="middle" style="font-size:15px;font-weight:700">agent</text>
  <text x="140" y="212" style="font-family: ui-monospace, Menlo, monospace; font-size:12px; font-weight:700; fill:#080635">SELECT …</text>
  <path d="M126 222 H760" class="dg-line" marker-end="url(#arr-35n)"/>
  <path d="M770 72 V200 A40 11 0 0 0 850 200 V72" fill="#f2f2f4" stroke="#080635" stroke-width="1.5"/>
  <ellipse cx="810" cy="72" rx="40" ry="11" fill="#fff" stroke="#080635" stroke-width="1.5"/>
  <text x="810" y="236" text-anchor="middle" style="font-size:13px;font-weight:700">Database</text>
  <g v-click="1">
    <rect x="330" y="36" width="8" height="172" rx="2" fill="#080635"/><rect x="330" y="236" width="8" height="18" rx="2" fill="#080635"/>
    <text x="334" y="272" text-anchor="middle" class="dg-cap">WHO</text>
    <text x="334" y="290" text-anchor="middle" style="font-size:13px;font-weight:700">Read-only</text>
    <text x="334" y="306" text-anchor="middle" style="font-size:13px;font-weight:700">identity</text>
    <text x="140" y="60" style="font-family: ui-monospace, Menlo, monospace; font-size:12px;font-weight:700;fill:#fc6b51">DELETE FROM documents</text>
    <path d="M126 70 H316" stroke="#fc6b51" stroke-width="2.5" fill="none" marker-end="url(#arr-35c)"/>
    <path d="M318 64 l12 12 M330 64 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
  </g>
  <g v-click="2">
    <rect x="470" y="36" width="8" height="172" rx="2" fill="#080635"/><rect x="470" y="236" width="8" height="18" rx="2" fill="#080635"/>
    <text x="474" y="272" text-anchor="middle" class="dg-cap">WHAT</text>
    <text x="474" y="290" text-anchor="middle" style="font-size:13px;font-weight:700">Only the views</text>
    <text x="474" y="306" text-anchor="middle" style="font-size:13px;font-weight:700">we chose</text>
    <text x="140" y="110" style="font-family: ui-monospace, Menlo, monospace; font-size:12px;font-weight:700;fill:#fc6b51">SELECT * FROM salaries</text>
    <path d="M126 120 H456" stroke="#fc6b51" stroke-width="2.5" fill="none" marker-end="url(#arr-35c)"/>
    <path d="M458 114 l12 12 M470 114 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
  </g>
  <g v-click="3">
    <rect x="610" y="36" width="8" height="172" rx="2" fill="#080635"/><rect x="610" y="236" width="8" height="18" rx="2" fill="#080635"/>
    <text x="614" y="272" text-anchor="middle" class="dg-cap">HOW</text>
    <text x="614" y="290" text-anchor="middle" style="font-size:13px;font-weight:700">Checked before</text>
    <text x="614" y="306" text-anchor="middle" style="font-size:13px;font-weight:700">it runs</text>
    <text x="140" y="160" style="font-size:13px;font-weight:700;fill:#fc6b51">anything but a plain read</text>
    <path d="M126 170 H596" stroke="#fc6b51" stroke-width="2.5" fill="none" marker-end="url(#arr-35c)"/>
    <path d="M598 164 l12 12 M610 164 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
    <path d="M622 170 H660 V18 H60 V44" fill="none" class="dg-line" marker-end="url(#arr-35n)"/>
    <text x="360" y="12" text-anchor="middle" style="font-size:13px;font-weight:700">error + hint</text>
  </g>
</svg>

<div class="text-sm mt-1" style="color: var(--dm-muted)" :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }">Details: Talk to your data</div>
