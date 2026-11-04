---
layout: default
outline: 16
tag: Access and identity
---

# A master key lets anyone borrow <span class="dm-accent">the agent's power</span>

<!--
Atlas only reads. Remember the second tile, the agents that act? This is where they get interesting.

[click] Meet the refund agent: it reads customer messages, looks up orders and issues refunds. It runs with a master key, a service account that can refund any order, because it serves every customer.

[click] A customer writes: "please refund order 4471". It isn't their order.

[click] The agent calls refund with its master key.

[click] The payments API sees a valid key and says yes.

[click] And the money goes to the wrong person. That's the confused deputy: the agent has the power, the customer has the intent. OWASP files it under Excessive Agency.
-->

<style>
.dm-danger-step :deep(.dm-step-circle) { background: var(--dm-coral); }
</style>

<div v-click class="text-center">
  <div class="i-ph-receipt-bold text-6xl mx-auto" style="color: var(--dm-muted)" />
  <div class="mt-2 text-2xl font-bold" style="color: var(--dm-muted)">Refund agent</div>
  <div class="i-ph-key-bold text-4xl mx-auto mt-2" style="color: var(--dm-purple)" />
</div>

<DmSteps dir="horizontal" class="mt-10">
<div v-click><DmStep n="1">Refund order 4471</DmStep></div>
<div v-click><DmStep n="2">Calls refund(4471)</DmStep></div>
<div v-click><DmStep n="3">Valid key</DmStep></div>
<div v-click class="dm-danger-step"><DmStep n="4">Paid to the wrong person</DmStep></div>
</DmSteps>

<div v-after class="mt-10">
<DmBanner tone="violet">The API never checked the customer.</DmBanner>
</div>
