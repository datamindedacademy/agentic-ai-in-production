---
layout: default
outline: 32
tag: 'Is it safe? · attackers'
clicks: 4
---

# Remember: <span class="dm-accent">attackers</span>

<!--
Assume the model will be tricked one day, and build so that a tricked agent cannot do damage.

[click] Classic fronts get classic security.

[click] Injection cannot be filtered away, so you design it harmless.

[click] And tools are dependencies, so you treat them like dependencies.

[click] That is two of the three sources of harm. Access is done, attackers are done. What a tricked agent can do depends on how much power you gave it, and that is the last one.
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Assume the model will be tricked one day, and build so that a tricked agent cannot do damage.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Classic fronts, classic security</div><div class="text-sm" style="color: var(--dm-muted)">Slide 28</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Injection: design it harmless</div><div class="text-sm" style="color: var(--dm-muted)">Slide 30</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Tools are dependencies</div><div class="text-sm" style="color: var(--dm-muted)">Slide 31</div></div>
  </div>
</div>
<DmMap v-else uid="32" current="safe" harm="power" />
