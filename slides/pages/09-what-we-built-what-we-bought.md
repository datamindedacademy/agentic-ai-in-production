---
layout: default
outline: 9
tag: 'Build or buy'
practice: true
clicks: 2
---

# What we built, <span class="dm-accent">what we bought</span>

<!--
So what did we do, with the three tests?

[click] We bought the entrypoint, a chat client [the speaker names the product here], and the LLM. Neither makes a difference to the employees, and switching later is cheap: a two-way door. Yes, every sensitive document passes through the LLM. [speaker: why buying it was acceptable here, for example the contract terms on where the data stays and whether it is used for training.]

[click] We built the orchestration, the knowledge layer and the tools. That is where the value for the employees is, and it is where the sensitive documents flow, so we want it in our hands. Outside systems: none yet, this agent only reads. [speaker: whether memory and monitoring were built or bought.] Today you could buy even more of what sits around it; we'll meet those pieces in the next hour. So: build only what your users need.
-->

<div class="flex items-center gap-6 mt-4">
<DmMap uid="12" dim style="width: 76%; flex: none">
  <g v-click>
    <g v-for="n in [[50, 148, 140, 'Entrypoint'], [700, 148, 140, 'LLM']]" :key="n[3]">
      <rect :x="n[0]" :y="n[1]" :width="n[2]" height="54" rx="3" style="fill:#fff;stroke:#543edc;stroke-width:2.5"/>
      <text :x="n[0] + n[2] / 2" :y="n[1] + 33" text-anchor="middle" style="font-size:17px;font-weight:700">{{ n[3] }}</text>
    </g>
    <g v-for="p in [[120, 148], [770, 148]]" :key="p[0]" :transform="`translate(${p[0]} ${p[1]})`">
      <rect x="-40" y="-14" width="80" height="28" rx="14" style="fill:#fff;stroke:#543edc;stroke-width:1.6"/>
      <text x="0" y="5" text-anchor="middle" style="font-size:15px;font-weight:700;letter-spacing:0.1em;fill:#543edc">BUY</text>
    </g>
    <text x="120" y="224" text-anchor="middle" class="dg-note" style="font-size:19px">chat client</text>
  </g>
  <g v-click>
    <g v-for="n in [[300, 148, 220, 'Orchestration'], [220, 4, 170, 'Internal knowledge'], [430, 4, 170, 'Tools and actions']]" :key="n[3]">
      <rect :x="n[0]" :y="n[1]" :width="n[2]" height="54" rx="3" :style="n[3] === 'Orchestration' ? 'fill:#080635;stroke:#080635;stroke-width:2.5' : 'fill:#fff;stroke:#080635;stroke-width:2.5'"/>
      <text :x="n[0] + n[2] / 2" :y="n[1] + 33" text-anchor="middle" :style="`font-size:17px;font-weight:700;fill:${n[3] === 'Orchestration' ? '#fff' : '#080635'}`">{{ n[3] }}</text>
    </g>
    <g v-for="p in [[410, 148], [305, 4], [515, 4]]" :key="p[0]" :transform="`translate(${p[0]} ${p[1]})`">
      <rect x="-40" y="-14" width="80" height="28" rx="14" style="fill:#080635;stroke:#fff;stroke-width:1.6"/>
      <text x="0" y="5" text-anchor="middle" style="font-size:15px;font-weight:700;letter-spacing:0.1em;fill:#fff">BUILD</text>
    </g>
    <text x="765" y="82" text-anchor="middle" class="dg-note" style="font-size:19px">none yet</text>
  </g>
</DmMap>
<div class="flex flex-col gap-7" style="flex: 1">
  <template v-for="(q, i) in [
    ['i-ph-star-bold', 'Difference', 2],
    ['i-ph-lock-key-bold', 'Sensitive data', 2],
    ['i-ph-door-open-bold', 'Switching', 1],
  ]" :key="i">
    <div class="flex items-center gap-3" :style="{ color: $clicks >= q[2] ? 'var(--dm-purple)' : 'var(--dm-muted)', opacity: $clicks > q[2] ? 0.5 : $clicks === q[2] ? 1 : 0.4, transition: 'all 0.3s' }">
      <div :class="q[0]" class="text-4xl shrink-0" /><div class="text-lg font-bold">{{ q[1] }}</div>
    </div>
  </template>
</div>
</div>
