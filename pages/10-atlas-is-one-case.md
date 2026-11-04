---
layout: default
outline: 10
tag: Intro
---

# Atlas only reads, <span class="dm-accent">yours might do more</span>

<!--
Everything today comes from Atlas, because it's real: real numbers, real mistakes. But the lessons aren't about Atlas.

[click] Atlas reads. That's the gentle end.

[click] Some agents act: they issue refunds, send emails, change records.

[click] Some write and run their own code. Each step raises the stakes: a mistake that's embarrassing for an agent that reads is expensive for one that acts. So whenever Atlas can't show a risk, we'll borrow an agent that can.

[click] And one convention: a slide with this pill is what we did in Atlas. Everything else applies to any agent, including yours.
-->

<div class="grid grid-cols-3 gap-8 mt-8 px-8">
  <div v-click class="text-center">
    <div class="i-ph-books-bold text-6xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 text-2xl font-bold">Reads</div>
    <div class="text-sm mt-1" style="color: var(--dm-purple)">Atlas</div>
  </div>
  <div v-click class="text-center">
    <div class="i-ph-receipt-bold text-6xl mx-auto" style="color: var(--dm-muted)" />
    <div class="mt-3 text-2xl font-bold" style="color: var(--dm-muted)">Acts</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">e.g. a refund agent</div>
  </div>
  <div v-click class="text-center">
    <div class="i-ph-terminal-window-bold text-6xl mx-auto" style="color: var(--dm-muted)" />
    <div class="mt-3 text-2xl font-bold" style="color: var(--dm-muted)">Runs code</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">e.g. an analyst agent</div>
  </div>
</div>

<svg v-after class="dg mt-6" viewBox="0 0 860 44" style="width: 90%; margin-left: 5%">
  <defs>
    <marker id="arr-10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <path d="M10 14 H846" class="dg-line" marker-end="url(#arr-10)"/>
  <text x="430" y="38" text-anchor="middle" class="dg-cap">HIGHER STAKES</text>
</svg>

<div v-click class="text-center mt-6">
  <span class="dm-atlas-tag" style="font-size: 0.8rem">IN PRACTICE · ATLAS</span>
  <div class="text-xl mt-4" style="color: var(--dm-muted)">What we did in Atlas. No pill: any agent.</div>
</div>
