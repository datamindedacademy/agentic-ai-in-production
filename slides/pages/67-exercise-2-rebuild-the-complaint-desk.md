---
layout: default
outline: 67
tag: 'Lab'
---

# Exercise 2: Rebuild the complaint desk

<!--
The first saving we do together. Complaints: 3,000 a day, and one of the dearest questions on the bill. This is one of them. To answer it, today's agent does six things: it finds the order, reads the refund rules, picks the rule that applies, works out the amount, reads what the customer is complaining about, and writes a friendly reply. It does all six with the model, over three or four model calls. Which of these steps need a model? Let the room answer.
-->

<div class="lab-q" style="margin-top: 1.2rem">Order 17280: “My fries were cold when the delivery arrived.”</div>

<div class="grid grid-cols-3 gap-3 mt-7" style="max-width: 46rem">
  <div v-for="s in [
      { icon: 'i-ph-receipt-bold', l: 'Find the order' },
      { icon: 'i-ph-book-open-bold', l: 'Read the refund rules' },
      { icon: 'i-ph-list-checks-bold', l: 'Pick the rule' },
      { icon: 'i-ph-calculator-bold', l: 'Work out the amount' },
      { icon: 'i-ph-chat-text-bold', l: 'Read the complaint' },
      { icon: 'i-ph-pencil-simple-line-bold', l: 'Write the reply' },
    ]" :key="s.l" class="step-chip"><span :class="s.icon" />{{ s.l }}</div>
</div>

<div class="lab-ask" style="margin-top: 1.8rem">Which steps need a model?</div>

<style>
.step-chip { display: flex; align-items: center; gap: 0.6rem; padding: 0.7rem 1rem; border-radius: 12px; background: var(--dm-surface); font-size: 1.05rem; font-weight: 600; color: var(--dm-navy); }
.step-chip span { font-size: 1.4rem; color: var(--dm-purple); flex: none; }
</style>
