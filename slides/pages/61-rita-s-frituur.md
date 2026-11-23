---
layout: default
outline: 61
tag: 'Lab'
clicks: 3
source: 'photo by Wouter Hagens, <a href="https://commons.wikimedia.org/wiki/File:Overijse_frietkot_A.jpg">Wikimedia Commons</a>, CC BY-SA 3.0'
---

# Rita's frituur, now 50 shops

<!--
Meet Rita. Frituur 't Visserke started as one shop on a market square. It became a franchise of 50 shops, and all 50 share one assistant. Everything about the frituur is made up, so the model can't answer from memory and has to look it up. People reach it through three doors.

[click] Customers ask on the website chat: how much is a large fries?

[click] Customers who are unhappy fill in the complaint form, and the assistant looks up the order, applies the refund rules and offers something.

[click] And Rita and her staff ask about the business: revenue, orders, what the delivery app costs them. It works. Then the invoice of the model provider arrived.
-->

<div class="grid gap-8 mt-2" style="grid-template-columns: 1fr 1.1fr">
  <img src="/img/lab/frietkot.jpg" alt="A frietkot with someone behind the counter and two customers" class="rounded-xl w-full object-cover" style="height: 340px">
  <Chat class="lab-chat lab-chat-sm">
    <ChatMsg v-click="1" from="user" avatar="/avatars/Jens.svg" name="Jens · website chat">How much is a large fries?</ChatMsg>
    <ChatMsg v-click="1" from="bot">EUR 4.70.</ChatMsg>
    <ChatMsg v-click="2" from="user" avatar="/avatars/Jens.svg" name="Jens · complaint form">Order 17280: my fries were cold when the delivery arrived.</ChatMsg>
    <ChatMsg v-click="2" from="bot">Sorry about that. Here is a voucher of EUR 10.00 for your next order.<br><code>DECISION: voucher 10.00</code></ChatMsg>
    <ChatMsg v-click="3" from="user" avatar="/avatars/Rita.svg" name="Rita">How much commission did we pay the delivery app for October 2026?</ChatMsg>
    <ChatMsg v-click="3" from="bot">EUR 1,302.70.</ChatMsg>
  </Chat>
</div>
