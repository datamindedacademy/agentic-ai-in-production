---
layout: default
outline: 56
tag: 'What does it cost?'
clicks: 4
---

# The trade-offs

<!--
One idea: each lever lowers one term and can raise another. Pull one, and something else moves.

[click] Case one, routing against the cache. Same colours as before: lilac comes from the cache, navy is read fresh. Switch model in the middle of a conversation and the new model has never seen the book, so it reads all of it from page one at full price. A router that flips between two models on every turn pays that on every turn. Rule: route per conversation or per task, not per turn.

[click] Case two, sub-agents. They keep the main conversation short and can run on a cheaper model, but each one starts a book of its own, with its own instructions, tools and briefing, and none of that is cached. Rule: use a sub-agent when the work is big and the result is small.

[click] Case three, pruning the history. Pruning means dropping old tool results from the conversation. Every later turn gets shorter, but it changes the early pages, so the bookmark is lost and everything after it is read again once. Rule: prune rarely and in one go, not a little on every turn.

[click] So after pulling any lever, look at two numbers again: cost per question, and the share of the input that came from the cache.
-->

<DmBill :lit="[[], ['price'], ['tokens'], ['tokens', 'price'], []][$clicks]" />

<div class="grid mt-4" style="grid-template-columns: 1.7fr 1fr; gap: 2.2rem">
  <div>
    <template v-for="(c, n) in [
      { t: 'Case 1 · Route mid-chat', b: [[0,30],[30,10],[40,10],[50,10],[0,70],[70,10],[80,10],[90,10]], sub: false, cap: 'MODEL CHANGES', hit: 'FULL RE-READ', saves: 'a cheaper model', costs: 'the history read again at full price' },
      { t: 'Case 2 · Sub-agent', b: [[0,18],[12,8],[16,8],[20,8],[24,8],[28,8],[32,8],[36,8]], sub: true, cap: 'SUB-AGENTS', hit: 'EACH FROM ZERO', saves: 'a short main conversation', costs: 'each sub-agent starts from zero' },
      { t: 'Case 3 · Prune history', b: [[0,30],[30,10],[40,10],[50,10],[0,45],[45,10],[55,10],[65,10]], sub: false, cap: 'PRUNED', hit: 'READ AGAIN, ONCE', saves: 'shorter turns, every turn', costs: 'everything read again, once' },
    ]" :key="n">
      <div v-if="Math.min($clicks, 3) === n + 1" :class="$clicks === 4 ? 'dg-dim' : ''">
        <div class="font-bold text-lg">{{ c.t }}</div>
        <svg class="dg mt-1" viewBox="0 0 540 196">
          <line x1="0" y1="170" x2="540" y2="170" class="dg-line"/>
          <g v-for="(b, i) in c.b" :key="i">
            <rect :x="8 + i * 50" :y="170 - b[0] * 1.5" width="36" :height="b[0] * 1.5" fill="#cacdf9"/>
            <rect :x="8 + i * 50" :y="170 - (b[0] + b[1]) * 1.5" width="36" :height="b[1] * 1.5" fill="#080635"/>
          </g>
          <template v-if="c.sub">
            <rect v-for="i in 3" :key="'s' + i" :x="420 + (i - 1) * 42" y="95" width="30" height="75" fill="#080635"/>
            <text x="477" y="86" text-anchor="middle" style="font-size:11px;font-weight:700;fill:#fc6b51">{{ c.hit }}</text>
            <text x="477" y="188" text-anchor="middle" class="dg-cap" style="font-size:12px">{{ c.cap }}</text>
          </template>
          <template v-else>
            <text x="226" y="16" text-anchor="middle" style="font-size:11px;font-weight:700;fill:#fc6b51">{{ c.hit }}</text>
            <line x1="226" y1="22" x2="226" :y2="170 - (c.b[4][0] + c.b[4][1]) * 1.5 - 4" style="stroke:#fc6b51;stroke-width:1.5"/>
            <text x="226" y="188" text-anchor="middle" class="dg-cap" style="font-size:12px">{{ c.cap }}</text>
          </template>
        </svg>
        <div class="flex flex-col gap-1 mt-1">
          <div><span style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.1em; color: var(--dm-purple)">SAVES</span> {{ c.saves }}</div>
          <div><span style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.1em; color: var(--dm-purple)">COSTS</span> {{ c.costs }}</div>
        </div>
      </div>
    </template>
  </div>
  <div>
    <div v-click="1" class="flex gap-5 text-sm">
      <div class="flex items-center gap-2"><span style="display: inline-block; width: 14px; height: 14px; background: #cacdf9" /> from cache</div>
      <div class="flex items-center gap-2"><span style="display: inline-block; width: 14px; height: 14px; background: #080635" /> read fresh</div>
    </div>
    <div v-click="1" class="mt-5" style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">RULES</div>
    <div class="flex flex-col gap-2 mt-2">
      <div v-click="1" class="px-4 py-2 rounded-full font-bold" style="background: var(--dm-authentic); color: var(--dm-purple)">Route per task, not per turn.</div>
      <div v-click="2" class="px-4 py-2 rounded-full font-bold" style="background: var(--dm-authentic); color: var(--dm-purple)">Big work, small result.</div>
      <div v-click="3" class="px-4 py-2 rounded-full font-bold" style="background: var(--dm-authentic); color: var(--dm-purple)">Prune rarely, in one go.</div>
    </div>
    <div v-click="4" class="mt-4"><DmBanner tone="navy">Then measure again: cost per question, share of input from cache.</DmBanner></div>
  </div>
</div>
