---
layout: default
outline: 22
tag: Access and identity
agent: refund
---

# When the agent can act, a mistake costs money

<!--
Everything so far was Atlas, and Atlas only reads: the worst it can do is show the wrong document to the wrong person. Some risks only appear when an agent can do things. So for the rest of this section we borrow the second agent from the start. [click] The refund agent works for customer support. It reads a customer's message, [click] looks up the order, [click] and pays the refund through a payments API. [click] When Atlas gets it wrong, someone sees a document they shouldn't. When the refund agent gets it wrong, the money is gone. That's why it's here. The question stays the same, who is allowed to do what, but now it covers actions as well as reading. The next four slides are what changes when an agent can act.
-->

<div class="flex items-center gap-10 mt-8 px-4">
  <div class="shrink-0 text-center" style="width: 190px">
    <div class="i-ph-receipt-bold text-7xl mx-auto" style="color: var(--dm-muted)" />
    <div class="mt-3 text-2xl font-bold" style="color: var(--dm-muted)">Refund agent</div>
    <div class="dg-cap mt-1" style="font-family: ui-monospace, Menlo, monospace; letter-spacing: 0.14em; font-size: 15px; color: var(--dm-purple)">ACTS</div>
  </div>
  <div class="flex items-stretch gap-4 flex-1 text-xl">
    <div v-click class="flex items-stretch gap-4 flex-1"><div class="i-ph-arrow-right-bold text-2xl shrink-0 self-center" style="visibility:hidden" /><div class="rounded py-4 px-4 text-center flex-1 flex flex-col justify-center" style="background: var(--dm-gray)"><div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; letter-spacing: 0.14em; font-size: 12px; color: var(--dm-muted)">IN</div>Customer message</div></div>
    <div v-click class="flex items-stretch gap-4 flex-1"><div class="i-ph-arrow-right-bold text-2xl shrink-0 self-center" style="color: var(--dm-navy)" /><div class="rounded py-4 px-4 text-center flex-1 flex flex-col justify-center" style="background: var(--dm-gray)">Look up order</div></div>
    <div v-click class="flex items-stretch gap-4 flex-1"><div class="i-ph-arrow-right-bold text-2xl shrink-0 self-center" style="color: var(--dm-navy)" /><div class="rounded py-4 px-4 text-center flex-1 flex flex-col justify-center" style="background: var(--dm-gray)">Pay refund<br><span class="text-base" style="color: var(--dm-muted)">Payments API</span></div></div>
  </div>
</div>

<div v-click class="mt-14 px-6 text-2xl space-y-4">
  <div class="text-base" style="color: var(--dm-muted)">Atlas wrong → the wrong document shown</div>
  <div style="color: var(--dm-coral); font-weight: 700">Refund agent wrong → the money is gone</div>
</div>
