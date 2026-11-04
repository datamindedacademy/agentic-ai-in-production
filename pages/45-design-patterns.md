---
layout: default
outline: 45
tag: Security
---

<style>
.dg .dg-cap { font-size: 11px; }
</style>

# If you can't catch every injection, <span class="dm-accent">make it harmless</span>

<!--
If you can't spot every injection, design so an injection can't do much. A 2025 paper collects six patterns; two are easy to picture.

[click] Plan then execute: the agent writes its to-do list before it reads anything untrusted, so the content can't add new items.

[click] Dual LLM: one model reads the dangerous text in quarantine and only passes on simple values, and the model that can use tools never sees the raw text. Like a mail room that opens suspicious letters so the CEO never touches them.
-->

<div class="grid grid-cols-2 gap-8 mt-6">
<div v-click>
<div :class="$clicks > 1 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
<DmCard header="Plan then execute" tone="violet">
<svg class="dg" viewBox="0 0 400 170">
  <defs><marker id="arr-45a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g class="dg-solid"><rect x="10" y="20" width="110" height="50" rx="4"/><text x="65" y="50" text-anchor="middle" style="font-size:14px;font-weight:700">1 Plan fixed</text></g>
  <path d="M120 45 H148" class="dg-line" marker-end="url(#arr-45a)"/>
  <g class="dg-node"><rect x="152" y="20" width="110" height="50" rx="4"/><text x="207" y="41" text-anchor="middle" style="font-size:13px">2 Read</text><text x="207" y="58" text-anchor="middle" style="font-size:13px">untrusted text</text></g>
  <path d="M262 45 H290" class="dg-line" marker-end="url(#arr-45a)"/>
  <g class="dg-node"><rect x="294" y="20" width="96" height="50" rx="4"/><text x="342" y="41" text-anchor="middle" style="font-size:13px">3 Run the</text><text x="342" y="58" text-anchor="middle" style="font-size:13px">planned steps</text></g>
  <path d="M207 70 V108" stroke="#fc6b51" stroke-width="2" fill="none" stroke-dasharray="4 3"/>
  <g class="dg-ghost"><rect x="152" y="112" width="110" height="40" rx="4"/></g>
  <text x="207" y="137" text-anchor="middle" style="font-size:13px">New action</text>
  <path d="M200 82 L214 98 M214 82 L200 98" stroke="var(--dm-coral)" stroke-width="3" fill="none"/>
</svg>
<div class="text-center text-sm font-bold">To-do list fixed before reading</div>
</DmCard>
</div>
</div>
<div v-click>
<DmCard header="Dual LLM" tone="violet">
<svg class="dg" viewBox="0 0 400 170">
  <defs><marker id="arr-45b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <text x="10" y="32" class="dg-cap">UNTRUSTED</text>
  <path d="M10 40 H86" class="dg-line" marker-end="url(#arr-45b)"/>
  <g class="dg-node"><rect x="90" y="10" width="100" height="60" rx="4"/><text x="140" y="36" text-anchor="middle" style="font-size:13px;font-weight:700">Quarantined</text><text x="140" y="54" text-anchor="middle" style="font-size:13px">reads the text</text></g>
  <path d="M190 40 H266" class="dg-line" marker-end="url(#arr-45b)"/>
  <text x="228" y="32" text-anchor="middle" style="font-size:12px">value only</text>
  <g class="dg-solid"><rect x="270" y="10" width="100" height="60" rx="4"/><text x="320" y="36" text-anchor="middle" style="font-size:13px;font-weight:700">Privileged</text><text x="320" y="54" text-anchor="middle" style="font-size:13px">uses the tools</text></g>
  <rect x="85" y="104" width="110" height="34" rx="17" fill="#fff" stroke="#543edc" stroke-width="1.2"/>
  <text x="140" y="126" text-anchor="middle" style="font-size:14px;font-weight:700">amount = 42</text>
  <path d="M140 70 V102" class="dg-line-soft"/>
</svg>
<div class="text-center text-sm font-bold">One model reads, the other acts</div>
</DmCard>
</div>
</div>
