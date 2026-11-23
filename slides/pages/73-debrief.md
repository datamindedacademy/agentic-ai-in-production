---
layout: default
outline: 73
tag: 'Lab'
clicks: 2
---

# Debrief: your bill

<!--
Twenty minutes. Where did your bill end up, and does it still count? Which three changes did you keep?

[click] One way to end up is about $93 a month, three quarters down, with 133 of 135 right.

[click] Now the more useful question: which change did not pay? What did you expect, what did you measure, and why do you think it went that way? Mine: thinking off on the customer agent. It hardly thinks, so it saved about $4 a month, and two allergen answers of 15 went wrong.
-->

<div class="grid items-center gap-8 mt-2" style="grid-template-columns: 520px 1fr">
  <svg class="dg" viewBox="0 0 520 330">
    <line x1="0" y1="290" x2="520" y2="290" class="dg-line"/>
    <g v-for="(b, i) in [
        { l: 'Start', v: 390, c: 'var(--dm-navy)' },
        { l: 'After the desk', v: 274, c: 'var(--dm-navy)' },
        { l: 'Yours', v: null },
        { l: 'One solution', v: 93, c: 'var(--dm-purple)', click: 1 },
      ]" :key="i" :transform="`translate(${20 + i * 128} 0)`" :style="{ opacity: !b.click || $clicks >= b.click ? 1 : 0, transition: 'opacity 0.3s' }">
      <rect v-if="b.v" x="0" :y="290 - b.v * 0.64" width="88" :height="b.v * 0.64" rx="4" :style="{ fill: b.c }"/>
      <rect v-else x="0" y="40" width="88" height="250" rx="4" style="fill:none;stroke:var(--dm-purple);stroke-width:2;stroke-dasharray:6 4"/>
      <text x="44" :y="b.v ? 280 - b.v * 0.64 : 30" text-anchor="middle" :style="{ fontSize: '20px', fontWeight: 700, fill: b.c || 'var(--dm-purple)' }">{{ b.v ? '$' + b.v : '$ ?' }}</text>
      <text x="44" y="314" text-anchor="middle" style="font-size:14px">{{ b.l }}</text>
    </g>
  </svg>
  <div v-click="2" class="lab-ask" style="margin-top: 0; font-size: 1.7rem; line-height: 1.3">Which change did not pay, and why?</div>
</div>
