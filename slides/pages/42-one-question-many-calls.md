---
layout: default
outline: 42
tag: 'Will it scale?'
practice: true
---

# One question, <span class="dm-accent">many calls</span>

<!--
Not for an agent, because one question is never one call. A classic web API is a chain: request, service, database, answer, all in milliseconds. It is like asking a librarian for the book on shelf 12.

[click] An agent is a loop. It is more like asking a research assistant a question: they go back and forth, check three catalogues, and hand chapters to helpers. One question to the knowledge agent sets off a reasoning loop: the model reasons, calls a tool, reads the result and reasons again. Each of these model calls is one turn. Remember the word, we use it again in the cost section.

[click] Inside the loop it runs three searches, over documents, metadata and people.

[click] When the answer sits in a slide deck, it sends one small sub-agent to read each page.

[click] So 100 users are not 100 requests. They are thousands of calls, and one answer can take up to two minutes. So you can't work it out. You have to try it.
-->

<svg class="dg" viewBox="0 0 860 280">
  <defs>
    <marker id="arr-43" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g :class="$clicks >= 1 ? 'dg-dim' : ''">
    <g v-for="(n, i) in ['Request', 'Service', 'Database', 'Response']" :key="n">
      <g class="dg-node"><rect :x="0 + i * 150" y="0" width="120" height="40" rx="3"/></g>
      <text :x="60 + i * 150" y="26" text-anchor="middle" style="font-size:16px;font-weight:700">{{ n }}</text>
      <path v-if="i < 3" :d="`M${120 + i * 150} 20 H${146 + i * 150}`" class="dg-line" marker-end="url(#arr-43)"/>
    </g>
    <rect x="620" y="4" width="150" height="32" rx="16" class="dg-block-soft"/>
    <text x="695" y="26" text-anchor="middle" style="font-size:16px;font-weight:700">milliseconds</text>
  </g>
  <g v-click>
    <circle cx="50" cy="170" r="7" fill="#080635"/>
    <text x="50" y="196" text-anchor="middle" class="dg-note" style="font-size:14px">1 user message</text>
    <path d="M60 170 H178" class="dg-line" marker-end="url(#arr-43)"/>
    <g class="dg-solid">
      <rect x="182" y="142" width="150" height="56" rx="3"/>
      <text x="196" y="162" class="dg-cap" style="font-size:12px">ORCHESTRATOR</text>
      <text x="196" y="186" style="font-size:16px;font-weight:700">Knowledge agent</text>
    </g>
    <path d="M332 170 C 360 170, 360 108, 388 108" class="dg-line-soft"/>
    <path d="M388 96 C 340 80, 262 90, 257 138" class="dg-line" marker-end="url(#arr-43)"/>
    <text x="398" y="84" class="dg-cap" style="font-size:14px">MODEL</text>
    <text x="470" y="84" class="dg-note" style="font-size:15px">tool-call loop</text>
    <rect x="398" y="98" width="18" height="18" class="dg-block"/>
    <rect x="422" y="98" width="18" height="18" class="dg-block"/>
    <rect x="446" y="98" width="18" height="18" class="dg-block"/>
    <rect x="470" y="98" width="18" height="18" class="dg-block"/>
    <rect x="494" y="98" width="18" height="18" class="dg-block-soft"/>
    <text x="526" y="114" style="font-size:20px;font-weight:700;font-style:italic">turns × N</text>
    <text x="40" y="104" style="font-size:20px;font-weight:700;fill:#543edc">A loop, not a chain</text>
  </g>
  <g v-click>
    <path d="M332 170 H388" class="dg-line-soft"/>
    <text x="398" y="164" class="dg-cap" style="font-size:14px">SEARCH</text>
    <text x="470" y="164" class="dg-note" style="font-size:15px">documents + metadata + people</text>
    <rect x="398" y="176" width="18" height="18" class="dg-block"/>
    <rect x="422" y="176" width="18" height="18" class="dg-block"/>
    <rect x="446" y="176" width="18" height="18" class="dg-block"/>
    <text x="478" y="192" style="font-size:20px;font-weight:700;font-style:italic">searches × 3</text>
  </g>
  <g v-click>
    <path d="M332 170 C 360 170, 360 246, 388 246" class="dg-line-soft"/>
    <text x="398" y="236" class="dg-cap" style="font-size:14px">SUB-AGENTS</text>
    <text x="510" y="236" class="dg-note" style="font-size:15px">one per page</text>
    <rect x="398" y="246" width="18" height="18" class="dg-block"/>
    <rect x="422" y="246" width="18" height="18" class="dg-block"/>
    <rect x="446" y="246" width="18" height="18" class="dg-block"/>
    <rect x="470" y="246" width="18" height="18" class="dg-block"/>
    <rect x="494" y="246" width="18" height="18" class="dg-block"/>
    <rect x="518" y="246" width="18" height="18" class="dg-block-soft"/>
    <rect x="542" y="246" width="18" height="18" class="dg-block-soft"/>
    <text x="574" y="262" style="font-size:20px;font-weight:700;font-style:italic">sub-agents × pages</text>
  </g>
</svg>

<div v-click class="flex items-center gap-4 mt-1">
  <div class="flex-1"><DmBanner tone="authentic"><span class="font-bold" style="font-size: 1.5rem">100 users ≠ 100 requests</span></DmBanner></div>
  <div class="px-4 py-3 rounded-full font-bold" style="background: var(--dm-authentic)">one answer: up to 2 min</div>
</div>
