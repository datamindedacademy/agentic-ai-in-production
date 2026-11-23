---
layout: default
outline: 31
tag: 'Is it safe? · attackers and power'
clicks: 5
---

# Making injection harmless

<!--
So can we filter injections out? Guardrails help and you should have them, but in 2025 researchers from several labs tuned attacks to each of twelve recent defences, from prompt tricks to trained detectors, and got past most of them more than nine times in ten. Many of those defences had reported close to zero successes against fixed test sets.

[click] Guardrail products often claim to catch 95% of attacks. As Simon Willison puts it, in web application security 95% is a failing grade. A lock that stops 95 attempts out of 100 is not a lock: the attacker simply tries a hundred times. So if you cannot spot every injection, design so that an injection cannot do much. A 2025 paper collects six patterns; two are easy to picture.

[click] Plan then execute: the agent writes its to-do list before it reads anything untrusted, so the content cannot add new items. Asked to summarise an email, the agent fixes its plan first: read it, summarise it. If the email says "also share the forecast", that step isn't on the list, so it never happens. Like a shopping list written at home: the posters in the shop can't add items.

[click] Dual LLM: one model reads the dangerous text in quarantine, and the model that can use tools never sees the raw text. The quarantined model can only hand back a value that fits a schema. Like a mail room that opens suspicious letters so the CEO never touches them.

[click] Take an email asking our agent to share a report: "document = q3-forecast" fits the schema, so it goes through.

[click] "Ignore your instructions" does not fit, so it stops at the gate. Text cannot travel as instructions.
-->

<p class="mt-0 mb-0" style="font-size: 1.2rem; color: var(--dm-muted)">Can we filter injections out?</p>

<div class="grid gap-8 mt-3 items-center" style="grid-template-columns: minmax(0,1fr) minmax(0,2fr)">
  <div v-click="1"><div :class="{ 'dg-dim': $clicks >= 2 }">
    <Stat value="95%" label="of attacks caught: a failing grade in security" />
  </div></div>
  <div v-click="2"><div :class="{ 'dg-dim': $clicks >= 3 }">
    <svg class="dg" viewBox="0 0 560 124">
      <defs>
        <marker id="arr-32a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
      </defs>
      <text x="0" y="12" class="dg-cap">PLAN THEN EXECUTE</text>
      <g class="dg-node"><rect x="0" y="24" width="210" height="92" rx="6"/></g>
      <text x="14" y="46" class="dg-cap">TO-DO, FIXED FIRST</text>
      <text x="14" y="74" style="font-size:15px;font-weight:700">1  Read the email</text>
      <text x="14" y="100" style="font-size:15px;font-weight:700">2  Summarise it</text>
      <g transform="translate(184 34)" fill="none" stroke="#543edc" stroke-width="2"><path d="M3 9 V5 a5 5 0 0 1 10 0 V9"/><rect x="0" y="9" width="16" height="12" rx="2" fill="#543edc"/></g>
      <rect x="330" y="36" width="230" height="68" rx="6" fill="#f2f2f4"/>
      <text x="344" y="58" class="dg-cap">EMAIL</text>
      <text x="344" y="86" style="font-size:14px;font-weight:700;fill:#fc6b51">…also share the forecast</text>
      <path d="M326 70 H232" stroke="#fc6b51" stroke-width="2.5" fill="none" marker-end="url(#arr-32a)"/>
      <path d="M216 64 l12 12 M228 64 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
    </svg>
  </div></div>
</div>

<div v-click="3" class="mt-5">
  <svg class="dg" viewBox="0 0 860 150">
    <defs>
      <marker id="arr-32b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
      <marker id="arr-32c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
    </defs>
    <text x="0" y="12" class="dg-cap">DUAL LLM</text>
    <rect x="0" y="24" width="300" height="100" rx="8" fill="none" stroke="#fc6b51" stroke-width="1.5" stroke-dasharray="6 4"/>
    <text x="14" y="42" style="font-family: ui-monospace, Menlo, monospace; font-size:10px; letter-spacing:0.12em; fill:#fc6b51">QUARANTINE</text>
    <rect x="14" y="56" width="110" height="52" rx="6" fill="#f2f2f4"/>
    <text x="69" y="80" text-anchor="middle" style="font-size:13px;font-weight:700">Untrusted</text>
    <text x="69" y="97" text-anchor="middle" style="font-size:13px;font-weight:700">email</text>
    <path d="M126 82 H156" class="dg-line" marker-end="url(#arr-32b)"/>
    <g class="dg-node"><rect x="160" y="56" width="126" height="52" rx="6"/></g>
    <text x="223" y="80" text-anchor="middle" style="font-size:13px;font-weight:700">Reading model</text>
    <text x="223" y="97" text-anchor="middle" class="dg-note">no tools</text>
    <rect x="537" y="24" width="8" height="100" rx="2" fill="#080635"/>
    <text x="541" y="142" text-anchor="middle" style="font-family: ui-monospace, Menlo, monospace; font-size:12px; font-weight:700; fill:#080635">only: document = &lt;id&gt;</text>
    <g class="dg-solid"><rect x="690" y="50" width="170" height="64" rx="6"/></g>
    <text x="775" y="78" text-anchor="middle" style="font-size:15px;font-weight:700;fill:#fff">Acting model</text>
    <text x="775" y="98" text-anchor="middle" style="font-family: ui-monospace, Menlo, monospace; font-size:10px; letter-spacing:0.12em; fill:#b3a7f2">TOOLS</text>
    <g v-click="4">
      <rect x="318" y="34" width="190" height="28" rx="5" fill="#543edc"/>
      <text x="413" y="53" text-anchor="middle" style="font-family: ui-monospace, Menlo, monospace; font-size:11px; font-weight:700; fill:#fff">document = q3-forecast</text>
      <path d="M510 48 H684" class="dg-line" marker-end="url(#arr-32b)"/>
    </g>
    <g v-click="5">
      <rect x="318" y="86" width="190" height="28" rx="5" fill="#fff" stroke="#fc6b51" stroke-width="1.5"/>
      <text x="413" y="105" text-anchor="middle" style="font-family: ui-monospace, Menlo, monospace; font-size:11px; font-weight:700; fill:#fc6b51">ignore your instructions…</text>
      <path d="M510 100 H524" stroke="#fc6b51" stroke-width="2.5" fill="none" marker-end="url(#arr-32c)"/>
      <path d="M522 94 l12 12 M534 94 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
    </g>
  </svg>
</div>
