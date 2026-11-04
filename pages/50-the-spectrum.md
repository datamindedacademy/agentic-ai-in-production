---
layout: default
outline: 50
tag: From skills to sandboxes
clicks: 4
---

# More freedom always needs a <span class="dm-accent">stronger box</span>

<!--
There are four ways to give an agent a power.

[click] A skill: instructions the agent reads and follows with its existing tools. Very flexible, costs tokens, a little different every time.

[click] A tool: code you wrote. Fast, cheap, rigid.

[click] An expressive language like SQL, run inside fences: lots of freedom, with the limits outside the model.

[click] And code in a sandbox: all the freedom, so the box has to hold. No step is the best one. Each power lands where its cost and risk make sense.
-->

<div class="st4">
  <div v-for="(s, i) in [['Skill', 'Flexible, token-heavy'], ['Tool', 'Fast, cheap, rigid'], ['Contained language', 'Expressive, fenced'], ['Code in a sandbox', 'All freedom, needs a box']]" :key="i" class="st4-col" :style="{ left: i * 25 + '%', height: 90 * (i + 1) + 'px', opacity: $clicks > i ? 1 : 0, background: $clicks === i + 1 ? 'var(--dm-purple)' : 'var(--dm-authentic)', color: $clicks === i + 1 ? '#fff' : 'var(--dm-premium)' }">
    <div class="font-bold">{{ s[0] }}</div>
    <div class="text-sm mt-1" :style="{ color: $clicks === i + 1 ? 'rgba(255,255,255,0.85)' : 'var(--dm-muted)' }">{{ s[1] }}</div>
  </div>
  <div class="st4-base" />
  <div class="st4-arrow" :style="{ opacity: $clicks >= 4 ? 1 : 0 }">More freedom, stronger box →</div>
</div>

<style>
.st4 { position: relative; height: 400px; margin-top: 0.5rem }
.st4-col { position: absolute; bottom: 30px; width: 25%; padding: 0.7rem 0.9rem; border-right: 3px solid #fff; transition: all 0.3s; box-sizing: border-box }
.st4-base { position: absolute; left: 0; right: 0; bottom: 28px; border-bottom: 1px solid rgba(8,6,53,0.4) }
.st4-arrow { position: absolute; left: 0; top: 0; font-weight: 700; font-size: 0.9rem; transition: opacity 0.3s }
</style>
