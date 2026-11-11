---
layout: default
outline: 38
tag: 'Is it safe? · attackers and power'
clicks: 5
---

# Remember: attackers and power

<!--
Assume the model will be tricked one day: give it the least power that does the job, and put the control outside the model.

[click] Against the attacker: classic layers get classic security, injection is designed harmless, and tools are treated like dependencies.

[click] And the three stages are back, and this time you see what holds each one.

[click] When it reads, it can show someone what they should not see. What contains it: permissions checked per user, outside the agent. The user's own identity, the access levels and the three locks on the SQL.

[click] When it acts, it can share with the wrong people. What contains it: limits enforced by the document system, and a human who approves the risky shares.

[click] When it runs code, its code can reach too far. What contains it: the sandbox. No credentials inside, only approved hosts. That closes the question "Is it safe?". After the break: does it hold when thousands ask at once, and what does it cost?
-->

<div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
<p class="font-bold" style="font-size: 1.6rem; line-height: 1.25; margin: 0.3rem 0 0.8rem; color: var(--dm-navy)">Assume the model will be tricked one day: give it the least power that does the job, and put the control outside the model.</p>

<div v-click>
  <div v-if="$clicks < 2" class="grid grid-cols-3 gap-4 mb-3">
    <div class="px-4 py-2 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Classic layers, classic security</div><div class="text-sm" style="color: var(--dm-muted)">Slide 29</div></div>
    <div class="px-4 py-2 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Injection: design it harmless</div><div class="text-sm" style="color: var(--dm-muted)">Slide 31</div></div>
    <div class="px-4 py-2 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Tools are dependencies</div><div class="text-sm" style="color: var(--dm-muted)">Slide 32</div></div>
  </div>
</div>

<div v-show="$clicks >= 2">
  <DmAgents :rows="3" />
</div>
