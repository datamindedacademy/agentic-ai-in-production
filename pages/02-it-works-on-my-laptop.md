---
layout: default
outline: 2
tag: Intro
---

# It works on <span class="dm-accent">my laptop!</span>

<!--
By now you know what an agent is: an LLM in a loop. It calls a tool, looks at the result, and decides what to do next. You've built one, given it a couple of skills, and it works. For you, on your laptop.

[click] Now the whole company wants it. Thousands of colleagues, every day, with their own documents and their own questions.

[click] So where do you start?
-->

<div class="flex items-center justify-center gap-10 mt-6">
  <svg class="dg" viewBox="0 0 300 240" style="width: 300px; flex: none">
    <defs>
      <marker id="arr-02" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    </defs>
    <rect x="30" y="10" width="240" height="160" rx="10" fill="none" stroke="#080635" stroke-width="2.5"/>
    <path d="M8 178 H292 L272 200 H28 Z" fill="none" stroke="#080635" stroke-width="2.5" stroke-linejoin="round"/>
    <path d="M176 58 A41 41 0 0 1 176 122" class="dg-line" marker-end="url(#arr-02)"/>
    <path d="M124 122 A41 41 0 0 1 124 58" class="dg-line" marker-end="url(#arr-02)"/>
    <g class="dg-node"><rect x="112" y="24" width="76" height="28" rx="3"/><rect x="112" y="128" width="76" height="28" rx="3"/></g>
    <text x="150" y="43" text-anchor="middle" style="font-size:14px;font-weight:700">LLM</text>
    <text x="150" y="147" text-anchor="middle" style="font-size:14px;font-weight:700">TOOLS</text>
    <text x="150" y="232" text-anchor="middle" class="dg-cap" style="font-size:15px;font-weight:700">YOU</text>
  </svg>
  <div v-click class="flex items-center gap-8">
    <svg class="dg" viewBox="0 0 90 20" style="width: 90px; flex: none">
      <defs>
        <marker id="arr-02b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
      </defs>
      <path d="M2 10 H86" class="dg-line" marker-end="url(#arr-02b)"/>
    </svg>
    <div class="text-center">
      <div class="i-ph-users-three-bold mx-auto" style="font-size: 7rem; color: var(--dm-navy)" />
      <div class="dg-cap-html mt-3">THE WHOLE COMPANY</div>
    </div>
  </div>
</div>

<div v-click class="text-center mt-8 text-5xl font-bold" style="color: var(--dm-purple)">Where do you start?</div>
