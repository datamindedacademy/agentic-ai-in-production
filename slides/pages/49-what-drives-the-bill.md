---
layout: default
outline: 49
tag: 'What does it cost?'
clicks: 4
---

# What drives the bill

<!--
You pay per token. Here a token is a small piece of a word, not the access token from before. Here is the one thing to see before anything else: every turn re-reads the whole conversation. Imagine reading a book where, every time you turn a page, you start again from page one. That is the agent loop.

[click] Turn 1 sends the instructions and the tool descriptions. Turn 2 sends all of that again, plus what turn 1 found.

[click] By turn 8 it carries everything from turns 1 to 7.

[click] And there are three prices, not one. Input the model has already read, the cached kind, is the cheapest. Then plain input. Output is the dearest token. So now the whole bill in four terms.

[click] Questions: how many people ask, how many times a day, and the scripts. Turns: how many model calls one question takes. Tokens per turn: input plus output. Price per token: what each kind costs. Multiply the four. Notice that turns count twice. Every extra turn is one more call, and it makes every later call longer, because it carries all the turns before it. That's why fewer turns is the biggest lever. Every slide in this section pulls on one of these four terms.
-->

<div v-click="4"><DmBill :lit="['questions', 'turns', 'tokens', 'price']" /></div>

<svg class="dg" viewBox="0 0 860 262" style="margin-top: 0.6rem">
  <defs><marker id="arr-50" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <line x1="50" y1="232" x2="600" y2="232" class="dg-line"/>
  <g v-for="t in 8" :key="t">
    <g v-click="t === 1 || t === 2 ? 1 : 2">
      <rect :x="60 + (t - 1) * 66" :y="232 - 50" width="46" height="50" fill="#080635"/>
      <rect v-if="t > 1" :x="60 + (t - 1) * 66" :y="232 - 50 - (t - 1) * 18" width="46" :height="(t - 1) * 18" fill="#cdd0d8"/>
      <rect :x="60 + (t - 1) * 66" :y="232 - 50 - (t - 1) * 18 - 18" width="46" height="18" fill="#543edc"/>
      <text :x="83 + (t - 1) * 66" y="250" text-anchor="middle" class="dg-note">Turn {{ t }}</text>
    </g>
    <rect v-click="3" :x="60 + (t - 1) * 66" :y="232 - 50 - (t - 1) * 18 - 18 - 8" width="46" height="8" fill="#ba3ddb"/>
  </g>
  <g v-click="1">
    <rect x="640" y="60" width="14" height="14" fill="#080635"/><text x="662" y="72">Instructions + tools</text>
    <rect x="640" y="88" width="14" height="14" fill="#cdd0d8"/><text x="662" y="100">History</text>
    <rect x="640" y="116" width="14" height="14" fill="#543edc"/><text x="662" y="128">New result</text>
  </g>
  <g v-click="3">
    <rect x="640" y="144" width="14" height="14" fill="#ba3ddb"/><text x="662" y="156">Output</text>
    <g class="dg-node">
      <rect x="640" y="184" width="78" height="20" rx="10"/><text x="679" y="198" text-anchor="middle" style="font-size:10px">Cached input</text>
      <rect x="724" y="180" width="58" height="28" rx="14"/><text x="753" y="198" text-anchor="middle" style="font-size:12px">Input</text>
    </g>
    <rect x="788" y="176" width="68" height="36" rx="18" fill="#ba3ddb"/><text x="822" y="199" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#fff">Output</text>
    <path d="M644 226 H852" class="dg-line" marker-end="url(#arr-50)"/>
    <text x="640" y="244" class="dg-cap">CHEAPER</text>
    <text x="856" y="244" text-anchor="end" class="dg-cap">DEARER</text>
  </g>
</svg>
