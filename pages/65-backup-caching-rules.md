---
layout: default
outline: 65
tag: 'Backup'
clicks: 4
---

# Caching rules

<!--
The cache only reuses the start of a prompt it has already seen, up to the first thing that differs. So keep the start of the prompt boring. Four habits make the cache work.

[click] Put what never changes first: instructions, tool descriptions.

[click] Never put anything that changes at the top: no clock, no request ID, no user name before the instructions. One change at the top, and nothing below it is reused.

[click] Only ever add to the conversation, never rewrite earlier turns, and don't reorder or remove tools.

[click] Then check it works: every response tells you how many input tokens came from the cache. If that number is zero, you are paying full price and nobody told you. Providers also have a minimum prompt size below which nothing is cached, and there is no error.
-->

<div class="grid gap-6 mt-2" style="grid-template-columns: 1.7fr 1fr; align-items: start">
<svg class="dg" viewBox="0 0 640 330">
  <g v-click="2">
    <rect x="56" y="0" width="230" height="30" rx="15" fill="#fff" stroke="#fc6b51" stroke-width="2"/>
    <text x="171" y="20" text-anchor="middle" style="font-size:13px">clock · request ID · user name</text>
    <path d="M296 7 L312 23 M312 7 L296 23" stroke="#fc6b51" stroke-width="3" fill="none" stroke-linecap="round"/>
    <text x="330" y="20" style="font-size:13px;font-weight:700;fill:#fc6b51">One change at the top: nothing below is reused</text>
  </g>
  <g v-click="1">
    <path :d="$clicks >= 3 ? 'M48 46 H38 V232 H48' : 'M48 46 H38 V138 H48'" style="fill:none;stroke:#543edc;stroke-width:2.5"/>
    <text x="24" :y="$clicks >= 3 ? 139 : 92" text-anchor="middle" class="dg-cap" :transform="`rotate(-90 24 ${$clicks >= 3 ? 139 : 92})`" style="font-size:12px">REUSED</text>
    <g class="dg-solid"><rect x="56" y="44" width="250" height="46" rx="3"/><text x="70" y="72" style="font-size:15px">Instructions</text></g>
    <g class="dg-solid"><rect x="56" y="94" width="250" height="46" rx="3"/><text x="70" y="122" style="font-size:15px">Tool descriptions</text></g>
    <text x="330" y="98" class="dg-cap" style="font-size:15px">NEVER CHANGES</text>
  </g>
  <g v-click="3">
    <rect x="56" y="144" width="250" height="90" rx="3" fill="#cdd0d8"/><text x="70" y="194" style="font-size:15px">History</text>
    <text x="330" y="194" class="dg-cap" style="fill:#4a4868;font-size:15px">APPEND ONLY</text>
    <rect x="56" y="238" width="250" height="46" rx="3" fill="#543edc"/><text x="70" y="266" style="font-size:15px;fill:#fff">New message</text>
    <text x="330" y="266" class="dg-cap" style="font-size:15px">CHANGES EVERY TIME</text>
  </g>
</svg>
<div v-click="4" class="mt-10">
  <div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; font-size: 11px; letter-spacing: 0.1em; color: var(--dm-purple)">IN EVERY RESPONSE<br/>NAME VARIES BY PROVIDER</div>
  <div class="mt-2 px-4 py-3 rounded-lg" style="background: var(--dm-surface); font-family: ui-monospace, Menlo, monospace; font-size: 0.95rem">cached_tokens<br/>cache_read_input_tokens</div>
  <div class="mt-4 font-bold" style="color: var(--dm-navy)">Hit rate = cached ÷ total input</div>
</div>
</div>
