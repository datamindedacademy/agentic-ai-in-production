---
layout: default
outline: 57
tag: From skills to sandboxes
agent: analyst
---

# When the agent writes the code, nobody reviewed it

<!--
Atlas reads. The refund agent acts, but only through tools we built and tested. Some risks only appear when the agent writes its own code, so we borrow the third agent from the start. [click] The analyst agent gets a question about company data, [click] writes Python to answer it, [click] and runs it, right away. [click] A tool can only do what we built it to do. Code the agent wrote a second ago can do anything code can: read any file, call any address. That's why it's here: the rest of this section is about where that code runs.
-->

<div class="flex items-center gap-10 mt-8 px-4">
  <div class="shrink-0 text-center" style="width: 190px">
    <div class="i-ph-terminal-window-bold text-7xl mx-auto" style="color: var(--dm-muted)" />
    <div class="mt-3 text-2xl font-bold" style="color: var(--dm-muted)">Analyst agent</div>
    <div class="dg-cap mt-1" style="font-family: ui-monospace, Menlo, monospace; letter-spacing: 0.14em; font-size: 15px; color: var(--dm-purple)">RUNS CODE</div>
  </div>
  <div class="flex items-stretch gap-4 flex-1 text-xl">
    <div v-click class="flex items-stretch gap-4 flex-1"><div class="i-ph-arrow-right-bold text-2xl shrink-0 self-center" style="visibility:hidden" /><div class="rounded py-4 px-4 text-center flex-1 flex flex-col justify-center" style="background: var(--dm-gray)"><div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; letter-spacing: 0.14em; font-size: 12px; color: var(--dm-muted)">IN</div>Question</div></div>
    <div v-click class="flex items-stretch gap-4 flex-1"><div class="i-ph-arrow-right-bold text-2xl shrink-0 self-center" style="color: var(--dm-navy)" /><div class="rounded py-4 px-4 text-center flex-1 flex flex-col justify-center" style="background: var(--dm-gray)">Writes Python</div></div>
    <div v-click class="flex items-stretch gap-4 flex-1"><div class="i-ph-arrow-right-bold text-2xl shrink-0 self-center" style="color: var(--dm-navy)" /><div class="rounded py-4 px-4 text-center flex-1 flex flex-col justify-center" style="background: var(--dm-gray)">Runs it</div></div>
  </div>
</div>

<div v-click class="mt-14 px-6 text-2xl space-y-4">
  <div class="text-base" style="color: var(--dm-muted)">Refund agent wrong → only the tools we built</div>
  <div style="color: var(--dm-coral); font-weight: 700">Analyst agent wrong → anything its code can do</div>
</div>
