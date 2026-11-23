---
layout: default
outline: 10
tag: 'Build or buy'
practice: true
clicks: 4
---

# The production <span class="dm-accent">architecture</span>

<!--
Here is the map again, the way the knowledge agent really runs, with what is inside each box. This is our baseline: every control in the next hour is added to this picture.

[click] An employee types in the chat client, and before the question reaches the agent it passes an API gateway, the one front door for every call, and a web application firewall, which filters out hostile requests.

[click] The agent orchestration calls the LLM.

[click] And its tool, a retrieval API. Before it returns a single document, it asks a separate policy engine: may this person see this? Think of a bouncer with the guest list. That is the tension from the knowledge agent, solved in one box. This agent only reads, so there is no outside system here.

[click] Underneath sit the documents and data, and on the side there's tracing. [speaker: why there is no memory box here, for example that every conversation starts fresh.] That's the whole agent. Back on the track: the first question, is it safe?
-->

<svg class="dg" viewBox="0 60 860 280" style="width: 96%; margin: 2.5rem auto 0; display: block">
  <defs>
    <marker id="arr-13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrg-13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#8a8aa3"/></marker>
  </defs>
  <g v-for="f in [[1, 44, 70, 380, 96, 54, 88, 'ENTRYPOINT'], [2, 442, 70, 276, 86, 452, 88, 'ORCHESTRATION'], [3, 442, 176, 276, 76, 452, 194, 'TOOLS AND ACTIONS'], [4, 442, 272, 276, 62, 452, 289, 'INTERNAL KNOWLEDGE'], [4, 184, 272, 240, 62, 194, 289, 'MONITORING']]" :key="f[7]" :style="{ opacity: $clicks >= f[0] ? 1 : 0.45, transition: 'opacity 0.3s' }">
    <g class="dg-group"><rect :x="f[1]" :y="f[2]" :width="f[3]" :height="f[4]" rx="6"/></g>
    <text :x="f[5]" :y="f[6]" class="dg-cap">{{ f[7] }}</text>
  </g>
  <g v-click>
    <g transform="translate(22 108)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="22" y="134" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>
    <g class="dg-node">
      <rect x="54" y="100" width="100" height="40" rx="3"/>
      <text x="104" y="125" text-anchor="middle" style="font-size:14px">Chat client</text>
      <rect x="184" y="100" width="100" height="40" rx="3"/>
      <text x="234" y="117" text-anchor="middle" style="font-size:14px">API</text>
      <text x="234" y="133" text-anchor="middle" style="font-size:14px">gateway</text>
      <rect x="304" y="100" width="110" height="40" rx="3"/>
      <text x="359" y="117" text-anchor="middle" style="font-size:13px">Web application</text>
      <text x="359" y="133" text-anchor="middle" style="font-size:13px">firewall</text>
    </g>
    <path d="M36 112 H52" class="dg-line" marker-end="url(#arr-13)"/>
    <path d="M154 120 H182" class="dg-line" marker-end="url(#arr-13)"/>
    <path d="M284 120 H302" class="dg-line" marker-end="url(#arr-13)"/>
  </g>
  <g v-click>
    <g class="dg-solid">
      <rect x="452" y="100" width="256" height="40" rx="3"/>
      <text x="580" y="125" text-anchor="middle" style="font-size:14px">Agent orchestration</text>
    </g>
    <g class="dg-node">
      <rect x="746" y="100" width="104" height="40" rx="3"/>
      <text x="798" y="125" text-anchor="middle" style="font-size:14px">LLM</text>
    </g>
    <path d="M414 120 H450" class="dg-line" marker-end="url(#arr-13)"/>
    <path d="M708 120 H744" class="dg-line" marker-start="url(#arr-13)" marker-end="url(#arr-13)"/>
  </g>
  <g v-click>
    <g class="dg-node">
      <rect x="452" y="204" width="256" height="38" rx="3"/>
      <text x="580" y="228" text-anchor="middle" style="font-size:14px">Retrieval API</text>
    </g>
    <path d="M660 140 V202" class="dg-line" marker-end="url(#arr-13)"/>
    <g class="dg-node">
      <rect x="746" y="196" width="104" height="44" rx="3"/>
      <text x="798" y="215" text-anchor="middle" style="font-size:14px">Policy</text>
      <text x="798" y="231" text-anchor="middle" style="font-size:14px">engine</text>
    </g>
    <path d="M708 223 H744" class="dg-line" marker-start="url(#arr-13)" marker-end="url(#arr-13)"/>
  </g>
  <g v-click>
    <g class="dg-node">
      <rect x="452" y="296" width="256" height="30" rx="3"/>
      <text x="580" y="316" text-anchor="middle" style="font-size:14px">Documents and data</text>
    </g>
    <path d="M660 242 V294" class="dg-line" marker-end="url(#arr-13)"/>
    <g class="dg-node">
      <rect x="194" y="296" width="220" height="30" rx="3"/>
      <text x="304" y="316" text-anchor="middle" style="font-size:14px">Tracing</text>
    </g>
    <path d="M452 140 H433 V311 H416" class="dg-line" style="stroke:#8a8aa3;stroke-dasharray:4 3" fill="none" marker-end="url(#arrg-13)"/>
  </g>
</svg>
