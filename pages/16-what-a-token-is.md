---
layout: default
outline: 16
tag: Access and identity
clicks: 5
---

# An access token is a <span class="dm-accent">hotel key card</span>

<!--
One word means two things today. Later, a token is a piece of text the model reads. Here it's a pass. Think of a hotel key card: the front desk checks your ID once and hands you a card that says who you are, which doors it opens and until when, and every door checks the card itself.

[click] An access token is the same thing, written down. This is what one looks like decoded, when a researcher signs in to Atlas.

[click] `sub`: who it belongs to, the researcher.

[click] `aud` and `scope`: what it opens, the retrieval API, read only.

[click] `exp`: when it stops working, an hour from now.

[click] `iss`: who signed it: the identity provider, the front desk. Every API checks these lines itself, without calling the identity provider, because the signature proves nobody changed them.
-->

<svg class="dg" viewBox="0 0 860 300" style="margin-top: 1rem">
  <g class="dg-node"><rect x="10" y="100" width="130" height="84" rx="10"/></g>
  <rect x="10" y="118" width="130" height="14" fill="#080635"/>
  <rect x="26" y="150" width="40" height="8" rx="2" class="dg-block-soft"/>
  <text x="75" y="214" text-anchor="middle" class="dg-cap">HOTEL KEY CARD</text>
  <g v-click>
    <g class="dg-node"><rect x="180" y="10" width="670" height="280" rx="14"/></g>
    <text x="206" y="46" class="dg-cap">ACCESS TOKEN · DECODED</text>
  </g>
  <g v-click>
    <text x="206" y="96" class="dg-cap">WHO</text>
    <text x="360" y="96" style="font-family:ui-monospace,Menlo,monospace;font-size:19px">sub: ana@research.org</text>
  </g>
  <g v-click>
    <text x="206" y="146" class="dg-cap">OPENS</text>
    <text x="360" y="140" style="font-family:ui-monospace,Menlo,monospace;font-size:19px">aud: retrieval-api</text>
    <text x="360" y="166" style="font-family:ui-monospace,Menlo,monospace;font-size:19px">scope: documents.read</text>
  </g>
  <g v-click>
    <text x="206" y="212" class="dg-cap">EXPIRES</text>
    <text x="360" y="212" style="font-family:ui-monospace,Menlo,monospace;font-size:19px">exp: in 1 hour</text>
  </g>
  <g v-click>
    <text x="206" y="262" class="dg-cap">SIGNED BY</text>
    <text x="360" y="262" style="font-family:ui-monospace,Menlo,monospace;font-size:19px">iss: identity provider</text>
  </g>
</svg>

<p class="text-center mt-4 text-sm" style="color: var(--dm-muted)">Not the LLM tokens of the cost section</p>
