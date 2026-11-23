---
layout: default
outline: 25
whatif: acts
tag: 'Is it safe? · access'
clicks: 2
---

# Limits: prompt <span class="dm-accent">versus API</span>

<!--
The right token tells the document system who is asking. It doesn't tell it where a document may go.

[click] "Never share a document outside the company" in the system prompt is a suggestion. The model follows it most of the time, and an attacker only needs the other times.

[click] Put the limit in the document system, where the model can't argue with it. The prompt can ask for anything. The API just says no.
-->

<svg class="dg" viewBox="0 0 860 210" style="margin-top: 2.5rem">
  <defs><marker id="arr-29" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g class="dg-solid"><rect x="20" y="100" width="200" height="56" rx="3"/><text x="120" y="134" text-anchor="middle" style="font-size:17px">Knowledge agent</text></g>
  <path d="M220 128 H378" class="dg-line" marker-end="url(#arr-29)"/>
  <text x="299" y="116" text-anchor="middle" style="font-size:14px" fill="#080635">share</text>
  <text x="299" y="148" text-anchor="middle" class="dg-note" style="font-size:13px">the right token</text>
  <g class="dg-node"><rect x="380" y="100" width="200" height="56" rx="3"/></g>
  <text x="480" y="134" text-anchor="middle" style="font-size:17px;font-weight:700" fill="#080635">Document system</text>
  <g v-click="1" :style="{ opacity: $clicks > 1 ? 0.5 : 1, transition: 'opacity .3s' }">
    <g transform="rotate(-4 120 76)">
      <rect x="32" y="48" width="176" height="56" rx="2" fill="#ffd55b"/>
      <text x="120" y="72" text-anchor="middle" style="font-size:14px;font-style:italic" fill="#080635">Never share outside</text>
      <text x="120" y="92" text-anchor="middle" style="font-size:14px;font-style:italic" fill="#080635">the company</text>
    </g>
    <text x="120" y="182" text-anchor="middle" class="dg-note" style="font-size:13px">in the prompt · followed most of the time</text>
  </g>
  <g v-click="2">
    <rect x="600" y="70" width="10" height="116" rx="2" fill="#543edc"/>
    <g transform="translate(605 52)"><path d="M-5 -2 v-5 a5 5 0 0 1 10 0 v5" fill="none" stroke="#543edc" stroke-width="2.4"/><rect x="-8" y="-2" width="16" height="13" rx="2" fill="#543edc"/></g>
    <path d="M582 128 H594" style="stroke:#fc6b51;stroke-width:2.2"/>
    <g transform="translate(605 128)"><circle r="12" fill="#fc6b51"/><path d="M-5 -5 L5 5 M5 -5 L-5 5" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></g>
    <g transform="translate(740 128)" fill="#b4b4c4"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="740" y="160" text-anchor="middle" class="dg-note" style="font-size:13px">outside the company</text>
    <text x="480" y="182" text-anchor="middle" style="font-size:13px;font-weight:700" fill="#543edc">enforced on every call</text>
  </g>
</svg>

<div v-click="2" style="margin-top: 1.5rem" class="text-center"><p style="font-size: 1.8rem; font-weight: 700; color: var(--dm-navy)">A prompt is a suggestion, an API is a law.</p></div>
