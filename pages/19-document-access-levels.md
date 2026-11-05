---
layout: default
outline: 19
tag: Access and identity
clicks: 3
atlas: true
---

# Yes or no is too blunt <span class="dm-accent">for documents</span>

<!--
For documents, allowed or denied isn't enough. Take one salary report. In Atlas, the same document gives three answers, depending on who asks.

[click] The payroll team gets full access: the whole document.

[click] HR managers get metadata only: they see that the report exists, who wrote it and when, so they know who to ask.

[click] Everyone else gets no access: for them, the report doesn't exist. The rules combine who you are with what the document is, and business owners write them, not engineers. These three levels are Atlas's choice, not a standard. Your domain may need other levels, so design them with the business.
-->

<style>
.dm-level {
  background: var(--dm-surface);
  border-radius: 8px;
  padding: 28px 20px 22px;
  text-align: center;
  height: 100%;
}
.dm-level-rule {
  margin-top: 22px;
  padding-top: 16px;
  border-top: 1px solid var(--dm-lilac);
}
.dm-level-cap {
  font-family: ui-monospace, Menlo, monospace;
  font-size: 12px;
  letter-spacing: 0.14em;
  color: var(--dm-purple);
}
.dm-pill {
  display: inline-block;
  padding: 1px 8px;
  border-radius: 4px;
  font-family: ui-monospace, Menlo, monospace;
  font-size: 0.8em;
  font-weight: 700;
  letter-spacing: 0.06em;
  color: var(--dm-navy);
}
.dm-pill--full { background: var(--dm-green); }
.dm-pill--meta { background: var(--dm-yellow); }
.dm-pill--none { background: var(--dm-coral); }
</style>

<div class="grid grid-cols-3 gap-6 mt-14 mx-auto" style="width: 860px">
  <div v-click>
    <div class="dm-level">
      <div class="i-ph-file-text-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
      <div class="mt-4 text-2xl font-bold">Full access</div>
      <div class="mt-1" style="color: var(--dm-muted)">The whole document</div>
      <div class="dm-level-rule">
        <div class="dm-level-cap">EXAMPLE RULE</div>
        <div class="mt-2 text-lg">Payroll team has <span class="dm-pill dm-pill--full">FULL</span> access to salary reports</div>
      </div>
    </div>
  </div>
  <div v-click>
    <div class="dm-level">
      <div class="i-ph-file-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
      <div class="mt-4 text-2xl font-bold">Metadata only</div>
      <div class="mt-1" style="color: var(--dm-muted)">Title, author, date</div>
      <div class="dm-level-rule">
        <div class="dm-level-cap">EXAMPLE RULE</div>
        <div class="mt-2 text-lg">HR managers have <span class="dm-pill dm-pill--meta">METADATA</span> access to salary reports</div>
      </div>
    </div>
  </div>
  <div v-click>
    <div class="dm-level">
      <div class="i-ph-prohibit-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
      <div class="mt-4 text-2xl font-bold">No access</div>
      <div class="mt-1" style="color: var(--dm-muted)">Not in the results</div>
      <div class="dm-level-rule">
        <div class="dm-level-cap">EXAMPLE RULE</div>
        <div class="mt-2 text-lg">Everyone else has <span class="dm-pill dm-pill--none">NO ACCESS</span> to salary reports</div>
      </div>
    </div>
  </div>
</div>

<p v-after class="text-center mt-8" style="color: var(--dm-muted)">Atlas's levels. Define yours for your domain.</p>
