---
layout: default
outline: 33
tag: 'Is it safe? · power'
clicks: 2
---

# How much power an agent gets

<!--
Last source of harm: the power we give the agent. We start with something that really happened. Remember the coding agent that wiped a production database in July 2025? It was allowed to, so it did.

[click] To be useful, an agent needs powers. Our three have one each: the knowledge agent queries the data, the refund agent moves money, the analyst agent runs code. Some powers are harmless, some are not.

[click] And we have just seen that an agent can be wrong, or tricked. So the question of this part is: how much power, and what holds it? That is the same as asking: how strong a box does it need? The next slide shows how the box grows with the freedom.
-->

<div class="mx-auto mt-8 px-8 py-5" :class="$clicks >= 1 ? 'dg-dim' : ''" style="width: 70%; background: #fff; border: 1px solid var(--dm-gray); border-top: 5px solid var(--dm-navy); transition: opacity 0.3s">
  <div class="flex justify-between items-center">
    <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-muted)">July 2025</div>
    <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.14em; color: var(--dm-navy); border: 1px solid var(--dm-navy); border-radius: 999px; padding: 0.15rem 0.6rem">HAPPENED</div>
  </div>
  <div class="font-bold mt-2" style="font-family: 'El Messiri', serif; font-size: 2.1rem; line-height: 1.25; color: var(--dm-navy)">A coding agent deleted a production database</div>
</div>

<div v-if="$clicks >= 1" class="grid grid-cols-3 gap-4 mt-8">
  <div class="px-5 py-5 rounded-lg flex items-center gap-3" style="background: var(--dm-surface)"><div class="i-ph-books-bold text-3xl" style="color: var(--dm-purple)" /><div class="font-bold" style="font-size: 1.25rem">Query the data</div></div>
  <div class="px-5 py-5 rounded-lg flex items-center gap-3" style="background: var(--dm-surface)"><div class="i-ph-receipt-bold text-3xl" style="color: var(--dm-purple)" /><div class="font-bold" style="font-size: 1.25rem">Refund money</div></div>
  <div class="px-5 py-5 rounded-lg flex items-center gap-3" style="background: var(--dm-surface)"><div class="i-ph-terminal-window-bold text-3xl" style="color: var(--dm-purple)" /><div class="font-bold" style="font-size: 1.25rem">Run code</div></div>
</div>

<div v-if="$clicks >= 2" class="mt-8 text-center font-bold" style="font-size: 2.2rem; color: var(--dm-purple)">What if it is wrong, or tricked?</div>
