---
layout: default
outline: 19
tag: 'Is it safe? · access'
clicks: 5
---

# Access tokens: the <span class="dm-accent">hotel key card</span>

<!--
The proof is a token. The word means two things in this course: in the cost part, a token is a piece of text the model reads. Here it's a pass. Think of a hotel key card: the front desk checks your ID once and hands you a card that says who you are, which doors it opens and until when. And every door checks the card itself.

[click] An access token is the same card, written down. This is what one looks like decoded, when an employee signs in.

[click] `sub`: who it belongs to. On the card, Ana. Here, the employee.

[click] `aud` and `scope`: what it opens. On the card, room 412 and the gym. Here, the retrieval API, the tool that searches the documents, read only.

[click] `exp`: when it stops working. The card says Sunday eleven o'clock. This token says ten o'clock today, an hour from now. The door compares it with its own clock and never phones the desk.

[click] `iss`: who signed it. On the card, the front desk. Here, the identity provider. Every API trusts that signature and reads the lines itself.
-->

<svg class="dg" viewBox="0 0 860 356" style="margin-top: 0.4rem">
  <defs>
    <marker id="arrp-22" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#543edc"/></marker>
  </defs>
  <!-- the hotel key card, with its printed fields -->
  <text x="10" y="14" class="dg-cap" style="font-size:12px">HOTEL KEY CARD</text>
  <g class="dg-node"><rect x="10" y="26" width="280" height="176" rx="14" style="stroke-width:2"/></g>
  <rect x="10" y="40" width="280" height="10" fill="#080635"/>
  <rect x="24" y="65" width="252" height="29" rx="4" fill="#e9edff" :opacity="$clicks === 2 ? 1 : 0"/>
  <text x="38" y="86" style="font-size:21px;font-weight:700" :style="{ fill: $clicks === 2 ? '#543edc' : '#080635' }">Ana</text>
  <rect x="24" y="97" width="252" height="29" rx="4" fill="#e9edff" :opacity="$clicks === 3 ? 1 : 0"/>
  <text x="38" y="118" style="font-size:17px" :style="{ fill: $clicks === 3 ? '#543edc' : '#080635' }">Room 412 · gym</text>
  <rect x="24" y="129" width="252" height="29" rx="4" fill="#e9edff" :opacity="$clicks === 4 ? 1 : 0"/>
  <text x="38" y="150" style="font-size:17px" :style="{ fill: $clicks === 4 ? '#543edc' : '#080635' }">until Sun 11:00</text>
  <rect x="24" y="161" width="252" height="29" rx="4" fill="#e9edff" :opacity="$clicks === 5 ? 1 : 0"/>
  <text x="38" y="182" style="font-size:14px" :style="{ fill: $clicks === 5 ? '#543edc' : '#080635' }">Front desk</text>
  <!-- the door checks the card itself -->
  <g>
    <rect x="186" y="224" width="54" height="92" rx="2" fill="#fff" stroke="#080635" stroke-width="1.6"/>
    <circle cx="230" cy="272" r="3" fill="#080635"/>
    <rect x="248" y="256" width="14" height="24" rx="2" fill="#080635"/>
    <circle cx="255" cy="263" r="2.5" fill="#8fdb3d"/>
    <text x="224" y="336" text-anchor="middle" class="dg-note" style="font-size:13px">every door checks</text>
    <text x="224" y="352" text-anchor="middle" class="dg-note" style="font-size:13px">the card itself</text>
  </g>
  <!-- the decoded token -->
  <g v-click="1">
    <g class="dg-node"><rect x="320" y="26" width="530" height="300" rx="14"/></g>
    <text x="346" y="60" class="dg-cap" style="font-size:12px">ACCESS TOKEN · DECODED</text>
  </g>
  <g v-click="2">
    <rect x="336" y="90" width="500" height="32" rx="4" fill="#e9edff" :opacity="$clicks === 2 ? 1 : 0"/>
    <text x="346" y="112" class="dg-cap">WHO</text>
    <text x="456" y="112" style="font-family:ui-monospace,Menlo,monospace;font-size:19px">sub: ana@example.com</text>
  </g>
  <g v-click="3">
    <rect x="336" y="142" width="500" height="60" rx="4" fill="#e9edff" :opacity="$clicks === 3 ? 1 : 0"/>
    <text x="346" y="178" class="dg-cap">OPENS</text>
    <text x="456" y="166" style="font-family:ui-monospace,Menlo,monospace;font-size:19px">aud: retrieval-api</text>
    <text x="456" y="192" style="font-family:ui-monospace,Menlo,monospace;font-size:19px">scope: documents.read</text>
  </g>
  <g v-click="4">
    <rect x="336" y="214" width="500" height="32" rx="4" fill="#e9edff" :opacity="$clicks === 4 ? 1 : 0"/>
    <text x="346" y="236" class="dg-cap">EXPIRES</text>
    <text x="456" y="236" style="font-family:ui-monospace,Menlo,monospace;font-size:19px">exp: today 10:00</text>
  </g>
  <g v-click="5">
    <rect x="336" y="264" width="500" height="32" rx="4" fill="#e9edff" :opacity="$clicks === 5 ? 1 : 0"/>
    <text x="346" y="286" class="dg-cap">SIGNED BY</text>
    <text x="456" y="286" style="font-family:ui-monospace,Menlo,monospace;font-size:19px">iss: identity provider</text>
    <!-- the front desk issues the card -->
    <g transform="translate(70 296)" fill="#543edc"><rect x="-26" y="0" width="52" height="6" rx="2"/><path d="M-20 0 a20 20 0 0 1 40 0 z"/><circle cx="0" cy="-23" r="3.5"/></g>
    <path d="M70 264 V208" class="dg-line" style="stroke:#543edc;stroke-width:1.6" marker-end="url(#arrp-22)"/>
    <text x="78" y="240" class="dg-note" style="fill:#543edc;font-size:13px">issues</text>
    <text x="70" y="324" text-anchor="middle" class="dg-cap" style="font-size:11px">FRONT DESK =</text>
    <text x="70" y="340" text-anchor="middle" class="dg-cap" style="font-size:11px">IDENTITY PROVIDER</text>
  </g>
  <path v-if="$clicks === 2" d="M276 80 C 300 80, 310 106, 336 106" class="dg-line" style="stroke:#543edc;stroke-width:1.6;stroke-dasharray:4 3"/>
  <path v-if="$clicks === 3" d="M276 112 C 300 112, 310 167, 336 167" class="dg-line" style="stroke:#543edc;stroke-width:1.6;stroke-dasharray:4 3"/>
  <path v-if="$clicks === 4" d="M276 144 C 300 144, 310 230, 336 230" class="dg-line" style="stroke:#543edc;stroke-width:1.6;stroke-dasharray:4 3"/>
  <path v-if="$clicks === 5" d="M276 176 C 300 176, 310 280, 336 280" class="dg-line" style="stroke:#543edc;stroke-width:1.6;stroke-dasharray:4 3"/>
</svg>
