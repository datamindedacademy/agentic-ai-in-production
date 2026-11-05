---
layout: default
outline: 61
tag: From skills to sandboxes
clicks: 3
---

# Each power gets its own <span class="dm-accent">step on the staircase</span>

<!--
Not each agent, each power.

[click] Atlas uses skills to explore, tools for its stable paths, and fenced SQL for the questions nobody foresaw.

[click] The refund agent gets tools only, with the limits in the payments API.

[click] The analyst agent writes code, so it runs in a sandbox with no credentials and a closed door. Same staircase, different steps.
-->

<style>
.pc-grid { display: grid; grid-template-columns: 170px repeat(4, 1fr); gap: 14px; align-items: stretch; font-size: 1.1rem }
.pc-col { text-align: center; font-weight: 700; color: var(--dm-premium); border-bottom: 1px solid var(--dm-connecting); padding-bottom: 6px }
.pc-row { background: var(--dm-premium); color: #fff; font-weight: 700; border-radius: 6px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: 10px; transition: opacity 0.3s }
.pc-cell { background: var(--dm-surface); border-radius: 8px; padding: 14px 16px; font-size: 1rem; transition: opacity 0.3s }
</style>

<div class="pc-grid mt-8">
  <div />
  <div v-for="(h, i) in ['Skill', 'Tool', 'Contained language', 'Sandbox']" :key="i" class="pc-col">{{ h }}</div>
  <template v-for="(r, i) in [
    { icon: 'i-ph-books-bold', name: 'Atlas', cells: ['✓ explore', '✓ stable paths', '✓ SQL on views', ''] },
    { icon: 'i-ph-receipt-bold', name: 'Refund agent', cells: ['', '✓ refund with API limits', '', ''] },
    { icon: 'i-ph-terminal-window-bold', name: 'Analyst agent', cells: ['✓ analysis recipes', '✓ load dataset', '', '✓ run Python'] },
  ]" :key="i">
    <div class="pc-row" :style="$clicks < i + 1 ? { opacity: 0 } : {}" :class="$clicks > i + 1 ? 'dg-dim' : ''"><div :class="r.icon" class="text-3xl" />{{ r.name }}</div>
    <div v-for="(c, j) in r.cells" :key="j" class="pc-cell" :style="$clicks < i + 1 ? { opacity: 0 } : {}" :class="$clicks > i + 1 ? 'dg-dim' : ''">{{ c }}</div>
  </template>
</div>
