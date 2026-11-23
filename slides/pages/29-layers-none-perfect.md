---
layout: default
outline: 29
tag: 'Is it safe? · attackers and power'
clicks: 4
---

# Security <span class="dm-accent">layers</span>

<!--
First the attacker: someone outside who wants your data or your money. Think of airport security: the ID check, the bag scanner and the metal detector each catch something different, and you need all of them.

[click] There are four layers between an attacker and what they want. The first three are as old as web applications, and your platform team already knows them. Hard to find: the backend has no public address, users come in through one gate, operators through a VPN. Stopped at the gate: a firewall filters bad requests. Hard to overwhelm: rate limits per user and per address.

[click] The fourth is new: the model itself has to be hard to trick. It is the layer with the biggest holes, and the question mark is what the rest of this part fills in.

[click] Each layer stops a different attack. A scanner is stopped at the gate, a flood is stopped by the rate limit, and a malicious prompt is usually stopped by the model's own defences.

[click] Usually. Sometimes a prompt slips through one of those big holes. The first three are solved problems: nothing fancy, and we have ours checked by an outside penetration test. All of it has to be there, but we won't spend more time on it. The fourth is where we spend the time. By the end of this part you can say what to do about each of the four.
-->

<svg class="dg mt-4" viewBox="0 0 860 330">
  <defs>
    <marker id="arr-33" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#fc6b51"/></marker>
  </defs>
  <g transform="translate(26 145)" fill="#fc6b51"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <text x="26" y="180" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#fc6b51">Attacker</text>
  <text x="790" y="130" text-anchor="middle" class="dg-cap">WHAT THEY WANT</text>
  <text x="790" y="158" text-anchor="middle" style="font-size:18px;font-weight:700;fill:#543edc">Data · money</text>

  <g v-click="1">
    <g :class="$clicks >= 4 ? 'dg-dim' : ''">
      <g>
        <rect x="316" y="40" width="28" height="210" rx="3" fill="#080635"/>
        <circle cx="330" cy="90" r="11" fill="#fff"/><circle cx="330" cy="145" r="11" fill="#fff"/><circle cx="330" cy="200" r="11" fill="#fff"/>
        <text x="330" y="276" text-anchor="middle" style="font-size:13px;font-weight:700">Hard to find from</text>
        <text x="330" y="293" text-anchor="middle" style="font-size:13px;font-weight:700">the public internet</text>
        <text x="330" y="318" text-anchor="middle" class="dg-note" style="font-size:12px">No public address</text>
      </g>
      <g>
        <rect x="446" y="40" width="28" height="210" rx="3" fill="#080635"/>
        <circle cx="460" cy="65" r="11" fill="#fff"/><circle cx="460" cy="145" r="11" fill="#fff"/><circle cx="460" cy="200" r="11" fill="#fff"/>
        <text x="460" y="276" text-anchor="middle" style="font-size:13px;font-weight:700">Bad actors stopped</text>
        <text x="460" y="293" text-anchor="middle" style="font-size:13px;font-weight:700">at the gate</text>
        <text x="460" y="318" text-anchor="middle" class="dg-note" style="font-size:12px">Firewall</text>
      </g>
      <g>
        <rect x="576" y="40" width="28" height="210" rx="3" fill="#080635"/>
        <circle cx="590" cy="90" r="11" fill="#fff"/><circle cx="590" cy="200" r="11" fill="#fff"/><circle cx="590" cy="230" r="11" fill="#fff"/>
        <text x="590" y="276" text-anchor="middle" style="font-size:13px;font-weight:700">Hard to</text>
        <text x="590" y="293" text-anchor="middle" style="font-size:13px;font-weight:700">overwhelm</text>
        <text x="590" y="318" text-anchor="middle" class="dg-note" style="font-size:12px">Rate limits</text>
      </g>
    </g>
  </g>
  <g v-click="2">
    <rect x="676" y="40" width="28" height="210" rx="3" fill="#543edc"/>
    <ellipse cx="690" cy="68" rx="11" ry="20" fill="#fff"/><ellipse cx="690" cy="125" rx="11" ry="20" fill="#fff"/><ellipse cx="690" cy="225" rx="11" ry="20" fill="#fff"/>
    <text x="690" y="276" text-anchor="middle" style="font-size:13px;font-weight:700;fill:#543edc">Hard to trick</text>
    <text x="690" y="318" text-anchor="middle" style="font-size:16px;font-weight:700;fill:#543edc">?</text>
  </g>
  <g v-click="3">
    <g :class="$clicks >= 4 ? 'dg-dim' : ''">
      <text x="150" y="80" style="font-size:16px;font-weight:700;fill:#fc6b51">Scanner</text>
      <path d="M44 140 C 90 140, 90 90, 140 90 H438" stroke="#fc6b51" stroke-width="2.5" fill="none" marker-end="url(#arr-33)"/>
      <path d="M440 84 l12 12 M452 84 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
      <text x="150" y="135" style="font-size:16px;font-weight:700;fill:#fc6b51">Flood of requests</text>
      <path d="M44 145 H568" stroke="#fc6b51" stroke-width="2.5" fill="none" marker-end="url(#arr-33)"/>
      <path d="M570 139 l12 12 M582 139 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
    </g>
    <text x="150" y="190" style="font-size:16px;font-weight:700;fill:#fc6b51">Malicious prompt</text>
    <path d="M44 150 C 90 150, 90 200, 140 200 H668" stroke="#fc6b51" stroke-width="2.5" fill="none" marker-end="url(#arr-33)"/>
    <path d="M670 194 l12 12 M682 194 l-12 12" stroke="#fc6b51" stroke-width="3" stroke-linecap="round"/>
  </g>
  <g v-click="4">
    <path d="M680 210 Q 684 226, 704 226 C 740 226, 760 200, 772 172" stroke="#fc6b51" stroke-width="2.5" stroke-dasharray="5 4" fill="none" marker-end="url(#arr-33)"/>
    <text x="800" y="210" text-anchor="middle" style="font-size:13px;font-weight:700;fill:#fc6b51">sometimes</text>
    <text x="800" y="226" text-anchor="middle" style="font-size:13px;font-weight:700;fill:#fc6b51">gets through</text>
  </g>
</svg>
