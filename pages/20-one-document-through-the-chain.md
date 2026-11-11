---
layout: default
outline: 20
tag: 'Is it safe? · access'
practice: true
---

# One document through the <span class="dm-accent">whole chain</span>

<!--
Here's the production picture again. One user, one question, one document: a salary report, the same one we use next. Every step checks who's calling, and no step trusts the one before it blindly.

[click] The chat client signs the user in at the identity provider and gets the key card.

[click] The API gateway checks the card: the signature, the expiry, and that it's meant for this API.

[click] The agent passes the card along, together with its own identity. The model never sees either.

[click] The retrieval API checks both identities. The agent also shows its own badge, so the API knows which agent is asking for this user. This is where the user's identity stops.

[click] Last, the retrieval API asks the policy engine whether this user may see this document. How it decides comes next. The agent never talks to it directly. For this user the answer is no, and the report stays where it is. Like a hotel: every door reads the card itself, so one broken lock doesn't open the building.
-->

<p style="font-size: 1.15rem; font-weight: 700; color: var(--dm-navy); margin-top: -0.6rem">Every step checks who's calling</p>

<svg class="dg" viewBox="0 60 860 308">
  <defs>
    <marker id="arr-24" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
    <marker id="arrg-24" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#8a8aa3"/></marker>
    <marker id="arrp-24" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <g class="dg-dim s20-base">
  <g>
    <g transform="translate(22 108)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="22" y="134" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>
    <g class="dg-group"><rect x="44" y="70" width="380" height="96" rx="6"/></g>
    <text x="54" y="88" class="dg-cap">ENTRYPOINT</text>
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
    <path d="M36 112 H52" class="dg-line" marker-end="url(#arr-24)"/>
    <path d="M154 120 H182" class="dg-line" marker-end="url(#arr-24)"/>
    <path d="M284 120 H302" class="dg-line" marker-end="url(#arr-24)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="442" y="70" width="276" height="86" rx="6"/></g>
    <text x="452" y="88" class="dg-cap">ORCHESTRATION</text>
    <g class="dg-solid">
      <rect x="452" y="100" width="256" height="40" rx="3"/>
      <text x="580" y="125" text-anchor="middle" style="font-size:14px">Agent orchestration</text>
    </g>
    <g class="dg-node">
      <rect x="746" y="100" width="104" height="40" rx="3"/>
      <text x="798" y="125" text-anchor="middle" style="font-size:14px">LLM</text>
    </g>
    <path d="M414 120 H450" class="dg-line" marker-end="url(#arr-24)"/>
    <path d="M708 120 H744" class="dg-line" marker-start="url(#arr-24)" marker-end="url(#arr-24)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="442" y="176" width="276" height="76" rx="6"/></g>
    <text x="452" y="194" class="dg-cap">TOOLS AND ACTIONS</text>
    <g class="dg-node">
      <rect x="452" y="204" width="256" height="38" rx="3"/>
      <text x="580" y="228" text-anchor="middle" style="font-size:14px">Retrieval API</text>
    </g>
    <path d="M660 140 V202" class="dg-line" marker-end="url(#arr-24)"/>
    <g class="dg-node">
      <rect x="746" y="196" width="104" height="44" rx="3"/>
      <text x="798" y="215" text-anchor="middle" style="font-size:14px">Policy</text>
      <text x="798" y="231" text-anchor="middle" style="font-size:14px">engine</text>
    </g>
    <path d="M708 223 H744" class="dg-line" marker-start="url(#arr-24)" marker-end="url(#arr-24)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="442" y="272" width="276" height="62" rx="6"/></g>
    <text x="452" y="289" class="dg-cap">INTERNAL KNOWLEDGE</text>
    <g class="dg-node">
      <rect x="452" y="296" width="256" height="30" rx="3"/>
      <text x="464" y="316" style="font-size:13px">Documents and data</text>
    </g>
    <path d="M660 242 V294" class="dg-line" marker-end="url(#arr-24)"/>
    <g class="dg-group"><rect x="184" y="272" width="240" height="62" rx="6"/></g>
    <text x="194" y="289" class="dg-cap">MONITORING</text>
    <g class="dg-node">
      <rect x="194" y="296" width="220" height="30" rx="3"/>
      <text x="304" y="316" text-anchor="middle" style="font-size:14px">Tracing</text>
    </g>
    <path d="M452 140 H433 V311 H416" class="dg-line" style="stroke:#8a8aa3;stroke-dasharray:4 3" fill="none" marker-end="url(#arrg-24)"/>
  </g>
  </g>
  <!-- the salary report, in full strength from the start; on step 5 the answer is no and it stays locked -->
  <g :style="{ opacity: $clicks >= 5 ? 0.45 : 1 }" style="transition: opacity 0.3s">
    <path d="M600 299 h8 l4 4 v14 h-12 z" fill="#fff" :stroke="$clicks >= 5 ? '#b4b4c4' : '#543edc'" stroke-width="1.4"/>
    <text x="620" y="314" style="font-size:12.5px;font-weight:700">Salary report</text>
  </g>
  <g v-if="$clicks >= 5" transform="translate(604 296)"><path d="M-3 -3 v-3 a3 3 0 0 1 6 0 v3" fill="none" stroke="#fc6b51" stroke-width="1.6"/><rect x="-5" y="-3" width="10" height="8" rx="1.5" fill="#fc6b51"/></g>
  <!-- step 1: sign-in at the identity provider -->
  <g v-click>
    <g class="dg-node"><rect x="54" y="196" width="100" height="40" rx="3" style="stroke:var(--dm-muted)"/></g>
    <text x="104" y="213" text-anchor="middle" style="font-size:13px;fill:var(--dm-muted)">Identity</text>
    <text x="104" y="229" text-anchor="middle" style="font-size:13px;fill:var(--dm-muted)">provider</text>
    <path d="M104 142 V194" class="dg-line" style="stroke:#543edc;stroke-width:2.4" marker-start="url(#arrp-24)" marker-end="url(#arrp-24)"/>
    <g class="dg-key" transform="translate(130 181)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  </g>
  <!-- step 2 -->
  <g v-click>
    <path d="M154 120 H182" class="dg-line" style="stroke:#543edc;stroke-width:2.4" marker-end="url(#arrp-24)"/>
    <g class="dg-key" transform="translate(234 84)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  </g>
  <!-- step 3: the agent acts for the user -->
  <g v-click>
    <path d="M284 120 H302 M414 120 H450 M660 140 V202" class="dg-line" style="stroke:#543edc;stroke-width:2.4" marker-end="url(#arrp-24)"/>
    <g transform="translate(688 171)"><circle r="10" fill="#543edc"/><g transform="scale(0.5) translate(0 2)" fill="#fff"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></g>
  </g>
  <!-- step 4 -->
  <g v-click>
    <g class="dg-key" transform="translate(482 223)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
    <g transform="translate(510 223)"><circle r="10" fill="#543edc"/><g transform="scale(0.5) translate(0 2)" fill="#fff"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></g>
  </g>
  <!-- step 5 -->
  <g v-click>
    <path d="M708 223 H744" class="dg-line" style="stroke:#543edc;stroke-width:2.4" marker-start="url(#arrp-24)" marker-end="url(#arrp-24)"/>
    <rect x="746" y="196" width="104" height="44" rx="3" fill="none" stroke="#543edc" stroke-width="2.4"/>
    <text x="798" y="260" text-anchor="middle" class="dg-note" style="fill:#543edc;font-size:13px">question → <tspan style="fill:#fc6b51;font-weight:700;font-size:16px">no</tspan></text>
  </g>
  <!-- legend -->
  <g v-if="$clicks >= 1">
  <g class="dg-key" transform="translate(738 292)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <text x="754" y="296" class="dg-note" style="font-size:12px">identity check</text>
  </g>
  <g v-if="$clicks >= 3">
  <g transform="translate(738 318)"><circle r="10" fill="#543edc"/><g transform="scale(0.5) translate(0 2)" fill="#fff"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></g>
  <text x="754" y="322" class="dg-note" style="font-size:12px">acts for the user</text>
  </g>
</svg>

<div class="text-base text-center" style="color: var(--dm-muted); min-height: 1.6rem; margin-top: -0.2rem">
{{ ["", "Sign-in: the identity provider issues the key card", "API gateway: signature, expiry, meant for this API", "Agent: acts for the user and passes the card along. The model sees neither", "Retrieval API: checks the user's card and the agent's own badge. The user's identity stops here", "Policy engine: may this user see this document? No, the report stays put"][$clicks] }}
</div>

<style>
.s20-base .dg-node rect { stroke: #b4b4c4; }
.s20-base .dg-solid rect { fill: #b4b4c4; }
.s20-base text { fill: var(--dm-muted); }
.s20-base .dg-cap { fill: #b4b4c4; }
</style>
