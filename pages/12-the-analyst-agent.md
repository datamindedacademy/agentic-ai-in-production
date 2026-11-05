---
layout: default
outline: 12
tag: Intro
agent: analyst
---

# Let it write code, and <span class="dm-accent">anything goes</span>

<!--
One more step, and it's the big one. The analyst agent answers questions about company data. Loading the data is a tool we wrote, like before.

[click] The new part: it writes Python and runs it, right away. A tool can only do what we built it to do. This one writes its own tool, and what that tool can reach is whatever code can reach. Think of a contractor who brings his own tools and your keys to the building.

[click] That's the most freedom: it writes its own code.

[click] So the extra risk: its code can do anything code can, like read any file or call any address. This agent comes back at slide 57, when the question becomes what happens if the agent writes its own code. That's the picture from Atlas to here: more freedom, more risk. One thing about the pills: a slide with the Atlas pill is what we did in Atlas, a grey pill is a borrowed agent, and no pill means it applies to any agent, including yours. How much power to give an agent is one of the questions we designed for, so let's look at all of them.
-->

<div class="flex items-center gap-4">
  <div class="i-ph-terminal-window-bold text-5xl" style="color: var(--dm-purple)" />
  <div class="text-3xl font-bold">Analyst agent</div>
  <div class="dg-cap" style="font-family: ui-monospace, Menlo, monospace; letter-spacing: 0.14em; font-size: 15px; color: var(--dm-purple)">RUNS CODE</div>
</div>

<svg class="dg" viewBox="0 0 860 180">
  <defs><marker id="arr-12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
  <g class="dg-dim">
    <circle cx="20" cy="82" r="7" class="dg-line"/>
      <path d="M20 89 V106 M9 95 H31 M20 106 L11 120 M20 106 L29 120" class="dg-line"/>
      <text x="20" y="138" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>
      <path d="M36 100 H58" class="dg-line" marker-end="url(#arr-12)"/>
      <g class="dg-solid"><rect x="60" y="78" width="130" height="44" rx="3"/><text x="125" y="105" text-anchor="middle" style="font-size:14px">Agent loop</text></g><g class="dg-node"><rect x="60" y="12" width="130" height="38" rx="3"/><text x="125" y="36" text-anchor="middle" style="font-size:14px">LLM</text></g>
      <path d="M125 52 V76" class="dg-line" marker-start="url(#arr-12)" marker-end="url(#arr-12)"/><g class="dg-group"><rect x="240" y="20" width="270" height="150" rx="6"/></g><text x="250" y="36" class="dg-cap">TOOLS</text>
    <path d="M190 100 H238" class="dg-line" marker-end="url(#arr-12)"/><g class="dg-group"><rect x="560" y="20" width="300" height="150" rx="6"/></g><text x="570" y="36" class="dg-cap">WHAT THEY TOUCH</text>
    <g class="dg-node"><rect x="252" y="44" width="246" height="40" rx="3"/><text x="375.0" y="69.0" text-anchor="middle" style="font-size:14px">Load dataset</text></g><path d="M498 64 H570" class="dg-line" marker-end="url(#arr-12)"/><g class="dg-node"><rect x="572" y="44" width="276" height="40" rx="3"/><text x="710.0" y="69.0" text-anchor="middle" style="font-size:14px">Company data</text></g>
  </g>
  <g v-click>
    <g class="dg-node"><rect x="252" y="110" width="246" height="40" rx="3" style="fill:#e9edff;stroke-width:2;stroke-dasharray:6 4"/><text x="375.0" y="127" text-anchor="middle" style="font-size:14px">Writes and runs Python</text><text x="375.0" y="142" text-anchor="middle" style="font-size:11px;fill:var(--dm-muted)">writes its own tool</text></g><path d="M498 130 H570" class="dg-line" marker-end="url(#arr-12)"/><g class="dg-node"><rect x="572" y="110" width="276" height="40" rx="3" style="fill:#e9edff;stroke-width:2"/><text x="710.0" y="135.0" text-anchor="middle" style="font-size:14px">Files, network, anything</text></g>
  </g>
</svg>

<svg class="dg" viewBox="0 0 860 110">
  
  <g class="dg-dim"><text x="0" y="10" class="dg-cap">FREEDOM</text><path d="M0 30 H852" class="dg-line" style="stroke:var(--dm-muted)" marker-end="url(#arr-12)"/><circle cx="130" cy="30" r="8" style="fill:var(--dm-muted)"/><circle cx="430" cy="30" r="8" style="fill:var(--dm-muted)"/><circle cx="730" cy="30" r="8" style="fill:#fff;stroke:var(--dm-muted);stroke-width:1.5"/><text x="130" y="62" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">Picks from read-only tools</text><text x="430" y="62" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">Picks from tools that change things</text><text x="0" y="82" class="dg-cap">EXTRA RISK</text><text x="130" y="102" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">Wrong person sees a document</text><text x="430" y="102" text-anchor="middle" style="font-size:14px;fill:var(--dm-muted)">Wrong order paid, money gone</text></g>
  <g v-click><path d="M430 30 H730" style="stroke:var(--dm-purple);stroke-width:3"/><circle cx="730" cy="30" r="11" style="fill:var(--dm-purple)"/><text x="730" y="62" text-anchor="middle" style="font-size:16px;font-weight:700">Writes its own code</text></g>
  <g v-click><text x="730" y="102" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--dm-coral)">Its code can do anything</text></g>
</svg>


