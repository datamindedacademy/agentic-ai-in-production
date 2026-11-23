---
layout: default
outline: 62
tag: 'Lab'
clicks: 2
---

# Three doors, one agent

<!--
Behind the three doors there is one agent. In the code a door is called a job: customer, complaint, rita. Every question goes to the same agent, with one long system prompt and four tools, from "how much is a large fries?" to the revenue of October. The tools read the frituur's world: a database and three documents.

[click] The agent works in a loop: the model picks a tool, reads the result, picks again, until it writes the answer. Every turn of that loop is a model call, and every model call is on the bill.

[click] One thing to remember for the exercises: the assistant gets the job, not the kind of question. Production knows which door a question came through. It does not know what the question is.
-->

<svg class="dg" viewBox="0 0 860 350" style="margin-top: 1rem">
  <defs>
    <marker id="arr-62" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-navy)"/></marker>
    <marker id="arr-62v" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:var(--dm-purple)"/></marker>
  </defs>
  <g v-for="(d, i) in [
      { icon: 'i-ph-chat-circle-text-bold', l: 'Website chat', job: 'job: customer' },
      { icon: 'i-ph-note-pencil-bold', l: 'Complaint form', job: 'job: complaint' },
      { icon: 'i-ph-storefront-bold', l: 'Rita and her staff', job: 'job: rita' },
    ]" :key="i" :transform="`translate(0 ${40 + i * 90})`">
    <rect width="230" height="60" rx="14" style="fill:#fff;stroke:var(--dm-purple);stroke-width:1.5"/>
    <foreignObject x="14" y="16" width="28" height="28"><div :class="d.icon" style="font-size:28px;color:var(--dm-purple)" /></foreignObject>
    <text x="54" y="27" style="font-size:16px;font-weight:700">{{ d.l }}</text>
    <text x="54" y="46" style="font-family:ui-monospace,Menlo,monospace;font-size:12px;fill:var(--dm-purple)">{{ d.job }}</text>
    <path :d="`M232 30 C262 30 262 ${120 - i * 90} 292 ${120 - i * 90}`" class="dg-line" marker-end="url(#arr-62)"/>
  </g>
  <rect x="294" y="120" width="228" height="80" rx="16" style="fill:var(--dm-navy)"/>
  <foreignObject x="308" y="142" width="36" height="36"><div class="i-ph-robot-bold" style="font-size:36px;color:var(--dm-lilac)" /></foreignObject>
  <text x="352" y="156" style="font-size:19px;font-weight:700;fill:#fff">One agent</text>
  <text x="352" y="177" style="font-size:12px;fill:var(--dm-lilac)">one long prompt · four tools</text>
  <g v-for="(t, i) in ['get_menu', 'get_allergens', 'read_document', 'query_database']" :key="t">
    <path :d="`M524 160 C552 160 552 ${85 + i * 50} 570 ${85 + i * 50} L700 ${85 + i * 50}`" style="fill:none;stroke:var(--dm-purple);stroke-width:1.6"/>
    <text x="578" :y="78 + i * 50" style="font-family:ui-monospace,Menlo,monospace;font-size:13px;font-weight:600;fill:var(--dm-purple)">{{ t }}</text>
  </g>
  <rect x="700" y="40" width="160" height="240" rx="14" style="fill:var(--dm-surface)"/>
  <foreignObject x="760" y="110" width="40" height="40"><div class="i-ph-database-bold" style="font-size:40px;color:var(--dm-navy)" /></foreignObject>
  <text x="780" y="174" text-anchor="middle" style="font-family:ui-monospace,Menlo,monospace;font-size:14px;font-weight:700">frituur.db</text>
  <text x="780" y="196" text-anchor="middle" class="dg-note" style="font-size:13px">+ 3 documents</text>
  <g v-click="1">
    <path d="M468 118 C468 70 348 70 348 112" style="fill:none;stroke:var(--dm-purple);stroke-width:2.5" marker-end="url(#arr-62v)"/>
    <text x="408" y="62" text-anchor="middle" class="dg-cap" style="font-size:12px">EVERY TURN = A PAID MODEL CALL</text>
  </g>
  <g v-click="2">
    <rect x="0" y="302" width="486" height="44" rx="22" style="fill:var(--dm-navy)"/>
    <text x="243" y="330" text-anchor="middle" style="font-size:17px;font-weight:700;fill:#fff">It knows the door, not the question.</text>
  </g>
</svg>
