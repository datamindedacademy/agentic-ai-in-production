---
layout: default
outline: 56
tag: From skills to sandboxes
clicks: 3
atlas: true
---

# Let it write SQL, then <span class="dm-accent">lock the door three times</span>

<!--
Tools are rigid. Sometimes you want the agent to ask questions nobody foresaw, and SQL is perfect for that. You just don't want it loose in your database. In Atlas the agent writes SQL freely, and three locks sit outside the model:

[click] a read-only identity,

[click] its own schema, with four views and nothing else,

[click] and a parser that accepts only a single SELECT. When a query bounces, the error comes back with a hint and the agent fixes it. Doing this well is the Talk to your data module; the principle is what matters here.
-->

<div class="grid grid-cols-3 gap-6 mt-24">
  <div v-for="(l, i) in [
      { cap: 'LOCK 01 · WHO', title: 'Read-only identity', sub: 'Can read, never write' },
      { cap: 'LOCK 02 · WHAT', title: 'Views only', sub: 'One schema, four views, nothing else' },
      { cap: 'LOCK 03 · HOW', title: 'Only a single SELECT', sub: 'Anything else is rejected' },
    ]" :key="i" :style="{ opacity: $clicks > i ? 1 : 0, transition: 'opacity 0.3s' }"
    style="border-top: 4px solid var(--dm-navy); background: var(--dm-surface); padding: 1.1rem 1.2rem 1.6rem">
    <div class="dm-eyebrow" style="font-family: ui-monospace, Menlo, monospace; font-size: 11px">{{ l.cap }}</div>
    <div class="font-bold mt-3" style="font-size: 1.35rem; line-height: 1.2; min-height: 3.3rem">{{ l.title }}</div>
    <div class="mt-2 text-sm" style="color: var(--dm-navy); font-size: 1.05rem">{{ l.sub }}</div>
  </div>
</div>

<div class="text-sm mt-8" style="color: var(--dm-muted)" :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }">Details: Talk to your data</div>
