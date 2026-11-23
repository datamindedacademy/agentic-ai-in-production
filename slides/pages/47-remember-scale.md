---
layout: default
outline: 47
tag: 'Will it scale?'
clicks: 3
---

# Remember: <span class="dm-accent">scale</span>

<!--
Set the target first, then open the tap on the whole path, and fix the first thing that breaks.

[click] Set the target first: how many at once, how fast is good enough.

[click] Open the tap on the whole path: the fake model finds your own limit, the real model finds your quota.

[click] Fix the first thing that breaks and run it again. For us that was the database, then the tool protocol. That is what you do in the lab. And now, say it holds. What does holding cost?
-->

<div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
<p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Set the target first, then open the tap on the whole path, and fix the first thing that breaks.</p>
<div class="grid grid-cols-3 gap-4 mt-10 items-stretch">
  <div v-click class="h-full"><div :class="$clicks > 1 ? 'dg-dim' : ''" class="h-full px-5 py-6 rounded-lg font-bold" style="background: var(--dm-surface); font-size: 1.25rem; transition: opacity 0.3s"><div class="i-ph-target-bold" style="font-size: 2.5rem; color: var(--dm-purple); margin-bottom: 0.6rem" />Target first</div></div>
  <div v-click class="h-full"><div :class="$clicks > 2 ? 'dg-dim' : ''" class="h-full px-5 py-6 rounded-lg font-bold" style="background: var(--dm-surface); font-size: 1.25rem; transition: opacity 0.3s"><div class="i-ph-path-bold" style="font-size: 2.5rem; color: var(--dm-purple); margin-bottom: 0.6rem" />Whole path: fake model, then real</div></div>
  <div v-click class="h-full"><div class="h-full px-5 py-6 rounded-lg font-bold" style="background: var(--dm-surface); font-size: 1.25rem; transition: opacity 0.3s"><div class="i-ph-arrows-clockwise-bold" style="font-size: 2.5rem; color: var(--dm-purple); margin-bottom: 0.6rem" />Fix, run again</div></div>
</div>
