---
layout: default
outline: 59
tag: From skills to sandboxes
clicks: 4
---

# Flatmates, an apartment or a <span class="dm-accent">house of its own</span>

<!--
How strong a box do you need? Think of housing.

[click] Running code in the agent's own process is sharing a bed: no isolation at all.

[click] A container is flatmates: own room, shared kitchen, which here is the operating system kernel.

[click] gVisor is an apartment with a doorman: a kernel of its own in between, at some cost in speed and compatibility.

[click] A microVM like Firecracker is a house of its own: every session gets its own kernel. AWS AgentCore, for example, runs each session in its own microVM. Match the house to the risk. And remember build vs buy: managed sandboxes exist, so you probably don't need to run this yourself.
-->

<div class="st4">
  <div v-for="(s, i) in [['In-process', 'Shared bed', 'Runs inside the agent'], ['Container', 'Flatmates', 'Shares the OS core'], ['gVisor', 'Apartment with a doorman', 'Own core in between'], ['MicroVM', 'Own house', 'Own OS core']]" :key="i" class="st4-col" :style="{ left: i * 25 + '%', height: 90 * (i + 1) + 'px', opacity: $clicks > i ? 1 : 0, background: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-authentic)', color: $clicks === i + 1 ? '#fff' : 'var(--dm-premium)' }">
    <div class="font-bold">{{ s[0] }}</div>
    <div class="text-sm mt-1" :style="{ color: $clicks === i + 1 ? 'rgba(255,255,255,0.85)' : 'var(--dm-muted)' }">{{ s[1] }}</div>
    <div class="text-sm" :style="{ color: $clicks === i + 1 ? 'rgba(255,255,255,0.7)' : 'var(--dm-muted)' }">{{ s[2] }}</div>
  </div>
  <div class="st4-base" />
  <div class="st4-arrow" :style="{ opacity: $clicks >= 4 ? 1 : 0 }">Stronger isolation, slower start →</div>
</div>

<style>
.st4 { position: relative; height: 400px; margin-top: 0.5rem }
.st4-col { position: absolute; bottom: 30px; width: 25%; padding: 0.7rem 0.9rem; border-right: 3px solid #fff; transition: all 0.3s; box-sizing: border-box }
.st4-base { position: absolute; left: 0; right: 0; bottom: 28px; border-bottom: 1px solid rgba(8,6,53,0.4) }
.st4-arrow { position: absolute; left: 0; top: 0; font-weight: 700; font-size: 0.9rem; transition: opacity 0.3s }
</style>
