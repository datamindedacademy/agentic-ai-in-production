---
layout: default
outline: 57
tag: 'What does it cost?'
clicks: 4
---

# Remember: cost

<!--
The bill is questions times turns times tokens per turn times price per token. Cap the questions, cut the turns and the tokens, lower the price, and measure after every change, because the levers pull against each other.

[click] Questions: budgets.

[click] Turns: step limits, and code for the fixed paths.

[click] Tokens per turn: skills on demand, the fix from the scale part, so tool descriptions stay out of the context.

[click] Price per token: caching, a smaller model, routing. That was the last of the three questions. Next, the wrap-up.
-->

<div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
<p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Cap the questions, cut the turns and the tokens, lower the price, and measure after every change.</p>

<div class="mt-6">
<DmBill size="full" :lit="[['questions'], ['turns'], ['tokens'], ['questions', 'turns', 'tokens', 'price']][$clicks - 1]">
  <template #questions><div v-click class="dmb-lever-item">budgets</div></template>
  <template #turns><div v-click class="dmb-lever-item">step limits, code for fixed paths</div></template>
  <template #tokens><div v-click class="dmb-lever-item">skills on demand</div></template>
  <template #price><div v-click class="dmb-lever-item">caching, a smaller model, routing</div></template>
</DmBill>
</div>
