---
layout: default
outline: 32
tag: Scale and cost
---

# Nobody notices a running tap <span class="dm-accent">until the bill arrives</span>

<!--
Load isn't only a reliability problem. It's a money problem, and a quiet one.

[click] A script sends 10,000 questions overnight.

[click] Or an agent gets stuck retrying a failing tool, 200 times, politely, all night. Both burn money and produce nothing. OWASP calls it unbounded consumption; the nickname is denial of wallet.

[click] The fix is boring: every loop gets a step limit, every user gets a budget.
-->

<div class="grid grid-cols-2 gap-8 mt-16">
  <div v-click>
    <div :class="$clicks > 1 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
      <DmCard header="A script" tone="navy">
        <div class="text-2xl py-3"><span v-mark.circle.purple="1" class="px-2 mx-1">10,000</span> questions overnight</div>
      </DmCard>
    </div>
  </div>
  <div v-click>
    <DmCard header="A loop" tone="navy">
      <div class="text-2xl py-3"><span v-mark.circle.purple="2" class="px-2 mx-1">200</span> retries of a failing tool</div>
    </DmCard>
    <div class="dm-eyebrow dg-cap mt-3">DENIAL OF WALLET</div>
  </div>
</div>

<div v-click class="mt-10">
<DmBanner tone="violet">Every loop needs a step limit, every user needs a budget.</DmBanner>
</div>
