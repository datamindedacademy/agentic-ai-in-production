---
layout: default
outline: 50
tag: 'What does it cost?'
clicks: 3
---

# Runaway cost

<!--
Load is not only a reliability problem. It is a money problem, and a quiet one. A person in a chat window is a natural limit: one question at a time.

[click] The limit disappears at the side door. The side door is the API: no chat window, so nobody types and nothing waits. A script, or another agent, calls your agent in parallel, many calls at once, all night. This is the first term of the bill, questions, running away.

[click] Or an agent gets stuck retrying a failing tool, again and again, politely, all night. That is the second term, turns. Both burn money and produce nothing. OWASP calls it unbounded consumption; the nickname is denial of wallet.

[click] The fix is boring: every loop gets a step limit, every user and every team gets a budget. Where that budget lives: the model gateway, in a few slides.
-->

<DmBill :lit="[[], ['questions'], ['turns'], ['questions', 'turns']][$clicks]" />

<div v-click="2" class="mt-3" style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">DENIAL OF WALLET</div>

<div class="grid grid-cols-2 gap-6 mt-2">
  <div class="px-5 py-4 rounded-lg" style="background: var(--dm-surface)">
    <div v-click="1" class="font-bold">A script: many calls at once, all night</div>
    <svg class="dg mt-2" viewBox="0 0 400 128">
      <defs><marker id="arr-51" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
      <text x="0" y="10" class="dg-cap">FRONT DOOR: ONE AT A TIME</text>
      <g class="dg-node"><rect x="0" y="20" width="120" height="30" rx="15"/></g>
      <text x="60" y="40" text-anchor="middle" style="font-size:12px">One question</text>
      <path d="M124 35 H300" class="dg-line" marker-end="url(#arr-51)"/>
      <g v-click="1">
        <text x="0" y="80" class="dg-cap">SIDE DOOR: IN PARALLEL</text>
        <path d="M0 92 H300" class="dg-line" marker-end="url(#arr-51)"/>
        <path d="M0 102 H300" class="dg-line" marker-end="url(#arr-51)"/>
        <path d="M0 112 H300" class="dg-line" marker-end="url(#arr-51)"/>
        <path d="M0 122 H300" class="dg-line" marker-end="url(#arr-51)"/>
      </g>
      <g class="dg-solid"><rect x="310" y="20" width="90" height="106" rx="3"/><text x="355" y="78" text-anchor="middle">Agent</text></g>
    </svg>
  </div>
  <div v-click="2" class="px-5 py-4 rounded-lg" style="background: var(--dm-surface)">
    <div class="font-bold">A loop: a failing tool, retried again and again</div>
    <svg class="dg mt-2" viewBox="0 0 400 128">
      <g class="dg-solid"><rect x="0" y="20" width="90" height="106" rx="3"/><text x="45" y="78" text-anchor="middle">Agent</text></g>
      <text x="104" y="52" class="dg-cap">ALL NIGHT</text>
      <g v-for="i in 11" :key="i">
        <rect :x="104 + (i - 1) * 24" y="64" width="18" height="18" class="dg-block"/>
        <path :d="`M${107 + (i - 1) * 24} 67 l12 12 M${119 + (i - 1) * 24} 67 l-12 12`" style="stroke:#fc6b51;stroke-width:2.2"/>
      </g>
      <text x="370" y="79" style="font-size:16px;font-weight:700">…</text>
      <text x="104" y="106" class="dg-note">Failing tool, retried</text>
    </svg>
  </div>
</div>

<div v-click="3" class="mt-4"><DmBanner tone="navy">Every loop needs a step limit, every user and team a budget.</DmBanner></div>
