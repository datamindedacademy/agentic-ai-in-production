---
layout: default
outline: 20
tag: Access and identity
clicks: 4
atlas: true
---

# Yes or no is too blunt <span class="dm-accent">for documents</span>

<!--
For documents, allowed or denied isn't enough. In Atlas a researcher can have

[click] full access,

[click] metadata only, which means they see that a report exists, who wrote it and when, so they know who to ask,

[click] or no access at all.

[click] The rules combine who you are with what the document is, for example "payroll employees get full access to salary reports". And business owners write the rules, not engineers.
-->

<div class="mt-8 mx-auto" style="width: 640px">
  <div v-click class="flex items-center gap-5 mb-5">
    <div class="i-ph-file-text-bold text-5xl" style="color: var(--dm-purple)" />
    <div><div class="text-xl font-bold">Full access</div><div style="color: var(--dm-muted)">The whole document</div></div>
  </div>
  <div v-click class="flex items-center gap-5 mb-5">
    <div class="i-ph-file-bold text-5xl" style="color: var(--dm-purple)" />
    <div><div class="text-xl font-bold">Metadata only</div><div style="color: var(--dm-muted)">Title, author, date</div></div>
  </div>
  <div v-click class="flex items-center gap-5 mb-5">
    <div class="i-ph-prohibit-bold text-5xl" style="color: var(--dm-purple)" />
    <div><div class="text-xl font-bold">No access</div></div>
  </div>
</div>

<div v-click class="mt-8 mx-auto" style="width: 640px">
<DmBanner tone="authentic" title="Rule">Payroll employees → full access → salary reports</DmBanner>
</div>
