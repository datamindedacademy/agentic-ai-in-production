---
layout: default
outline: 76
tag: 'Backup'
clicks: 4
---

# Sandbox isolation <span class="dm-accent">levels</span>

<!--
How strong does a sandbox need to be? Think of housing: what do you share with your neighbours?

[click] Running code in the agent's own process is sharing a bed: no isolation at all.

[click] A container is flatmates: own room, shared kitchen, which here is the operating system kernel.

[click] A user-space kernel is an apartment with a doorman: the code talks to a stand-in kernel, and only the doorman talks to the real one. Safer, a bit slower, and not every program runs.

[click] A microVM is a house of its own: every session gets its own kernel. Match the house to the risk. And remember build versus buy: managed sandboxes exist, so you probably do not need to run this yourself.
-->

<div class="st4">
  <div v-for="(s, i) in [['In-process', 'Shared bed', 'everything', 'i-ph-bed-bold'], ['Container', 'Flatmates', 'the host kernel', 'i-ph-users-three-bold'], ['User-space kernel', 'Apartment with a doorman', 'a narrow door to the kernel', 'i-ph-building-apartment-bold'], ['MicroVM', 'Own house', 'only the hardware', 'i-ph-house-bold']]" :key="i" class="st4-col" :style="{ left: i * 25 + '%', height: 140 + 56 * i + 'px', opacity: $clicks > i ? 1 : 0, background: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-authentic)', color: $clicks === i + 1 ? '#fff' : 'var(--dm-premium)' }">
    <div :class="s[3]" class="st4-icon" />
    <div class="font-bold">{{ s[0] }}</div>
    <div class="st4-sub" :style="{ color: $clicks === i + 1 ? 'rgba(255,255,255,0.85)' : 'var(--dm-muted)' }">{{ s[1] }}</div>
    <div class="st4-sub mt-2">Shares: {{ s[2] }}</div>
  </div>
  <div class="st4-base" />
  <div class="st4-axis" :style="{ opacity: $clicks >= 4 ? 1 : 0 }">
    <div class="st4-arrow">Stronger isolation, slower start</div>
    <div class="st4-line" />
  </div>
</div>

<style>
.st4 { position: relative; height: 360px; margin-top: 0.5rem }
.st4-col { position: absolute; bottom: 52px; width: 25%; padding: 0.7rem 0.9rem; border-right: 3px solid #fff; transition: all 0.3s; box-sizing: border-box }
.st4-icon { width: 30px; height: 30px; margin-bottom: 0.3rem }
.st4-sub { font-size: 0.95rem; line-height: 1.3; margin-top: 0.2rem }
.st4-base { position: absolute; left: 0; right: 0; bottom: 50px; border-bottom: 1px solid rgba(8,6,53,0.4) }
.st4-axis { position: absolute; left: 0; right: 0; bottom: 0; height: 32px; display: flex; align-items: center; gap: 16px; transition: opacity 0.3s }
.st4-arrow { flex: none; font-weight: 700; font-size: 0.95rem }
.st4-line { position: relative; flex: 1; margin-right: 12px; border-top: 2px solid var(--dm-navy) }
.st4-line::after { content: ''; position: absolute; right: -12px; top: -7px; border-left: 12px solid var(--dm-navy); border-top: 6px solid transparent; border-bottom: 6px solid transparent }
</style>
