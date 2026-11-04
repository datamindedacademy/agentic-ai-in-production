---
layout: default
outline: 19
tag: Access and identity
clicks: 2
---

# A rule in the prompt is a suggestion, a rule in the API is <span class="dm-accent">a law</span>

<!--
[click] "Never refund more than 200 euros" in the system prompt is a suggestion. The model follows it most of the time, and an attacker only needs the other times.

[click] Put the limit in the payments API, where the model can't argue with it. Atlas does the same for its database: a read-only identity that sees four views and nothing else. The prompt can ask for anything. The database just says no.
-->

<div class="grid grid-cols-2 gap-8 mt-28">
  <div v-click>
    <div :class="{ 'dg-dim': $clicks > 1 }">
      <DmCard header="In the prompt" tone="navy" class="dm-muted-card">
        <div class="text-lg italic">"Never refund more than €200."</div>
        <div class="mt-3 text-sm" style="color: var(--dm-muted)">Followed most of the time</div>
      </DmCard>
    </div>
  </div>
  <div v-click>
    <DmCard header="In the API" tone="navy">
      <div class="text-lg">Payments API holds refunds over €200 for approval</div>
      <div class="mt-3 text-sm" style="color: var(--dm-muted)">Enforced on every call</div>
    </DmCard>
  </div>
</div>

<style>
.dm-muted-card :deep(.dm-card-head) { background: var(--dm-muted); }
</style>
