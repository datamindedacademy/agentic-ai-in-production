---
layout: default
outline: 15
tag: 'Is it safe? · what can go wrong'
---

# OWASP: the list of <span class="dm-accent">known risks</span>

<!--
You don't have to invent your list of risks, two already exist.

[click] OWASP, the Open Worldwide Application Security Project, is the security community behind the classic Top 10 of web risks. It has a Top 10 for LLM applications.

[click] And since December 2025 a Top 10 for agentic applications. Go through them before you ship. Here they are as a pointer: most of these names come back in the next forty minutes. First, who the misuse comes from.
-->

<p class="text-center" style="font-size: 1.15rem; font-weight: 700; color: var(--dm-navy); margin-top: -0.4rem">Don't invent your threat model, OWASP wrote one</p>

<div class="grid grid-cols-2 gap-8 mt-5 items-stretch">
<div v-click="1" class="h-full">
<div :class="$clicks > 1 ? 'dg-dim' : ''" class="h-full" style="transition: opacity 0.3s">
<DmCard class="h-full" header="LLM Top 10 (2025)" tone="navy">
<div class="text-lg">
  <div class="mb-2" v-for="t in [['LLM01','Prompt Injection'],['LLM03','Supply Chain'],['LLM06','Excessive Agency'],['LLM10','Unbounded Consumption']]" :key="t[0]"><span class="font-mono mr-3" style="color: var(--dm-purple); font-size: 1rem; display: inline-block; min-width: 4.4rem">{{ t[0] }}</span>{{ t[1] }}</div>
</div>
</DmCard>
</div>
</div>
<div v-click="2" class="h-full">
<DmCard class="h-full" header="Agentic Top 10 (2026)" tone="violet">
<div class="text-lg">
  <div class="mb-2" v-for="t in [['ASI01','Agent Goal Hijack'],['ASI02','Tool Misuse'],['ASI03','Identity and Privilege Abuse'],['ASI04','Agentic Supply Chain'],['ASI05','Unexpected Code Execution']]" :key="t[0]"><span class="font-mono mr-3" style="color: var(--dm-purple); font-size: 1rem; display: inline-block; min-width: 4.4rem">{{ t[0] }}</span>{{ t[1] }}</div>
  <div style="color: var(--dm-muted)">and five more</div>
</div>
</DmCard>
</div>
</div>
