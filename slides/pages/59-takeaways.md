---
layout: values
outline: 59
tag: 'Wrap-up'
clicks: 5
---

# Takeaways

<!--
If you remember five things, they are the five you have already heard. Before anything else:

[click] Build or buy: "Build only what makes a difference. Buy the rest." Then make it good, is it safe?

[click] Access: "Identity travels with every call, the systems around the agent check it, and the agent never decides."

[click] Attackers and power: "Assume the model will be tricked one day: give it the least power that does the job, and put the control outside the model." Will it scale?

[click] "Set the target first, then open the tap on the whole path, and fix the first thing that breaks." And make it efficient, what does it cost?

[click] The bill: questions times turns times tokens times price. "Cap the first, cut the middle two, lower the last, and measure again after every change." Remember the 80%: most of this is old engineering, identity, load tests, a bill, pointed at a new kind of system. None of it is specific to the knowledge agent, and all of it is required.
-->

::badges::

<div class="tk">
  <div class="tk-cap" style="grid-column: 1; grid-row: 1">BUILD OR BUY</div>
  <div class="tk-cap" style="grid-column: 2 / 5; grid-row: 1">MAKE IT GOOD</div>
  <div class="tk-cap" style="grid-column: 5; grid-row: 1">MAKE IT EFFICIENT</div>
  <template v-for="(b, i) in [
    ['i-ph-scales-bold', 'What to build', 'Build what makes a difference'],
    ['i-ph-lock-key-bold', 'Access', 'Identity on every call; the agent never decides'],
    ['i-ph-shield-warning-bold', 'Attackers and power', 'Least power, control outside the model'],
    ['i-ph-gauge-bold', 'Scale', 'Target, whole path, first break'],
    ['i-ph-coins-bold', 'Cost', 'Cap, cut, lower, measure again'],
  ]" :key="i">
    <div v-click :style="{ gridColumn: i + 1, gridRow: 2 }"><div :class="$clicks > i + 1 ? 'dg-dim' : ''" class="tk-col">
      <DmIconBadge tone="dark" :icon="b[0]" :label="b[1]" />
      <div v-if="i === 4" class="tk-bill">QUESTIONS × TURNS<br/>× TOKENS × PRICE</div>
      <div class="tk-sub">{{ b[2] }}</div>
    </div></div>
  </template>
</div>

<style>
.tk { flex: 1; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); column-gap: 24px; row-gap: 22px; }
.tk-cap { white-space: nowrap; font-family: ui-monospace, Menlo, monospace; font-size: 12px; letter-spacing: 0.12em; color: var(--dm-purple); border-bottom: 1.5px solid var(--dm-purple); padding-bottom: 6px; }
.tk-col { text-align: center; }
.tk :deep(.dm-badge-circle) { width: 84px; height: 84px; }
.tk :deep(.dm-badge-icon) { width: 38px; height: 38px; }
.tk :deep(.dm-badge-label) { font-size: 16px; text-wrap: balance; padding: 0 6px; min-height: 2.6em; line-height: 1.25; display: flex; align-items: center; }
.tk-sub { font-size: 17px; font-weight: 600; line-height: 1.3; color: var(--dm-navy); text-wrap: balance; margin-top: 10px; }
.tk-bill { font-family: ui-monospace, Menlo, monospace; font-size: 11px; letter-spacing: 0.06em; line-height: 1.5; color: var(--dm-purple); margin-top: 6px; }
</style>
