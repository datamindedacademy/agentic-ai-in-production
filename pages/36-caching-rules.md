---
layout: default
outline: 36
tag: Scale and cost
---

# Keep the front of the prompt <span class="dm-accent">boring</span>

<!--
Four habits make the cache work. Think of a recipe card you reuse: the fixed part goes on top, the changing part at the bottom.

[click] Put what never changes first: instructions, tool descriptions.

[click] Never put anything that changes at the top: no clock, no request ID, no user name before the instructions.

[click] Only ever add to the conversation, never rewrite earlier turns, and don't reorder or remove tools.

[click] Then check it works: every response tells you how many input tokens came from the cache. If that number is zero, you're paying full price and nobody told you. Providers have a minimum too, from 512 to 4,096 tokens depending on model, below which nothing is cached and there's no error.
-->

<svg class="dg" viewBox="0 0 860 390" style="margin: 0.2rem auto 0; width: 96%">
  <g :style="{ opacity: $clicks < 1 ? 1 : 0, transition: 'opacity 0.3s' }">
    <g class="dg-ghost"><rect x="250" y="62" width="310" height="244" rx="4"/></g>
    <text x="232" y="92" text-anchor="end" class="dg-cap" style="font-size:13px">FIXED PART ON TOP</text>
    <text x="232" y="290" text-anchor="end" class="dg-cap" style="font-size:13px">CHANGING PART AT THE BOTTOM</text>
  </g>
  <g v-click>
    <g class="dg-solid">
      <rect x="250" y="62" width="310" height="54" rx="3"/>
      <rect x="250" y="120" width="310" height="54" rx="3"/>
      <text x="272" y="96" style="font-size:20px;font-weight:700">Instructions</text>
      <text x="272" y="154" style="font-size:20px;font-weight:700">Tool descriptions</text>
    </g>
    <path d="M240 62 V174" class="dg-line"/>
    <text x="228" y="124" text-anchor="end" class="dg-cap" style="font-size:13px">NEVER CHANGES</text>
  </g>
  <g v-click>
    <g class="dg-danger"><g class="dg-node"><rect x="310" y="8" width="190" height="40" rx="20"/></g></g>
    <text x="418" y="34" text-anchor="middle" style="font-size:18px;font-weight:700">timestamp</text>
    <path d="M330 18 L346 38 M346 18 L330 38" style="stroke:var(--dm-coral);stroke-width:3;fill:none"/>
  </g>
  <g v-click>
    <g class="dg-node"><rect x="250" y="178" width="310" height="70" rx="3" style="fill:var(--dm-surface);stroke:var(--dm-muted)"/></g>
    <text x="272" y="220" style="font-size:20px;font-weight:700">History</text>
    <text x="228" y="218" text-anchor="end" class="dg-cap" style="font-size:13px">APPEND ONLY</text>
    <rect x="250" y="252" width="310" height="54" rx="3" style="fill:var(--dm-purple)"/>
    <text x="272" y="286" style="font-size:20px;font-weight:700;fill:#fff">New message</text>
    <text x="228" y="284" text-anchor="end" class="dg-cap" style="font-size:13px">CHANGES EVERY TIME</text>
  </g>
  <g v-click>
    <g class="dg-node"><rect x="590" y="110" width="262" height="146" rx="4"/></g>
    <text x="608" y="148" style="font-size:18px">Every response reports</text>
    <text x="608" y="172" style="font-size:18px">the cached input tokens</text>
    <text x="608" y="212" style="font-size:19px;font-weight:700">Hit rate =</text>
    <text x="608" y="236" style="font-size:19px;font-weight:700">cached ÷ total input</text>
  </g>
</svg>
