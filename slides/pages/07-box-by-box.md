---
layout: default
outline: 7
tag: 'Build or buy'
clicks: 3
---

# Box <span class="dm-accent">by box</span>

<!--
How do you pick, box by box? Three tests.

[click] Does it make a meaningful difference? If your users would notice it, and nobody sells it the way you need it, build. If it is the same for everybody, buy.

[click] How sensitive is the data that flows through it? A box that only sees the public handbook can live anywhere. A box that sees salary data, you want in your own hands, or at least under your own control.

[click] What does it cost to switch later? That is the door test: a choice you can undo cheaply is a two-way door, so buy and move on. A one-way door deserves the thinking. Let me show you on the agent we'll follow all session.
-->

<div class="grid grid-cols-3 gap-8 mt-24">
  <template v-for="(c, i) in [
    ['i-ph-star-bold', 'Does it make a difference?', 'Users notice it → build'],
    ['i-ph-lock-key-bold', 'How sensitive is the data?', 'More sensitive → more control'],
  ]" :key="i">
    <div v-click><div :class="$clicks > i + 1 ? 'dg-dim' : ''" class="text-center">
      <div :class="c[0]" class="text-7xl mx-auto" style="color: var(--dm-purple)" />
      <div class="mt-4 text-2xl font-bold" style="text-wrap: balance">{{ c[1] }}</div>
      <div class="mt-2 text-xl" style="color: var(--dm-navy); opacity: 0.75">{{ c[2] }}</div>
    </div></div>
  </template>
  <div v-click class="text-center">
    <div class="grid grid-cols-2 mx-auto" style="width: 100%">
      <div v-for="d in [['i-ph-door-open-bold', 'i-ph-arrows-left-right-bold'], ['i-ph-door-bold', 'i-ph-arrow-right-bold']]" :key="d[0]" class="relative mx-auto">
        <div :class="d[0]" class="text-7xl" style="color: var(--dm-purple)" />
        <div class="absolute flex items-center justify-center" style="right: -1.1rem; bottom: -0.2rem; width: 2.6rem; height: 2.6rem; border-radius: 50%; background: var(--dm-navy)"><div :class="d[1]" class="text-2xl" style="color: #fff" /></div>
      </div>
    </div>
    <div class="mt-4 text-2xl font-bold" style="text-wrap: balance">What does switching cost?</div>
    <div class="grid grid-cols-2 mx-auto mt-2 text-xl" style="width: 100%; color: var(--dm-navy); opacity: 0.75; line-height: 1.3">
      <div>Undo cheaply<br>→ buy</div><div>Hard to undo<br>→ think</div>
    </div>
  </div>
</div>
