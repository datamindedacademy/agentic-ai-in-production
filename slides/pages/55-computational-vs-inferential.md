---
layout: default
outline: 55
tag: 'What does it cost?'
clicks: 3
---

# Rules in code, judgement in the model

<!--
What we just did has a name, and it is the biggest lever, the one that sounds least like AI: do fewer things with the model. Birgitta Böckeler at Thoughtworks has a useful pair of words for it. The cost reading is ours.

[click] Computational: deterministic code. A test, a linter, a script, a SQL parser. Is this SQL read-only? A parser answers that in milliseconds, for almost nothing, and the same way every time.

[click] Inferential: asking a model. Which documents answer this question? That needs the model: slower, it costs tokens, and the answer can differ from run to run.

[click] Both have their place. Use the model where you need judgement, and code wherever the answer can be written down as a rule. Don't pay a model to do a script's job. But every lever has its own price.
-->

<DmBill :lit="['turns']" />

<div class="grid grid-cols-2 gap-6 mt-4">
  <div v-click="1"><div :class="$clicks === 2 ? 'dg-dim' : ''" class="px-6 py-4 rounded-lg" style="background: var(--dm-surface); transition: opacity 0.3s">
    <div class="flex items-center gap-3"><div class="i-ph-gear-bold text-3xl" style="color: var(--dm-navy)" /><div class="font-bold text-xl">Computational</div></div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">Script · linter · test · parser. Fast and cheap.</div>
    <svg class="dg mt-3" viewBox="0 0 400 100">
      <defs><marker id="arr-55" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
      <g class="dg-node"><rect x="0" y="34" width="150" height="30" rx="15"/></g>
      <text x="75" y="53" text-anchor="middle" style="font-size:11.5px">Is this SQL read-only?</text>
      <path d="M152 49 H176" class="dg-line" marker-end="url(#arr-55)"/>
      <g class="dg-solid"><rect x="178" y="30" width="70" height="38" rx="3"/><text x="213" y="54" text-anchor="middle" style="font-size:12px">Parser</text></g>
      <path d="M250 49 H272" class="dg-line" marker-end="url(#arr-55)"/>
      <g v-for="i in 3" :key="i">
        <text x="276" :y="22 + i * 18" class="dg-note" style="font-size:10px">run {{ i }}</text>
        <rect x="308" :y="12 + i * 18" width="90" height="13" fill="#080635"/>
      </g>
      <text x="308" y="96" class="dg-cap">SAME EVERY TIME</text>
    </svg>
  </div></div>
  <div v-click="2"><div class="px-6 py-4 rounded-lg" style="background: var(--dm-surface)">
    <div class="flex items-center gap-3"><div class="i-ph-brain-bold text-3xl" style="color: var(--dm-purple)" /><div class="font-bold text-xl">Inferential</div></div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">Ask the model. Slower, costs tokens.</div>
    <svg class="dg mt-3" viewBox="0 0 400 100">
      <g class="dg-node"><rect x="0" y="34" width="150" height="30" rx="15"/></g>
      <text x="75" y="53" text-anchor="middle" style="font-size:11.5px">Which docs answer this?</text>
      <path d="M152 49 H176" class="dg-line" marker-end="url(#arr-55)"/>
      <rect x="178" y="30" width="70" height="38" rx="3" fill="#543edc"/><text x="213" y="54" text-anchor="middle" style="font-size:12px;fill:#fff">Model</text>
      <path d="M250 49 H272" class="dg-line" marker-end="url(#arr-55)"/>
      <g v-for="(w, i) in [90, 63, 77]" :key="i">
        <text x="276" :y="40 + i * 18" class="dg-note" style="font-size:10px">run {{ i + 1 }}</text>
        <rect x="308" :y="30 + i * 18" :width="w" height="13" fill="#543edc"/>
      </g>
      <text x="308" y="96" class="dg-cap">VARIES</text>
    </svg>
  </div></div>
</div>

<div v-click="3" class="mt-5 text-center">
  <div class="font-bold text-2xl" style="color: var(--dm-navy)">Judgement → model. Rules → code.</div>
</div>
