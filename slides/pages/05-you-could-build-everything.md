---
layout: default
outline: 5
tag: 'Build or buy'
---

# You could build <span class="dm-accent">everything!</span>

<!--
Take any box on that map. For each one there is a whole menu of techniques you could build: prompt engineering, RAG, knowledge graphs, multi-agent handoffs, guardrails, evals… and every item has a conference talk. You could build all of it.

[click] Believe me, teams try. Most of it won't make your agent better for your users. And engineering time is the one thing you never have enough of. So how do you get the most value to your users, in the least time?
-->

<div style="position: relative; width: 94%; margin: 0.2rem auto 0">
<svg class="dg" viewBox="0 0 860 322" :style="{ width: '100%', opacity: $clicks >= 1 ? 0.2 : 1, transition: 'opacity 0.3s' }">
  <template v-for="(c, ci) in [
    { h: 'LLM', items: ['Prompt|Engineering', 'Embeddings &|Vector Search', 'Fine-Tuning &|Model Selection', 'Context Window|Management', 'Structured|Outputs'] },
    { h: 'ORCHESTRATION', items: ['Chain-of-|Thought', 'ReAct|Loop', 'Task|Decomposition', 'Multi-Agent|Handoffs', 'Error|Recovery'] },
    { h: 'TOOLS AND ACTIONS', items: ['Function|Calling', 'MCP &|Retrieval APIs', 'Code|Execution', 'Web|Browsing', 'File|Processing'] },
    { h: 'INTERNAL KNOWLEDGE', items: ['RAG|Pipeline', 'Knowledge|Graphs', 'Context|Caching', '…', '…'] },
    { h: 'MONITORING', items: ['Tracing &|Observability', 'Evals', '…', '…', '…'] },
    { h: 'ENTRYPOINT', items: ['Prompt Injection|Defense', 'Guardrails &|Output Filtering', '…', '…', '…'] },
  ]" :key="ci">
    <text :x="ci * 145.2 + 2" y="10" class="dg-cap" style="letter-spacing:0.08em">{{ c.h }}</text>
    <g v-for="(l, ri) in c.items" :key="ri" class="dg-node">
      <rect :x="ci * 145.2" :y="20 + ri * 60" width="134" height="50" rx="3" :style="l === '…' ? 'stroke-dasharray: 4 3; stroke: var(--dm-muted)' : ''"/>
      <text v-for="(t, ti) in l.split('|')" :key="ti" :x="ci * 145.2 + 67" :y="20 + ri * 60 + 26 - (l.split('|').length - 1) * 7 + ti * 14" text-anchor="middle" style="font-size:13.5px;font-weight:600">{{ t }}</text>
    </g>
  </template>
</svg>
<div v-click style="position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); width: 62%">
  <img src="/kevin-i-cant.gif" alt="" style="display: block; width: 100%; height: auto; object-fit: contain; border-radius: 6px; box-shadow: 0 8px 24px rgba(0,0,0,0.25)" />
</div>

</div>
