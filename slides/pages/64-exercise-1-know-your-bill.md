---
layout: default
outline: 64
tag: 'Lab'
---

# Exercise 1: Know your bill

<!--
Here is the bill for one month, the six lines without the amounts. You know the volumes and you know how one line is worked out. Which line do you expect to be the biggest? And why: because one question is dear, or because there are so many? Let the room answer. Don't give the answer: they measure it in the exercise.
-->

<div class="grid items-center gap-12 mt-6" style="grid-template-columns: 340px 1fr">
  <div class="receipt">
    <div class="receipt-head">Model provider · monthly bill</div>
    <div v-for="k in ['lookup', 'lookalike', 'allergens', 'rules', 'complaint', 'rita']" :key="k" class="receipt-line"><span>{{ k }}</span><span>$ ?</span></div>
    <div class="receipt-line receipt-total"><span>Total</span><span>$ ?</span></div>
  </div>
  <div class="lab-ask" style="margin-top: 0">Which line is the biggest?</div>
</div>

<style>
.receipt { background: #fff; border: 1px solid var(--dm-card-border); border-radius: 6px; padding: 1.1rem 1.4rem; box-shadow: 0 6px 20px rgba(8, 6, 53, 0.08); font-family: ui-monospace, Menlo, monospace; color: var(--dm-navy); }
.receipt-head { font-size: 0.85rem; font-weight: 700; letter-spacing: 0.04em; padding-bottom: 0.6rem; border-bottom: 1.5px dashed var(--dm-muted); margin-bottom: 0.5rem; }
.receipt-line { display: flex; justify-content: space-between; font-size: 1.05rem; line-height: 1.9; }
.receipt-line span:last-child { color: var(--dm-purple); font-weight: 700; }
.receipt-total { border-top: 1.5px dashed var(--dm-muted); margin-top: 0.5rem; padding-top: 0.4rem; font-weight: 700; }
</style>
