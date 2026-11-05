---
layout: default
outline: 49
tag: Security
---

# Don't invent your threat model, <span class="dm-accent">OWASP wrote one</span>

<!--
You don't have to start from a blank page.

[click] OWASP has a Top 10 for LLM applications,

[click] and since December 2025 a Top 10 for agentic applications. Use them as the checklist in your security review. Most of today's section is in there: prompt injection, supply chain, excessive agency, unbounded consumption.
-->

<div class="grid grid-cols-2 gap-8 mt-8">
<div v-click>
<div :class="$clicks > 1 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
<DmCard header="LLM Top 10 (2025)" tone="navy">
<div class="text-lg">
  <div class="mb-3" v-for="t in [['LLM01','Prompt Injection'],['LLM03','Supply Chain'],['LLM06','Excessive Agency'],['LLM10','Unbounded Consumption']]" :key="t[0]"><span class="font-mono text-sm mr-3" style="color: var(--dm-purple)">{{ t[0] }}</span>{{ t[1] }}</div>
  <div class="mb-3" style="color: var(--dm-muted)">and six more</div>
</div>
</DmCard>
</div>
</div>
<div v-click>
<DmCard header="Agentic Top 10 (2026)" tone="violet">
<div class="text-lg">
  <div class="mb-3" v-for="t in [['ASI01','Agent Goal Hijack'],['ASI02','Tool Misuse'],['ASI03','Identity and Privilege Abuse'],['ASI04','Agentic Supply Chain'],['ASI05','Unexpected Code Execution']]" :key="t[0]"><span class="font-mono text-sm mr-3" style="color: var(--dm-purple)">{{ t[0] }}</span>{{ t[1] }}</div>
  <div class="mb-3" style="color: var(--dm-muted)">and five more</div>
</div>
</DmCard>
</div>
</div>
<div class="text-center text-sm mt-6" style="color: var(--dm-muted)">OWASP: Open Worldwide Application Security Project</div>
