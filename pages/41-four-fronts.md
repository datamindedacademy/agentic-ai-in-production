---
layout: default
outline: 41
tag: Security
---

# You need to protect more than one <span class="dm-accent">front</span>

<!--
Think of a castle.

[click] Make it hard to find from the public internet.

[click] Stop bad actors at the gate.

[click] Make it hard to overwhelm.

[click] And make the LLM hard to trick. The first three are classic web security; reuse what your organisation already does. The fourth is new, and it's where we spend most of this section.
-->

<div class="relative mx-auto mt-2" style="width: 900px; height: 342px">
  <div style="position: absolute; left: 312px; top: 0; width: 276px; height: 342px; overflow: hidden; border-radius: 6px">
    <img src="../source-material/slides/s-28.png" alt="" style="max-width: none; width: 950px; margin-left: -337px; margin-top: -133px">
  </div>
  <div v-click class="flex items-center gap-2 text-lg font-bold" style="position: absolute; left: 0; top: 20px; width: 312px">
    <div :class="$clicks > 1 ? 'dg-dim' : ''" class="text-right flex-1">Hard to find from the <span class="dm-accent">public internet</span></div>
    <div style="width: 40px; height: 2px; background: var(--dm-muted)" />
  </div>
  <div v-click class="flex items-center gap-2 text-lg font-bold" style="position: absolute; left: 0; top: 270px; width: 312px">
    <div :class="$clicks > 2 ? 'dg-dim' : ''" class="text-right flex-1">Bad actors <span class="dm-accent">stopped at the gate</span></div>
    <div style="width: 40px; height: 2px; background: var(--dm-muted)" />
  </div>
  <div v-click class="flex items-center gap-2 text-lg font-bold" style="position: absolute; left: 588px; top: 110px; width: 312px">
    <div style="width: 40px; height: 2px; background: var(--dm-muted)" />
    <div :class="$clicks > 3 ? 'dg-dim' : ''" class="flex-1">Hard to <span class="dm-accent">overwhelm</span></div>
  </div>
  <div v-click class="flex items-center gap-2 text-lg font-bold" style="position: absolute; left: 588px; top: 220px; width: 312px">
    <div style="width: 40px; height: 2px; background: var(--dm-muted)" />
    <div class="dm-accent flex-1">LLM hard to trick</div>
  </div>
</div>
