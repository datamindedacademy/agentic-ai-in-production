---
layout: default
outline: 51
tag: From skills to sandboxes
atlas: true
---

# Skills are the new kid in town

<!--
Remember we said bye to MCP? Skills took its place. A skill is a small folder of instructions the agent opens only when it needs it, like a recipe book you take off the shelf for one dish.

[click] The agent gets a question.

[click] It decides it needs, say, people search, and loads that skill.

[click] Then it searches, following the recipe. Nothing goes into the context up front. That killed the token overhead, and it made Atlas better: before it searches, it reads how to search.
-->

<svg class="dg mt-6" viewBox="0 0 860 250">
  <defs>
    <marker id="arr-51" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrv-51" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <g v-click>
    <circle cx="40" cy="190" r="7" fill="#080635"/>
    <text x="40" y="216" text-anchor="middle" class="dg-note">Question</text>
    <path d="M50 190 H178" class="dg-line" marker-end="url(#arr-51)"/>
    <g class="dg-solid">
      <rect x="182" y="150" width="250" height="76" rx="3"/>
      <text x="198" y="172" class="dg-cap">ORCHESTRATOR</text>
      <text x="198" y="196" style="font-size:18px;font-weight:700">Atlas agent</text>
      <text x="198" y="214" style="font-size:12px">RetrievalToolkit</text>
    </g>
  </g>
  <g v-click>
    <text x="315" y="124" class="dg-note" style="font-size:13px">load_skill()</text>
    <g class="dg-node">
      <rect x="182" y="46" width="250" height="44" rx="3"/>
    </g>
    <text x="196" y="64" class="dg-cap">SKILL · LOADED ON DEMAND</text>
    <text x="196" y="82" style="font-size:14px;font-weight:700">people-search</text>
    <path d="M307 148 V94" class="dg-line-soft" style="stroke-width:1.5" marker-end="url(#arrv-51)"/>
    <text x="446" y="72" class="dg-note" style="font-size:13px">Nothing in context until needed</text>
  </g>
  <g v-click>
    <path d="M432 188 H558" class="dg-line" marker-end="url(#arr-51)"/>
    <g class="dg-solid">
      <rect x="562" y="164" width="250" height="52" rx="3"/>
      <text x="578" y="186" class="dg-cap">SEARCH</text>
      <text x="578" y="206" style="font-size:14px;font-weight:700">Search tools</text>
    </g>
  </g>
</svg>
