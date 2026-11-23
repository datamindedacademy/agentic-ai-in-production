---
layout: default
outline: 27
tag: 'Is it safe? · access'
clicks: 4
---

# Remember: <span class="dm-accent">access</span>

<!--
Remember access. Identity travels with every call, the systems around the agent check it, and the agent never decides.

[click] Who is calling: a token on every call.

[click] What they may see: the policy engine decides.

[click] What the agent may do: limits in the API, and a human for the big ones.

[click] That was the insiders: our own users, using the agent as intended. Back to the map: insiders are done. Next, the outsiders, and the power they could borrow.
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Identity travels with every call, the systems around the agent check it, and the agent never decides.</p>
  <div class="grid grid-cols-3 gap-4" style="margin-top: 4rem">
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface); min-height: 6.5rem"><div class="font-bold">Who is calling</div><div style="color: var(--dm-muted)">→ a token on every call</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface); min-height: 6.5rem"><div class="font-bold">What they may see</div><div style="color: var(--dm-muted)">→ the policy engine decides</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface); min-height: 6.5rem"><div class="font-bold">What the agent may do</div><div style="color: var(--dm-muted)">→ limits in the API, a human for the risky ones</div></div>
  </div>
</div>
<DmAnchor v-else uid="31" compact current="safe" :harm="2" insidersDone style="width: 100%; margin-top: 4rem" />
