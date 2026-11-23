---
layout: default
outline: 3
tag: 'Intro'
clicks: 4
---

# What production <span class="dm-accent">adds</span>

<!--
Remember the loop on your laptop? It gets a box of its own: orchestration. It calls the LLM, and it calls the tools. That's what you built.

[click] In production, thousands of people need a way in: an entrypoint, where they talk to it.

[click] It needs the company's knowledge; a memory, so it remembers what you asked yesterday; and monitoring, so you can see what it did.

[click] And its tools can now reach real systems outside the agent: a shared drive, a ticketing system. Some only read there. Some change things.

[click] Now look at the model. It is one box. Everything around it is engineering, about 80% of the work. None of it is fancy, and all of it is required.
-->

<DmMap uid="03" :step="Math.min($clicks, 3)" style="width: 80%; margin: 0.6rem auto 0; display: block">
  <rect v-show="$clicks >= 4" x="34" y="-18" width="584" height="368" rx="18" style="fill:#543edc;fill-opacity:0.06;stroke:#543edc;stroke-width:2;stroke-dasharray:7 5"/>
  <rect v-show="$clicks >= 4" x="692" y="140" width="156" height="70" rx="8" style="fill:none;stroke:#543edc;stroke-width:3"/>
</DmMap>

<div class="text-center text-2xl font-bold mt-5" :style="{ color: 'var(--dm-purple)', opacity: $clicks >= 4 ? 1 : 0, transition: 'opacity 0.3s' }">The model is one box. The rest is engineering.</div>
