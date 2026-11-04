---
layout: default
outline: 39
tag: Scale and cost
---

# Don't pay a model to <span class="dm-accent">do a script's job</span>

<!--
The biggest lever is the one that sounds least like AI: do fewer things with the model. Birgitta Böckeler at Thoughtworks has a useful pair of words.

[click] Computational: deterministic code. A test, a linter, a script, a SQL parser. Runs in milliseconds, costs almost nothing, same answer every time.

[click] Inferential: asking a model. Slower, costs tokens, and the answer can differ from run to run.

[click] Both have their place. Use the model where you need judgement, and code wherever the answer can be written down as a rule. Think of a calculator and a mathematician: you don't ask the mathematician to add up the receipt.
-->

<div class="grid grid-cols-2 gap-8 mt-4">
  <div v-click class="rounded p-4" style="border: 2px solid var(--dm-navy); background: var(--dm-card)">
    <div class="flex items-center gap-3"><div class="i-ph-gear-bold text-4xl" style="color: var(--dm-navy)" /><div class="text-2xl font-bold">Computational</div></div>
    <div class="mt-2 text-lg">A test, a linter, a script, a SQL parser</div>
    <div class="mt-2 text-lg" style="color: var(--dm-muted)">Fast · cheap · same every time</div>
  </div>
  <div v-click class="rounded p-4" style="border: 2px solid var(--dm-card-border); background: var(--dm-card)">
    <div class="flex items-center gap-3"><div class="i-ph-brain-bold text-4xl" style="color: var(--dm-purple)" /><div class="text-2xl font-bold">Inferential</div></div>
    <div class="mt-2 text-lg">Asking a model</div>
    <div class="mt-2 text-lg" style="color: var(--dm-muted)">Slower · costs tokens · varies</div>
  </div>
</div>

<div v-click class="mt-4 text-center font-bold" style="font-size: 3rem; line-height: 1.15">
Judgement → model.<br /><span v-mark.underline.purple="3">Rules → code.</span>
</div>

<div class="mt-6 text-center text-base" style="color: var(--dm-muted)">Terms from Birgitta Böckeler, Thoughtworks (martinfowler.com)</div>
