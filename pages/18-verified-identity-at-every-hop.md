---
layout: default
outline: 18
tag: Access and identity
atlas: true
---

# Every hop checks <span class="dm-accent">who's calling</span>

<!--
Here's the Atlas picture from earlier. The researcher's token travels this whole path. No step trusts the previous one blindly.

[click] Teams signs the researcher in.

[click] The gateway checks the token before anything reaches the agent.

[click] The agent calls the retrieval API and sends both identities: its own, and the researcher's token. So the API sees who is asking, and through which agent.

[click] And the retrieval API asks document authorisation, a separate service, to check once more, per document: it narrows the search before it runs and checks every result after. The agent never talks to it directly. If one check is skipped by mistake, the next one still says no.
-->

<svg class="dg" viewBox="0 0 860 340">
  <defs>
    <marker id="arr-16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-dim">
  <g>
    <circle cx="20" cy="100" r="7" class="dg-line"/>
    <path d="M20 107 V124 M9 113 H31 M20 124 L11 138 M20 124 L29 138" class="dg-line"/>
    <text x="20" y="156" text-anchor="middle" class="dg-note" style="font-size:13px">Actor</text>
    <g class="dg-group"><rect x="44" y="70" width="122" height="96" rx="6"/></g>
    <text x="54" y="88" class="dg-cap">CLIENT</text>
    <g class="dg-node">
      <rect x="54" y="100" width="102" height="40" rx="3"/>
      <text x="105" y="117" text-anchor="middle" style="font-size:14px">Teams /</text>
      <text x="105" y="133" text-anchor="middle" style="font-size:14px">Copilot 365</text>
    </g>
    <text x="105" y="160" text-anchor="middle" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">ENTRYPOINT</text>
    <path d="M34 120 H52" class="dg-line" marker-end="url(#arr-16)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="184" y="70" width="212" height="96" rx="6"/></g>
    <text x="194" y="88" class="dg-cap">INGRESS</text>
    <g class="dg-node">
      <rect x="194" y="100" width="90" height="40" rx="3"/>
      <text x="239" y="117" text-anchor="middle" style="font-size:14px">API</text>
      <text x="239" y="133" text-anchor="middle" style="font-size:14px">gateway</text>
      <rect x="296" y="100" width="90" height="40" rx="3"/>
      <text x="341" y="125" text-anchor="middle" style="font-size:14px">Firewall</text>
    </g>
    <path d="M156 120 H192" class="dg-line" marker-end="url(#arr-16)"/>
    <path d="M284 120 H294" class="dg-line" marker-end="url(#arr-16)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="414" y="70" width="286" height="160" rx="6"/></g>
    <text x="424" y="88" class="dg-cap">AGENT</text>
    <text x="690" y="88" text-anchor="end" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">ORCHESTRATION</text>
    <g class="dg-solid">
      <rect x="424" y="100" width="266" height="40" rx="3"/>
      <text x="557" y="125" text-anchor="middle" style="font-size:14px">Agent orchestration</text>
    </g>
    <g class="dg-group"><rect x="718" y="70" width="142" height="96" rx="6"/></g>
    <text x="728" y="88" class="dg-cap">MODEL</text>
    <g class="dg-node">
      <rect x="728" y="100" width="122" height="40" rx="3"/>
      <text x="789" y="125" text-anchor="middle" style="font-size:14px">LLM endpoints</text>
    </g>
    <text x="789" y="160" text-anchor="middle" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">LLM</text>
    <path d="M386 120 H422" class="dg-line" marker-end="url(#arr-16)"/>
    <path d="M692 120 H726" class="dg-line" marker-start="url(#arr-16)" marker-end="url(#arr-16)"/>
  </g>
  <g>
    <text x="424" y="162" class="dg-cap">TOOL</text>
    <g class="dg-node">
      <rect x="424" y="170" width="266" height="36" rx="3"/>
      <text x="557" y="193" text-anchor="middle" style="font-size:14px">Retrieval API</text>
    </g>
    <path d="M557 140 V168" class="dg-line" marker-end="url(#arr-16)"/>
    <g class="dg-group"><rect x="718" y="176" width="142" height="62" rx="6"/></g>
    <text x="728" y="194" class="dg-cap">ACCESS CONTROL</text>
    <g class="dg-node">
      <rect x="728" y="200" width="122" height="30" rx="3"/>
      <text x="789" y="220" text-anchor="middle" style="font-size:13px">Document AuthZ</text>
    </g>
    <path d="M692 188 H709 V215 H726" fill="none" class="dg-line" marker-start="url(#arr-16)" marker-end="url(#arr-16)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="150" y="246" width="122" height="94" rx="6"/></g>
    <text x="160" y="264" class="dg-cap">OBSERVABILITY</text>
    <g class="dg-group"><rect x="284" y="246" width="332" height="94" rx="6"/></g>
    <text x="294" y="264" class="dg-cap">DATA LAYER</text>
    <g class="dg-node">
      <rect x="160" y="272" width="102" height="40" rx="3"/>
      <text x="211" y="297" text-anchor="middle" style="font-size:14px">Agent tracing</text>
      <rect x="294" y="272" width="96" height="40" rx="3"/>
      <text x="342" y="297" text-anchor="middle" style="font-size:14px">State</text>
      <rect x="424" y="272" width="86" height="40" rx="3"/>
      <text x="467" y="297" text-anchor="middle" style="font-size:14px">Vectors</text>
      <rect x="520" y="272" width="86" height="40" rx="3"/>
      <text x="563" y="297" text-anchor="middle" style="font-size:14px">Raw data</text>
    </g>
    <text x="211" y="334" text-anchor="middle" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">MONITORING</text>
    <path d="M298 320 H386" stroke="#080635" stroke-width="1"/><text x="342" y="334" text-anchor="middle" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">MEMORY</text>
    <path d="M428 320 H602" stroke="#080635" stroke-width="1"/><text x="515" y="334" text-anchor="middle" class="dg-cap" style="fill:var(--dm-navy);font-size:13px;font-weight:700">KNOWLEDGE</text>
    <path d="M424 134 H405 V228 H342 V244" fill="none" class="dg-line" marker-end="url(#arr-16)"/>
    <path d="M342 228 H211 V244" fill="none" class="dg-line" marker-end="url(#arr-16)"/>
    <path d="M467 206 V270" class="dg-line" marker-end="url(#arr-16)"/>
    <path d="M563 206 V270" class="dg-line" marker-end="url(#arr-16)"/>
  </g>
  </g>
  <!-- legend + keys: one per click, each on the box the speaker names -->
  <g v-click><g class="dg-key" transform="translate(54 100)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
    <g class="dg-key" transform="translate(30 222)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
    <text x="48" y="227" style="font-size:14px">= identity check</text></g>
  <g v-click class="dg-key" transform="translate(194 100)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <g v-click><g class="dg-key" transform="translate(650 170)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
    <g class="dg-key" transform="translate(676 170)"><circle r="10"/><circle cx="0" cy="-3" r="3" style="fill:#fff"/><path d="M-6 6 a6 5 0 0 1 12 0"/></g>
    <g class="dg-key" transform="translate(30 196)"><circle r="10"/><circle cx="0" cy="-3" r="3" style="fill:#fff"/><path d="M-6 6 a6 5 0 0 1 12 0"/></g>
    <text x="48" y="201" style="font-size:14px">= acts for the user</text></g>
  <g v-click class="dg-key" transform="translate(850 200)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
</svg>
