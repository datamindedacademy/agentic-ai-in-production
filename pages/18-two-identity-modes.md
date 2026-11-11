---
layout: default
outline: 18
tag: 'Is it safe? · access'
clicks: 2
---

# Agent identity: as itself or <span class="dm-accent">as you</span>

<!--
Before any token, one question: whose permissions does the agent use? There are two answers.

[click] As itself: the agent has its own identity and its own permissions. That's the cleaner's master key: it opens every room. Fine for a nightly digest of all new documents: no user is present, and the job must read every document.

[click] Or as you: it acts on behalf of the person asking, and it can only do what that person may do. That's your own room card: your room, nothing else. The knowledge agent works this way, otherwise every employee would see everything the agent can see. Identity providers now support both modes explicitly. To act as you, the agent needs proof of who you are. That proof is the token.
-->

<div class="flex gap-3" style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.12em">
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-navy); color: #fff">WHO IS CALLING</div>
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-surface); color: var(--dm-muted)">WHAT THEY MAY SEE</div>
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-surface); color: var(--dm-muted)">WHAT THE AGENT MAY DO</div>
</div>

<div class="grid grid-cols-2 gap-12" style="margin-top: 1.6rem">
  <div v-click>
    <div class="text-center" :class="{ 'dg-dim': $clicks > 1 }" style="transition: opacity 0.3s">
      <div class="text-3xl font-bold">As itself</div>
      <div class="mt-1 text-lg" style="color: var(--dm-muted)">The agent's own permissions</div>
      <svg class="dg" viewBox="0 0 400 184" style="margin-top: 0.8rem">
        <g class="dg-solid"><rect x="120" y="12" width="160" height="46" rx="3"/><text x="200" y="41" text-anchor="middle" style="font-size:16px;font-weight:700">Knowledge agent</text></g>
        <g class="dg-key" transform="translate(120 12)"><circle r="12"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
        <text x="296" y="30" class="dg-cap" style="font-size:11px">MASTER KEY</text>
    <path d="M200 58 L70 118" class="dg-line-soft"/>
    <path d="M55 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#543edc" stroke-width="2"/>
    <path d="M200 58 L123 118" class="dg-line-soft"/>
    <path d="M108 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#543edc" stroke-width="2"/>
    <path d="M200 58 L176 118" class="dg-line-soft"/>
    <path d="M161 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#543edc" stroke-width="2"/>
    <path d="M200 58 L229 118" class="dg-line-soft"/>
    <path d="M214 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#543edc" stroke-width="2"/>
    <path d="M200 58 L282 118" class="dg-line-soft"/>
    <path d="M267 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#543edc" stroke-width="2"/>
    <path d="M200 58 L335 118" class="dg-line-soft"/>
    <path d="M320 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#543edc" stroke-width="2"/>
        <text x="200" y="180" text-anchor="middle" class="dg-note" style="font-size:14px">every document</text>
      </svg>
    </div>
  </div>
  <div v-click>
    <div class="text-center">
      <div class="text-3xl font-bold">As you</div>
      <div class="mt-1 text-lg" style="color: var(--dm-muted)">Only what the user may do</div>
      <svg class="dg" viewBox="0 0 400 184" style="margin-top: 0.8rem">
        <defs><marker id="arr-23" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker></defs>
        <g transform="translate(40 32)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
        <text x="40" y="58" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>
        <path d="M56 35 H116" class="dg-line" marker-end="url(#arr-23)"/>
        <g class="dg-solid"><rect x="120" y="12" width="160" height="46" rx="3"/><text x="200" y="41" text-anchor="middle" style="font-size:16px;font-weight:700">Knowledge agent</text></g>
        <g transform="translate(120 12)"><circle r="12" fill="#543edc"/><g transform="scale(0.6) translate(0 2)" fill="#fff"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g></g>
        <text x="296" y="30" class="dg-cap" style="font-size:11px">USER'S CARD</text>
    <path d="M55 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#b4b4c4" stroke-width="1.4"/>
    <path d="M200 58 L123 118" class="dg-line-soft"/>
    <path d="M108 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#543edc" stroke-width="2"/>
    <path d="M161 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#b4b4c4" stroke-width="1.4"/>
    <path d="M214 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#b4b4c4" stroke-width="1.4"/>
    <path d="M200 58 L282 118" class="dg-line-soft"/>
    <path d="M267 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#543edc" stroke-width="2"/>
    <path d="M320 120 h22 l8 8 v32 h-30 z" fill="#fff" stroke="#b4b4c4" stroke-width="1.4"/>
        <text x="200" y="180" text-anchor="middle" class="dg-note" style="font-size:14px">only this user's documents</text>
      </svg>
    </div>
  </div>
</div>
