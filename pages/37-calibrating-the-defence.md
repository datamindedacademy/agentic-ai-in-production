---
layout: default
outline: 37
tag: 'Is it safe? · attackers and power'
clicks: 4
---

# How much defence?

<!--
A garden shed gets a padlock, a bank gets a vault. That is a lot of controls. Do you need all of them, on every agent? No. Back to the trade-off we started this part with: more defence, a more constrained agent. Every control costs some freedom, some speed or some build time. So you set a dial.

[click] At one end, an agent that reads the public handbook. A gate and a rate limit, and you're done.

[click] In the middle, internal documents with access levels: our agent today. Add per-user access, and limits in the API as soon as it acts.

[click] At the other end, salary or customer data, with an agent that acts or runs code. Everything you've seen: approval for the risky actions, a sandbox for the code, and injection made harmless.

[click] What sets the dial? The most sensitive data the agent can reach, not the average, and how much it can change. Too little defence and it leaks. Too much and nobody uses the agent.
-->

<p class="mt-2 mb-0" style="font-size: 1.2rem; color: var(--dm-muted)">Do you need all of them, on every agent?</p>

<div class="mt-8" style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.14em; color: var(--dm-purple)">HOW SENSITIVE IS THE DATA?</div>

<div class="grid grid-cols-3 gap-4 mt-3 text-center">
  <div v-for="(s, i) in ['Public handbook', 'Internal documents', 'Salary and customer data']" :key="i" :style="{ opacity: $clicks > i ? 1 : 0, transition: 'opacity 0.3s' }">
    <div class="cap38">{{ i === 1 ? 'OUR AGENT TODAY' : '' }}</div>
    <div class="font-bold" style="font-size: 1.3rem">{{ s }}</div>
  </div>
</div>

<div class="relative mt-4" style="height: 1.8rem">
  <div class="absolute" style="left: 0; right: 0; top: 0.35rem; height: 1.1rem; border-radius: 0.55rem; background: linear-gradient(90deg, var(--dm-surface), var(--dm-navy)); box-shadow: inset 0 0 0 1px rgba(8,6,53,0.15)" />
  <div v-if="$clicks >= 1" class="absolute" :style="{ top: 0, left: 'calc(' + [16.7, 50, 83.3][Math.min($clicks, 3) - 1] + '% - 0.9rem)', width: '1.8rem', height: '1.8rem', borderRadius: '50%', background: 'var(--dm-purple)', border: '3px solid #fff', boxShadow: '0 1px 4px rgba(8,6,53,0.4)', transition: 'left 0.4s' }" />
</div>

<div class="grid grid-cols-3 gap-4 mt-4 text-center">
  <div v-for="(c, i) in ['Gate · rate limit', '+ per-user access · limits in the API', '+ approval · sandbox · injection made harmless']" :key="i" :style="{ opacity: $clicks > i ? 1 : 0, transition: 'opacity 0.3s' }" style="font-size: 1rem; color: var(--dm-navy); padding: 0 0.5rem">{{ c }}</div>
</div>

<p class="font-bold text-center" :style="{ opacity: $clicks >= 4 ? 1 : 0, transition: 'opacity 0.3s' }" style="font-size: 1.45rem; color: var(--dm-navy); margin-top: 3rem">Set it by the most sensitive data it can reach, and what it can change.</p>

<style>
.cap38 { font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.14em; color: var(--dm-purple); min-height: 1rem; }
</style>
