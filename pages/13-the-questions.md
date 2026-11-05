---
layout: default
outline: 13
tag: Intro
---

# The questions we <span class="dm-accent">designed for</span>

<!--
When we started Atlas, we wrote down a handful of design questions and let them steer every decision. They're the same ones under the iceberg.

[click] Some of them you've already answered in this course: how the agent decides what to do in Agentic AI Foundations, the right context in Context Engineering, querying company data in Talk to your data, and knowing it works in Agent evaluation.

[click] These four are today, in this order: who gets to see what, will it hold up and who pays, who is trying to break it, and how much power do we give it.
-->

<div class="dm-compare dm-compare-q mt-4">
<table>
<thead><tr><th style="width: 55%">Question</th><th>Where it's answered</th></tr></thead>
<tbody>
  <tr v-click class="r-grey"><td>How does the agent decide what to do?</td><td>Agentic AI Foundations</td></tr>
  <tr v-after class="r-grey"><td>Does it get the right context?</td><td>Context Engineering</td></tr>
  <tr v-after class="r-grey"><td>Can it query company data safely?</td><td>Talk to your data</td></tr>
  <tr v-after class="r-grey"><td>How do we know it works?</td><td>Agent evaluation</td></tr>
  <tr v-click class="r-mine"><td>Who gets to see what?</td><td>Access and identity</td></tr>
  <tr v-after class="r-mine"><td>Will it survive, and who pays?</td><td>Scale and cost</td></tr>
  <tr v-after class="r-mine"><td>Who is trying to break it?</td><td>Security</td></tr>
  <tr v-after class="r-mine"><td>How much power do you give it?</td><td>From skills to sandboxes</td></tr>
</tbody>
</table>
</div>

<style>
.dm-compare-q table { width: 100%; table-layout: fixed; font-size: 1.05rem; }
.dm-compare-q td:first-child { width: 55%; background: transparent !important; color: inherit; font-weight: inherit; }
.dm-compare-q .r-grey td { color: var(--dm-muted); background: transparent !important; }
.dm-compare-q .r-mine td { background: var(--dm-purple) !important; color: #fff; font-weight: 700; }
.dm-compare-q tr.slidev-vclick-hidden { display: none; }
</style>
