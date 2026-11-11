---
layout: default
outline: 33
tag: 'Is it safe? · attackers and power'
clicks: 4
---

# Freedom versus containment

<!--
Now the power. One question: who wrote what runs?

[click] A tool we wrote. The agent only picks the arguments, and the checks live inside the tool. When our agent shares, it calls share with a document and some people; the document system says no to the rest.

[click] A query it writes. The agent composes the request, and we limit what the database will accept. That is our agent today, writing SQL. Notice the order differs from the three stages we used before. There the question was what it can change; here it's how much of what runs the agent wrote itself. A free-form query can reach far more data than a share button.

[click] Code it writes. The agent writes the whole program, and only the place it runs in can hold it. That is the Python reports.

[click] Each step up buys more freedom, and each one needs a stronger box. That's the trade-off from the start of this part. Like a restaurant: a set menu, ordering à la carte, or letting the guest into the kitchen. The more the guest decides, the closer you watch the kitchen. A skill is instructions, not power: it still runs through one of these three steps. Step one you already saw in the access part, the sharing API. The next two slides are steps two and three.
-->

<p class="mt-2 mb-0 font-bold" style="font-size: 1.4rem; color: var(--dm-navy)">Who wrote what runs?</p>

<div class="flex items-end gap-4">
  <div class="flex-1 flex flex-col" style="margin-bottom: 0rem; opacity: 0; transition: opacity 0.3s" :style="{ opacity: $clicks >= 1 ? 1 : 0 }">
    <div class="px-5 py-4 rounded-t-lg" style="background: var(--dm-surface)">
      <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.14em; color: var(--dm-purple)">STEP 1</div>
      <div class="font-bold mt-1" style="font-size: 1.4rem">A tool we wrote</div>
      <div class="mt-2 flex items-center gap-2" style="color: var(--dm-muted); font-size: 1.05rem"><div class="i-ph-share-network-bold text-xl" style="color: var(--dm-purple)" />share(document, people)</div>
    </div>
    <div class="px-5 font-bold" style="padding-block: 0.75rem; background: var(--dm-navy); color: #fff">Checks inside the tool</div>
  </div>
  <div class="flex-1 flex flex-col" style="margin-bottom: 2rem; opacity: 0; transition: opacity 0.3s" :style="{ opacity: $clicks >= 2 ? 1 : 0 }">
    <div class="px-5 py-4 rounded-t-lg" style="background: var(--dm-surface)">
      <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.14em; color: var(--dm-purple)">STEP 2</div>
      <div class="font-bold mt-1" style="font-size: 1.4rem">A query it writes</div>
      <div class="mt-2 flex items-center gap-2" style="color: var(--dm-muted); font-size: 1.05rem"><div class="i-ph-magnifying-glass-bold text-xl" style="color: var(--dm-purple)" />SQL</div>
    </div>
    <div class="px-5 font-bold" style="padding-block: 1.5rem; background: var(--dm-navy); color: #fff">Locks around the database</div>
  </div>
  <div class="flex-1 flex flex-col" style="margin-bottom: 4rem; opacity: 0; transition: opacity 0.3s" :style="{ opacity: $clicks >= 3 ? 1 : 0 }">
    <div class="px-5 py-4 rounded-t-lg" style="background: var(--dm-surface)">
      <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.7rem; letter-spacing: 0.14em; color: var(--dm-purple)">STEP 3</div>
      <div class="font-bold mt-1" style="font-size: 1.4rem">Code it writes</div>
      <div class="mt-2 flex items-center gap-2" style="color: var(--dm-muted); font-size: 1.05rem"><div class="i-ph-terminal-window-bold text-xl" style="color: var(--dm-purple)" />A Python report</div>
    </div>
    <div class="px-5 font-bold" style="padding-block: 2.5rem; background: var(--dm-navy); color: #fff">A sandbox around everything</div>
  </div>
</div>

<div class="mt-2 flex items-center gap-3 pr-16" :style="{ opacity: $clicks >= 4 ? 1 : 0, transition: 'opacity 0.3s' }">
  <div class="flex-1" style="height: 3px; background: var(--dm-purple)" />
  <div class="i-ph-arrow-right-bold text-2xl" style="color: var(--dm-purple); margin-left: -1.2rem" />
  <div class="font-bold" style="color: var(--dm-purple)">More freedom, stronger box</div>
</div>
