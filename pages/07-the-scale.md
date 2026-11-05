---
layout: default
outline: 7
tag: Intro
atlas: true
---

# 6,000 users and 100,000 documents is <span class="dm-accent">not a demo anymore</span>

<!--
A demo is easy: one user, which is you, ten documents, and nobody trying to break it. Atlas is not a demo anymore.

[click] Atlas has about 6,000 users. They all share the same model quota and the same bill.

[click] And it searches around 100,000 documents, and counting. That's far too many to put in a prompt, so the agent has to search, and every result has to be checked against who's asking. Everything in this module comes from that jump, and from the fact that, unlike in a demo, someone will try to break it.
-->

<div class="sc mt-8">
  <div class="sc-row">
  <div class="sc-h">DEMO</div><div></div><div class="sc-h sc-a">ATLAS</div><div class="sc-h">WHAT CHANGES</div>
  </div>

  <div v-click class="sc-row">
    <div class="sc-d">1 user (you)</div><div class="sc-arr i-ph-arrow-right-bold" /><div class="sc-a"><b>6,000</b> users</div><div class="sc-c">All share one model quota and one bill</div>
  </div>
  <div v-click class="sc-row">
    <div class="sc-d">10 documents</div><div class="sc-arr i-ph-arrow-right-bold" /><div class="sc-a"><b>100,000+</b> docs<br><span class="sc-s">and counting</span></div><div class="sc-c">Too many for a prompt: search, then check every result per user</div>
  </div>
</div>

<style>
.sc { display: flex; flex-direction: column; gap: 3rem; padding: 0 1rem; }
.sc-row { display: grid; grid-template-columns: 0.8fr 3rem 1.25fr 1.9fr; column-gap: 1rem; align-items: center; }
.sc-h { font-family: ui-monospace, Menlo, monospace; font-size: 13px; line-height: normal; letter-spacing: 0.14em; color: var(--dm-muted); border-bottom: 1px solid var(--dm-muted); padding-bottom: .4rem; }
.sc-row .sc-h.sc-a { font-size: 13px; line-height: normal; color: var(--dm-purple); border-color: var(--dm-purple); }
.sc-d { font-size: 1.4rem; color: var(--dm-muted); }
.sc-arr { font-size: 1.8rem; color: var(--dm-muted); justify-self: center; }
.sc-row .sc-a { font-size: 1.4rem; white-space: nowrap; color: var(--dm-purple); line-height: 1.3; }
.sc-a b { font-size: 1.8rem; }
.sc-s { font-size: 1rem; }
.sc-c { font-size: 1.7rem; font-weight: 700; line-height: 1.25; color: var(--dm-navy); }
</style>
