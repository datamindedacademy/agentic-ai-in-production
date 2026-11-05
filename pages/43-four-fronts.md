---
layout: default
outline: 43
tag: Security
---

# You need to protect more than one <span class="dm-accent">front</span>

<!--
Think of a castle: rings of walls around the thing you protect.

[click] The outer ring: make it hard to find from the public internet.

[click] Next: stop bad actors at the gate.

[click] Then: make it hard to overwhelm.

[click] And at the centre: make the LLM hard to trick. The first three are classic web security; reuse what your organisation already does. The fourth is new, and it's where we spend most of this section.
-->

<svg class="dg mt-2" viewBox="0 0 900 350">
  <g v-click>
    <g :class="$clicks > 3 ? 'dg-dim' : ''">
      <path d="M473.5 104.3 A160 160 0 0 1 484.7 134.3 M488.6 153.9 A160 160 0 0 1 489.6 186.1 M487.0 205.9 A160 160 0 1 1 459.0 80.4 " fill="none" stroke="#080635" stroke-width="14"/>
      <path d="M416 40 H558" class="dg-line"/>
      <text x="570" y="36" style="font-size:20px;font-weight:700">Hard to find from the</text>
      <text x="570" y="58" style="font-size:20px;font-weight:700">public internet</text>
    </g>
  </g>
  <g v-click>
    <g :class="$clicks > 3 ? 'dg-dim' : ''">
      <path d="M413.5 103.3 A110 110 0 0 1 432.3 134.5 M437.9 153.7 A110 110 0 0 1 439.4 186.1 M435.6 205.7 A110 110 0 1 1 389.4 82.4 " fill="none" stroke="#080635" stroke-width="14"/>
      <path d="M388 92 H558" class="dg-line"/>
      <text x="570" y="98" style="font-size:20px;font-weight:700">Bad actors stopped at the gate</text>
    </g>
  </g>
  <g v-click>
    <g :class="$clicks > 3 ? 'dg-dim' : ''">
      <path d="M393.1 205.3 A70 70 0 1 1 399.1 186.3 " fill="none" stroke="#080635" stroke-width="14"/>
      <path d="M393 144 H558" class="dg-line"/>
      <text x="570" y="150" style="font-size:20px;font-weight:700">Hard to overwhelm</text>
    </g>
  </g>
  <g v-click>
    <circle cx="330" cy="175" r="34" style="fill: var(--dm-purple)"/>
    <path d="M357 196 H558" class="dg-line"/>
    <text x="570" y="202" style="font-size:20px;font-weight:700;fill: var(--dm-purple)">LLM hard to trick</text>
  </g>
</svg>
