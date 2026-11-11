---
layout: default
outline: 40
tag: 'Will it scale?'
clicks: 2
---

# Will it <span class="dm-accent">scale?</span>

<!--
Is it safe? That one is answered. The second question of make it good: will it scale? What are we trying to do here?

[click] The goal: know how many users the agent holds, at a speed they accept, before they show up. Not after the launch email.

[click] And the trade-off. More capacity costs more: more servers, a higher quota with the model provider. So you size it for the load you expect, test that, and know where it breaks, instead of paying for every possible peak. Like a restaurant: you staff for a busy Saturday, not for a wedding that might book one day. We leave the number of users open on purpose: the next slide shows how to fill it in.
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><DmAnchor uid="45" compact current="scale" /></div>
<div v-click style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Know how many users it holds, at a speed they accept, before they show up.</p>
</div>
<div v-click style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">More capacity, a bigger bill: size it for the load you expect.</p>
</div>
