---
layout: default
outline: 26
agent: refund
tag: Access and identity
---

# Big refunds wait for <span class="dm-accent">a human</span>

<!--
Some actions you don't want any agent to take alone: a large refund, deleting data, emailing a customer.

[click] The agent proposes: refund 450 euros.

[click] The system, not the agent, sees it's above 200 and needs approval.

[click] A support lead approves.

[click] Only then does the payments API pay out. The approval lives in the system, not in the agent asking nicely. One warning: approvals wear people out. We'll see how badly at the end.
-->

<DmSteps dir="horizontal" class="mt-36">
<div v-click><DmStep n="1"><div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; color: var(--dm-purple)">AGENT PROPOSES</div>Refund €450</DmStep></div>
<div v-click><DmStep n="2"><div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; color: var(--dm-purple)">SYSTEM CHECKS</div>Over €200, needs approval</DmStep></div>
<div v-click><DmStep n="3"><div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; color: var(--dm-purple)">SUPPORT LEAD</div>Approves</DmStep></div>
<div v-click><DmStep n="4"><div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; letter-spacing: 0.14em; color: var(--dm-purple)">PAYMENTS API</div>Pays</DmStep></div>
</DmSteps>
