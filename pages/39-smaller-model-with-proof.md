---
layout: default
outline: 39
tag: Scale and cost
atlas: true
clicks: 4
---

# A cheaper model is only cheaper if <span class="dm-accent">it's good enough</span>

<!--
Atlas reads slide images with a mini model in throwaway sub-agents, because looking at a slide doesn't need the big brain.

[click] But "doesn't need" is a guess until you test it. Think of hiring a junior for a task: you don't know until you've checked their work.

[click] So take real questions and traces from production, and mark the answers pass or fail.

[click] Run the same set through both models and put quality, cost and speed side by side. Count cost per right answer, not per call: a cheap model that fails and retries isn't cheap.

[click] Decide the bar before you look at the results, and roll out slowly with a way back. You built this skill in the agent evaluation module; this is what it's for. And try a lower effort setting on the same model first: it's often the easier lever.
-->

<div class="flex items-stretch mt-4" style="gap: 0.6rem; height: 19rem">
  <div class="flex flex-col" style="flex: 1.25; min-width: 0">
    <div class="cap-h">ATLAS · SUB-AGENT</div>
    <div class="rounded p-4 mt-2 flex-1 flex flex-col justify-center" style="background: var(--dm-navy); color: #fff">
      <div class="text-xl font-bold" style="white-space: nowrap">slide-analyst</div>
      <div class="text-lg mt-1" style="color: #cacdf9"><span v-mark="{ at: 1, type: 'circle', color: '#cacdf9' }">mini model</span></div>
    </div>
  </div>
  <div v-click="2" class="flex items-center" style="flex: 1; gap: 0.6rem">
    <div class="i-ph-arrow-right-bold text-3xl" style="color: var(--dm-purple)" />
    <div class="flex flex-col flex-1 h-full">
      <div class="cap-h">REAL TRACES</div>
      <div class="flex flex-col gap-2 mt-2 flex-1 justify-between">
        <div class="flex items-center justify-between rounded px-3 flex-1" style="border: 1px solid var(--dm-card-border); background: var(--dm-card)"><span class="text-lg">Trace</span><div class="i-ph-check-bold text-3xl" style="color: var(--dm-navy)" /></div>
        <div class="flex items-center justify-between rounded px-3 flex-1" style="border: 1px solid var(--dm-card-border); background: var(--dm-card)"><span class="text-lg">Trace</span><div class="i-ph-x-bold text-3xl" style="color: var(--dm-muted)" /></div>
        <div class="flex items-center justify-between rounded px-3 flex-1" style="border: 1px solid var(--dm-card-border); background: var(--dm-card)"><span class="text-lg">Trace</span><div class="i-ph-check-bold text-3xl" style="color: var(--dm-navy)" /></div>
      </div>
    </div>
  </div>
  <div v-click="3" class="flex items-center" style="flex: 2; gap: 0.6rem">
    <div class="i-ph-arrow-right-bold text-3xl" style="color: var(--dm-purple)" />
    <div class="flex flex-col flex-1 h-full">
      <div class="cap-h">SAME SET, BOTH MODELS</div>
      <table class="mt-2 w-full text-base flex-1" style="border-collapse: collapse; line-height: 1.25">
        <thead><tr style="background: var(--dm-purple); color: #fff"><th></th><th class="p-2">Quality</th><th class="p-2">Cost /<br>right answer</th><th class="p-2">Speed</th></tr></thead>
        <tbody>
          <tr style="background: var(--dm-card)"><td class="p-2 font-bold" style="white-space: nowrap">Big model</td><td class="text-center">?</td><td class="text-center">?</td><td class="text-center">?</td></tr>
          <tr style="background: var(--dm-surface)"><td class="p-2 font-bold" style="white-space: nowrap">Small model</td><td class="text-center">?</td><td class="text-center">?</td><td class="text-center">?</td></tr>
        </tbody>
      </table>
    </div>
  </div>
  <div v-click="4" class="flex items-center" style="flex: 1.5; min-width: 0; gap: 0.6rem">
    <div class="i-ph-arrow-right-bold text-3xl" style="color: var(--dm-purple)" />
    <div class="flex flex-col flex-1 h-full">
      <div class="cap-h">THE BAR</div>
      <div class="mt-2 flex-1 rounded p-3 flex flex-col justify-center" style="background: var(--dm-card); border: 1px solid var(--dm-card-border)">
        <div class="flex justify-between text-sm" style="color: var(--dm-muted)"><span>0%</span><span>100%</span></div>
        <div style="position: relative; height: 18px; background: var(--dm-surface); border-radius: 9px; margin: 0.8rem 0 1.4rem">
          <div style="position: absolute; left: 70%; top: -4px; bottom: -4px; width: 4px; background: var(--dm-purple)"></div>
        </div>
        <div class="text-lg font-bold" style="line-height: 1.25">Pass rate ≥ bar, decided first</div>
        <div class="text-base mt-2" style="color: var(--dm-muted); line-height: 1.25">Agent evaluation module</div>
      </div>
    </div>
  </div>
</div>

<style>
.cap-h { white-space: nowrap; font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.08em; color: var(--dm-purple); }
</style>
