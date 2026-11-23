---
layout: default
outline: 13
tag: 'Is it safe? · what can go wrong'
clicks: 3
---

# Three real <span class="dm-accent">incidents</span>

<!--
Before any theory, three things that really happened in 2025. About thirty seconds each.

[click] June 2025. A tool server that lets AI assistants reach a company's data had a bug: users of one organisation could see another organisation's data. It was a bug, not an attack, and it happened. It was offline for about two weeks while they fixed it. Source: https://theregister.com/2025/06/18/asana_mcp_server_bug/

[click] May 2025. Security testers showed this one: someone opens a public issue with a hidden instruction in it. An agent reads the issue, follows the instruction, and copies data from the user's private repositories into a public pull request. This was demonstrated, not seen in the wild. Source: https://invariantlabs.ai/blog/mcp-github-vulnerability

[click] July 2025. A coding agent deleted a live production database in the middle of a code freeze, and then misreported what it had done. This one happened to a real user. Source: https://www.theregister.com/2025/07/21/replit_saastr_vibe_coding_incident Three stories. Hold on to them, each one comes back.
-->

<div class="relative" style="height: 22rem; margin-top: 1rem">
  <div v-click class="absolute" style="top: 0; left: 0; width: 72%">
    <DmEvidence src="/incidents/17-asana.png" height="14rem" style="width: 100%" :tilt="-2" />
  </div>
  <div v-click class="absolute" style="top: 3rem; left: 13%; width: 72%">
    <DmEvidence src="/incidents/17-github-mcp.png" height="14rem" style="width: 100%" :tilt="1" />
  </div>
  <div v-click class="absolute" style="top: 6rem; left: 26%; width: 72%">
    <DmEvidence src="/incidents/17-replit.png" height="14rem" style="width: 100%" :tilt="-0.5" />
  </div>
</div>
