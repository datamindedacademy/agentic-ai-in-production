---
layout: default
outline: 15
tag: Access and identity
clicks: 2
---

# Does the agent act as <span class="dm-accent">you</span>, or as itself?

<!--
First foundation decision.

[click] Either the agent has its own identity and its own permissions, like the cleaning crew with a master key. Fine for a nightly digest of all support tickets: no user is present, and the job must read every ticket.

[click] Or it acts on behalf of the person asking, like an assistant carrying your badge: it can only open the doors you can open. Atlas works this way, otherwise every researcher would see everything Atlas can see. Identity providers now support this explicitly: Microsoft Entra Agent ID, for example, distinguishes acting on behalf of a user from acting autonomously.
-->

<div class="grid grid-cols-2 gap-16 mt-24 px-10">
  <div v-click>
    <div class="text-center" :class="{ 'dg-dim': $clicks > 1 }">
      <div class="i-ph-key-bold mx-auto" style="color: var(--dm-purple); font-size: 6rem" />
      <div class="mt-5 text-4xl font-bold">As itself</div>
      <div class="mt-3 text-xl" style="color: var(--dm-muted)">The agent's own permissions</div>
      <div class="mt-8" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; color: var(--dm-purple)"><div>EXAMPLE</div><div class="mt-1">CALL AN API WITH THE AGENT'S ACCESS</div></div>
    </div>
  </div>
  <div v-click>
    <div class="text-center">
      <div class="i-ph-identification-badge-bold mx-auto" style="color: var(--dm-purple); font-size: 6rem" />
      <div class="mt-5 text-4xl font-bold">On behalf of a user</div>
      <div class="mt-3 text-xl" style="color: var(--dm-muted)">Only what the user may do</div>
      <div class="mt-8" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; color: var(--dm-purple)"><div>EXAMPLE</div><div class="mt-1">SEARCH WITH A RESEARCHER'S ACCESS</div></div>
    </div>
  </div>
</div>
