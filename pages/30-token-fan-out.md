---
layout: default
outline: 30
tag: Scale and cost
---

# Every turn re-reads <span class="dm-accent">the whole conversation</span>

<!--
Calls multiply, and so do tokens. Imagine reading a book where, every time you turn a page, you start again from page one. That's the agent loop.

[click] Turn 1 sends the instructions and the tool descriptions.

[click] Turn 2 sends all of that again, plus what turn 1 found.

[click] By turn 8 it carries everything from turns 1 to 7.

[click] Do this sum before launch: tokens per turn, times turns, times questions per user per day. That number is your budget conversation.
-->

<svg class="dg" viewBox="0 0 860 345" style="margin: 0.2rem auto 0; width: 74%">
  <g v-click>
    <text x="20" y="14" class="dg-cap">LLM TOKENS SENT ON EACH TURN</text>
    <path d="M20 300 H540" class="dg-line"/>
    <text x="20" y="338" class="dg-cap">TURN OF THE AGENT LOOP</text>
    <text x="53" y="316" text-anchor="middle" class="dg-note" style="font-size:14px">1</text>
    <rect x="30" y="260" width="46" height="40" style="fill:var(--dm-navy)"/>
    <rect x="600" y="262" width="14" height="14" style="fill:var(--dm-navy)"/>
    <text x="624" y="274" style="font-size:14px">Instructions + tools</text>
    <text x="624" y="290" class="dg-note" style="font-size:14px">constant</text>
  </g>
  <g v-click>
    <text x="115" y="316" text-anchor="middle" class="dg-note" style="font-size:14px">2</text>
    <rect x="92" y="260" width="46" height="40" style="fill:var(--dm-navy)"/>
    <rect x="92" y="232" width="46" height="28" class="dg-block"/>
    <rect x="600" y="212" width="14" height="14" class="dg-block"/>
    <text x="624" y="224" style="font-size:14px">New result</text>
  </g>
  <g v-click>
    <g v-for="i in [3, 4, 5, 6, 7, 8]" :key="i">
      <text :x="53 + (i - 1) * 62" y="316" text-anchor="middle" class="dg-note" style="font-size:14px">{{ i }}</text>
      <rect :x="30 + (i - 1) * 62" y="260" width="46" height="40" style="fill:var(--dm-navy)"/>
      <rect :x="30 + (i - 1) * 62" :y="260 - (i - 2) * 28" width="46" :height="(i - 2) * 28" class="dg-block-soft"/>
      <rect :x="30 + (i - 1) * 62" :y="260 - (i - 1) * 28" width="46" height="28" class="dg-block"/>
    </g>
    <rect x="600" y="162" width="14" height="14" class="dg-block-soft"/>
    <text x="624" y="174" style="font-size:14px">History</text>
    <text x="624" y="190" class="dg-note" style="font-size:14px">growing</text>
    <text x="508" y="34" text-anchor="end" class="dg-cap">TURN 8</text>
    <text x="508" y="54" text-anchor="end" style="font-size:14px;font-weight:700">carries turns 1 to 7</text>
  </g>
</svg>

<div v-click class="text-center text-lg" style="margin-top: 0.4rem">
<span v-mark.underline.purple="4">tokens per turn × turns × questions per day</span>
</div>
