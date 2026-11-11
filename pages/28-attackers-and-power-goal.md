---
layout: default
outline: 28
tag: 'Is it safe? · attackers and power'
clicks: 4
---

# Attackers and agent power

<!--
Now the outsiders, and the power they could borrow. Two incidents from earlier. The coding agent that, according to its owner, deleted a production database: no attacker at all, it had the power and used it. The public issue that made an agent leak private repositories: the attacker had no access, the agent did.

[click] Two things decide the damage: can an outsider reach the agent, and how much can it do? Out of reach and little power: nothing to worry about. Reachable but powerless: an annoyance. Powerful but out of reach: an accident waiting to happen, like the deleted database.

[click] Reachable and powerful: that's the real threat, like the poisoned issue. And our agent reads documents, emails and web pages written by other people, so an outsider can always reach it, through what it reads. That's why we take attackers and power together.

[click] The goal of this part: make the agent hard to trick, and make sure that a tricked agent can't do much damage.

[click] The trade-off: the more freedom you give the agent, the stronger the box around it has to be. First the attacker, then the power.

Sources for the cards: https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident and https://invariantlabs.ai/blog/mcp-github-vulnerability
-->

<div v-if="$clicks < 1" class="ev28" style="position: relative; width: 86%; height: 20.5rem; margin: 0.25rem auto 0">
  <div style="position: absolute; left: 0; top: 0; width: 80%">
    <DmEvidence src="/incidents/17-replit.png" height="9.6rem" style="width: 100%" />
  </div>
  <div style="position: absolute; right: 0; top: 9.4rem; width: 80%">
    <DmEvidence src="/incidents/17-github-mcp.png" :tilt="1.2" height="10.8rem" style="width: 100%" />
  </div>
</div>

<div v-else class="grid gap-10 mt-4" style="grid-template-columns: 1.15fr 1fr; align-items: start">
  <div class="mat28" :class="{ 'dg-dim': $clicks >= 3 }">
    <div class="cap28" style="grid-column: 1 / 4">REACHABLE?</div>
    <div class="cap28 self-center">YES</div>
    <div class="cell28">An annoyance</div>
    <div class="cell28" :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity .4s' }" style="background: var(--dm-coral); color: #fff">The real threat<div class="tag28" style="color: #fff">the poisoned issue</div></div>
    <div class="cap28 self-center">NO</div>
    <div class="cell28" style="color: var(--dm-muted)">Nothing to worry about</div>
    <div class="cell28">An accident waiting<div class="tag28">the deleted database</div></div>
    <div class="cap28">POWER</div>
    <div class="cap28 text-center">LITTLE</div>
    <div class="cap28 text-center">A LOT</div>
  </div>
  <div class="pt-6">
    <div v-click="3">
      <div class="cap28">GOAL</div>
      <p class="font-bold" style="font-size: 1.75rem; line-height: 1.3; margin-top: 0.3rem; color: var(--dm-navy)">Hard to trick, and a tricked agent can't do much damage.</p>
    </div>
    <div v-click="4" style="margin-top: 1.2rem">
      <div class="cap28">TRADE-OFF</div>
      <p style="font-size: 1.2rem; line-height: 1.4; margin-top: 0.2rem; color: var(--dm-navy)">More freedom for the agent, a stronger box around it.</p>
    </div>
  </div>
</div>

<style>
.cap28 { font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple); }
.mat28 { display: grid; grid-template-columns: auto 1fr 1fr; gap: 0.45rem 0.5rem; }
.cell28 { background: var(--dm-surface); border-radius: 0.5rem; padding: 0.6rem 0.8rem; min-height: 4.4rem; font-weight: 700; font-size: 1.05rem; line-height: 1.25; }
.tag28 { font-weight: 400; font-size: 0.8rem; color: var(--dm-muted); margin-top: 0.25rem; }
.ev28 :deep(.dme img) { width: 118%; max-width: none; margin-left: -3%; }
</style>
