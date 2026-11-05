---
layout: default
outline: 10
tag: Intro
atlas: true
---

# Atlas only reads, <span class="dm-accent">yours might do more</span>

<!--
That was Atlas, the way it really runs. Now three agents on one picture, one slide each, and the same three questions for each: what can it reach, how much freedom does it have, what extra risk comes with that. Atlas first, because it's real.

[click] A user talks to an agent loop, and the loop asks an LLM what to do next.

[click] To do anything, the agent uses tools. Atlas has two: it searches documents, and it asks the data questions in SQL.

[click] And those tools touch the documents and the data, read-only, and nothing else. Think of a librarian: she fetches whatever you ask for, but she can't rewrite the books.

[click] That is the least freedom an agent can have: it only picks from tools that read. This is one scale, and it's the same on the next two slides, so keep an eye on the marker.

[click] So the risk Atlas adds is small and specific: it shows a document to the wrong person.
-->

<div class="flex items-center gap-4">
  <div class="i-ph-books-bold text-5xl" style="color: var(--dm-purple)" />
  <div class="text-3xl font-bold">Atlas</div>
  <div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; letter-spacing: 0.14em; font-size: 15px; color: var(--dm-purple)">READS</div>
</div>

<svg class="dg" viewBox="0 0 860 180">
  <defs><marker id="arr-10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g v-click>
    <circle cx="20" cy="82" r="7" class="dg-line"/>
      <path d="M20 89 V106 M9 95 H31 M20 106 L11 120 M20 106 L29 120" class="dg-line"/>
      <text x="20" y="138" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>
      <path d="M36 100 H58" class="dg-line" marker-end="url(#arr-10)"/>
      <g class="dg-solid"><rect x="60" y="78" width="130" height="44" rx="3"/><text x="125" y="105" text-anchor="middle" style="font-size:14px">Agent loop</text></g><g class="dg-node"><rect x="60" y="12" width="130" height="38" rx="3"/><text x="125" y="36" text-anchor="middle" style="font-size:14px">LLM</text></g>
      <path d="M125 52 V76" class="dg-line" marker-start="url(#arr-10)" marker-end="url(#arr-10)"/>
  </g>
  <g v-click>
    <g class="dg-group"><rect x="240" y="20" width="270" height="150" rx="6"/></g><text x="250" y="36" class="dg-cap">TOOLS</text>
    <path d="M190 100 H238" class="dg-line" marker-end="url(#arr-10)"/>
  </g>
  <g v-click>
    <g class="dg-group"><rect x="560" y="20" width="300" height="150" rx="6"/></g><text x="570" y="36" class="dg-cap">WHAT THEY TOUCH</text>
    <g class="dg-node"><rect x="252" y="44" width="246" height="40" rx="3"/><text x="375.0" y="69.0" text-anchor="middle" style="font-size:14px">Search documents</text></g><path d="M498 64 H570" class="dg-line" marker-end="url(#arr-10)"/><g class="dg-node"><rect x="572" y="44" width="276" height="40" rx="3"/><text x="710.0" y="69.0" text-anchor="middle" style="font-size:14px">Documents</text></g>
    <g class="dg-node"><rect x="252" y="110" width="246" height="40" rx="3"/><text x="375.0" y="135.0" text-anchor="middle" style="font-size:14px">Query data in SQL</text></g><path d="M498 130 H570" class="dg-line" marker-end="url(#arr-10)"/><g class="dg-node"><rect x="572" y="110" width="276" height="40" rx="3"/><text x="710.0" y="135.0" text-anchor="middle" style="font-size:14px">Data, read-only</text></g>
  </g>
</svg>

<svg class="dg" viewBox="0 0 860 110">
  
  <g v-click><text x="0" y="10" class="dg-cap">FREEDOM</text><path d="M0 30 H852" class="dg-line" style="stroke:var(--dm-muted)" marker-end="url(#arr-10)"/><circle cx="130" cy="30" r="11" style="fill:var(--dm-purple)"/><circle cx="430" cy="30" r="8" style="fill:#fff;stroke:var(--dm-muted);stroke-width:1.5"/><circle cx="730" cy="30" r="8" style="fill:#fff;stroke:var(--dm-muted);stroke-width:1.5"/><text x="130" y="62" text-anchor="middle" style="font-size:16px;font-weight:700">Picks from read-only tools</text><text x="430" y="62" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">Picks from tools that change things</text><text x="730" y="62" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">Writes its own code</text></g><g v-click><text x="0" y="82" class="dg-cap">RISK</text><text x="130" y="102" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">Wrong person sees a document</text></g>
</svg>


