---
layout: default
outline: 52
tag: 'What does it cost?'
practice: true
clicks: 3
---

# Cheaper models

<!--
The second lever: a cheaper model for jobs that don't need a big one. The knowledge agent reads page images with a small model, because looking at a page doesn't need the big brain. But that's a guess until you test it.

[click] Take real questions from the traces and mark each answer pass or fail.

[click] Before you run anything, write down the bar: the pass rate that's good enough.

[click] Then run both models and count cost per right answer, not per call: a cheap model that fails and retries is not cheap. Roll out slowly, with a way back. This is what the agent evaluation module was for.
-->

<DmBill :lit="['price']" />

<div class="grid gap-2 mt-4" style="grid-template-columns: 1fr auto 1.1fr auto 1fr auto 1.8fr; align-items: stretch">
  <div class="px-4 py-4 rounded-lg text-center flex flex-col justify-center" style="background: var(--dm-surface); min-height: 10rem">
    <div class="i-ph-image-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="font-bold text-xl mt-3">Page reader</div>
    <div class="text-lg mt-1" style="color: var(--dm-muted)">small model</div>
  </div>
  <div v-click="1" class="i-ph-arrow-right-bold text-2xl self-center" style="color: var(--dm-muted)" />
  <div v-click="1" class="px-4 py-4 rounded-lg" style="background: var(--dm-surface); min-height: 10rem">
    <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REAL TRACES</div>
    <div class="mt-3 text-lg flex flex-col gap-2">
      <div class="flex justify-between items-center px-3 py-1 rounded" style="background: #fff"><span>Answer</span><span class="i-ph-check-bold text-2xl" style="color: var(--dm-purple)" /></div>
      <div class="flex justify-between items-center px-3 py-1 rounded" style="background: #fff"><span>Answer</span><span class="i-ph-x-bold text-2xl" style="color: var(--dm-coral)" /></div>
      <div class="flex justify-between items-center px-3 py-1 rounded" style="background: #fff"><span>Answer</span><span class="i-ph-check-bold text-2xl" style="color: var(--dm-purple)" /></div>
    </div>
  </div>
  <div v-click="2" class="i-ph-arrow-right-bold text-2xl self-center" style="color: var(--dm-muted)" />
  <div v-click="2" class="px-4 py-4 rounded-lg text-center flex flex-col justify-center" style="background: var(--dm-surface); min-height: 10rem">
    <div class="i-ph-flag-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="font-bold text-xl mt-3">The bar</div>
    <div class="text-lg mt-1" style="color: var(--dm-muted)">pass rate, decided first</div>
  </div>
  <div v-click="3" class="i-ph-arrow-right-bold text-2xl self-center" style="color: var(--dm-muted)" />
  <div v-click="3" class="px-5 py-4 rounded-lg flex flex-col justify-center" style="background: var(--dm-surface); min-height: 10rem">
    <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">COST PER RIGHT ANSWER</div>
    <div class="mt-3 text-center text-xl">
      <div>cost of all calls</div>
      <div class="my-1 mx-auto" style="height: 2px; width: 85%; background: var(--dm-navy)" />
      <div class="font-bold">answers that pass</div>
    </div>
    <div class="text-base mt-3 text-center" style="color: var(--dm-muted)">for both models</div>
  </div>
</div>

<div v-click="3" class="mt-5"><DmBanner tone="navy">A cheaper model is only cheaper if it's good enough.</DmBanner></div>
