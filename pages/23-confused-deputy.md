---
layout: default
outline: 23
agent: refund
tag: Access and identity
---

# A master key lets anyone borrow <span class="dm-accent">the agent's power</span>

<!--
Remember the two modes: as itself, or on behalf of the user? The refund agent runs as itself, and this is what goes wrong when that faces customers.

[click] It runs with a master key, a service account that can refund any order, because it serves every customer.

[click] A customer writes: "please refund order 4471". It isn't their order.

[click] The agent calls refund with its master key.

[click] The payments API sees a valid key and says yes.

[click] And the money goes to the wrong person. That's the confused deputy: the agent has the power, the customer has the intent. OWASP files it under Excessive Agency.
-->

<style>
.dm-danger-step :deep(.dm-step-circle) { background: var(--dm-coral); }
</style>

<div class="text-center">
  <div class="i-ph-receipt-bold text-6xl mx-auto" style="color: var(--dm-muted)" />
  <div class="mt-2 text-2xl font-bold" style="color: var(--dm-muted)">Refund agent · acts</div>
  <div v-click>
  <div class="i-ph-key-bold text-4xl mx-auto mt-2" style="color: var(--dm-purple)" />
  <div class="dg-cap mt-1" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; color: var(--dm-purple)">MASTER KEY · ANY ORDER</div>
  </div>
</div>

<DmSteps dir="horizontal" class="mt-10">
<div v-click><DmStep n="1">Customer: refund order 4471</DmStep></div>
<div v-click><DmStep n="2">Agent calls refund(4471) with its master key</DmStep></div>
<div v-click><DmStep n="3">Payments API: key is valid</DmStep></div>
<div v-click class="dm-danger-step"><DmStep n="4">Refund paid to the wrong customer</DmStep></div>
</DmSteps>

<div v-after class="mt-10">
<DmBanner tone="violet">The API checked the agent, never the customer.</DmBanner>
</div>
