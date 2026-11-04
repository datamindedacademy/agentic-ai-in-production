---
layout: default
outline: 3
tag: Intro
---

# You could build <span class="dm-accent">everything!</span>

<!--
The tempting answer is: add more. Prompt engineering, RAG, knowledge graphs, multi-agent handoffs, guardrails, memory, evals… the list never ends, and every item has a conference talk. You could build all of it.

[click] Believe me, teams try. Most of it won't make your agent better for your users.
-->

<div style="position: relative; width: 88%; margin: 0.2rem auto 0">
<svg class="dg" viewBox="0 0 860 322" style="width: 100%">
  <template v-for="(c, ci) in [
    { h: 'LLM CORE', items: ['Prompt|Engineering', 'Embeddings &|Vector Search', 'Fine-Tuning &|Model Selection', 'Context Window|Management', 'Structured|Outputs'] },
    { h: 'REASONING', items: ['Chain-of-|Thought', 'ReAct|Loop', 'Task|Decomposition', 'Self-|Reflection', 'Error|Recovery'] },
    { h: 'TOOL USE', items: ['Function|Calling', 'MCP &|Retrieval APIs', 'Code|Execution', 'Web|Browsing', 'File|Processing'] },
    { h: 'KNOWLEDGE', items: ['RAG|Pipeline', 'Knowledge|Graphs', '…', '…', 'Context|Caching'] },
    { h: 'MULTI-AGENT', items: ['Agent|Orchestration', 'Agent|Handoffs', '…', '…', 'Monitoring &|Observability'] },
    { h: 'SECURITY & EVAL', items: ['Prompt Injection|Defense', 'Guardrails &|Output Filtering', '…', '…', '…'] },
  ]" :key="ci">
    <text :x="ci * 145.2 + 2" y="10" class="dg-cap">{{ c.h }}</text>
    <g v-for="(l, ri) in c.items" :key="ri" class="dg-node" :style="{ opacity: l === '…' && !(ci === 5 && ri === 4) && $clicks >= 1 ? 0 : 1, transition: 'opacity 0.3s' }">
      <rect :x="ci * 145.2" :y="20 + ri * 60" width="134" height="50" rx="3" :style="l === '…' ? 'stroke-dasharray: 4 3; stroke: var(--dm-muted)' : ''"/>
      <text v-for="(t, ti) in l.split('|')" :key="ti" :x="ci * 145.2 + 67" :y="20 + ri * 60 + 26 - (l.split('|').length - 1) * 7 + ti * 14" text-anchor="middle" style="font-size:13.5px;font-weight:600">{{ t }}</text>
    </g>
  </template>
</svg>
<div v-click style="position: absolute; left: 50.4%; top: 24%; width: 49.85%; display: flex; justify-content: center">
  <img src="/kevin-i-cant.gif" alt="" style="width: 100%; border-radius: 6px; box-shadow: 0 8px 24px rgba(0,0,0,0.25)" />
</div>

</div>
