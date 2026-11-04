---
layout: default
outline: 5
tag: Intro
---

# Agentic AI is <span class="dm-accent">80% engineering</span>

<!--
Here's what nobody tells you after a good demo. The model, the part that worked on your laptop, is the tip of the iceberg. About 80% of the work is engineering around it, and it all sits under the waterline.

[click] Can it handle thousands of users at once?

[click] Can it keep each user to what they're allowed to see, and keep attackers out?

[click] What does it cost when everyone uses it?

[click] What is it allowed to do, and where does its code run? None of it is fancy. All of it is required. Let me show you on a real one.
-->

<svg class="dg" viewBox="0 0 860 425" style="width: 90%; margin: 0 auto; display: block">
  <defs>
    <linearGradient id="sea-05" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#543edc" stop-opacity="0.14"/>
      <stop offset="1" stop-color="#543edc" stop-opacity="0.03"/>
    </linearGradient>
    <linearGradient id="fade-05" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.2" stop-color="#fff" stop-opacity="1"/><stop offset="0.8" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <mask id="m-05" maskUnits="userSpaceOnUse" x="110" y="160" width="640" height="265"><rect x="110" y="160" width="640" height="265" fill="url(#fade-05)"/></mask>
  </defs>
  <image href="/iceberg-tip.png" x="190" y="0" width="480" height="188"/>
  <rect x="110" y="163" width="640" height="262" fill="url(#sea-05)" mask="url(#m-05)"/>
  <path d="M322 165 C 250 215, 190 250, 195 310 C 200 375, 330 418, 430 420 C 530 418, 660 375, 665 310 C 670 250, 610 215, 538 165 Z" fill="#543edc" fill-opacity="0.07"/>
  <template v-for="(l, i) in [['SCALABILITY', 'thousands of users at once'], ['SECURITY AND ACCESS', 'who sees what, who attacks'], ['COST', 'when everyone uses it'], ['CONTAINMENT', 'what it may do, where code runs']]" :key="i">
    <g v-click>
      <g :style="{ opacity: $clicks > i + 1 ? 0.45 : 1, transition: 'opacity 0.3s' }">
        <text x="430" :y="222 + i * 47" text-anchor="middle" class="dg-cap" :style="{ fontSize: '18px', fontWeight: 700, fill: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-navy)' }">{{ l[0] }}</text>
        <text x="430" :y="240 + i * 47" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">{{ l[1] }}</text>
      </g>
    </g>
  </template>
</svg>
