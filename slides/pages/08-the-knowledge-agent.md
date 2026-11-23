---
layout: default
outline: 8
tag: 'Build or buy'
practice: true
clicks: 3
---

# The knowledge <span class="dm-accent">agent</span>

<!--
A large organisation had a problem most of you will recognise: what they know is buried. In slide decks, publications, project reports, HR data.

[click] Ask "who has worked on this topic before?" and the answer exists, somewhere, in a deck nobody remembers. So we built an agent you can talk to about all of it. From here on I'll call it the knowledge agent.

[click] It had two masters. The employees wanted to find relevant information, easily. About 6,000 of them use it.

[click] And the organisation wanted to keep information as closed as necessary and as open as possible, across about 100,000 documents, and counting. That's far too many to put in a prompt, so the agent has to search, and every result has to be checked against who's asking. That tension decided what we built ourselves, as you'll see now.
-->

<div class="grid items-center mt-14" style="grid-template-columns: 1.1fr 3.5rem 1fr 3.5rem 1.1fr">
  <div class="text-center" :style="{ opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }">
    <div class="flex justify-center items-center gap-4" style="color: var(--dm-purple)">
      <div class="i-ph-user-bold text-6xl" />
      <div class="i-ph-magnifying-glass-bold text-6xl" />
    </div>
    <div class="mt-5" style="font-family: ui-monospace, Menlo, monospace; font-size: 14px; letter-spacing: 0.14em; color: var(--dm-purple)">EMPLOYEES</div>
    <div class="text-xl mt-2" style="text-wrap: balance; min-height: 4.2rem">Find relevant information, easily</div>
    <div class="text-lg mt-2 whitespace-nowrap" style="color: var(--dm-muted)">About <b style="color: var(--dm-purple); font-size: 1.6rem">6,000</b> users</div>
  </div>
  <div class="i-ph-arrow-right-bold text-5xl mx-auto" :style="{ color: 'var(--dm-purple)', opacity: $clicks >= 2 ? 1 : 0, transition: 'opacity 0.3s' }" />
  <div class="text-center">
    <div class="relative mx-auto px-4 py-2 text-lg" :style="{ width: 'fit-content', lineHeight: 1.35, background: '#fff', border: '1.5px solid var(--dm-navy)', borderRadius: '1rem', opacity: $clicks >= 1 ? 1 : 0, transition: 'opacity 0.3s' }">
      “Who has worked on this topic before?”
      <div style="position: absolute; left: 50%; bottom: -8px; width: 14px; height: 14px; margin-left: -7px; background: #fff; border-right: 1.5px solid var(--dm-navy); border-bottom: 1.5px solid var(--dm-navy); transform: rotate(45deg)" />
    </div>
    <div class="relative mx-auto mt-5" style="width: fit-content">
      <div class="i-ph-files-bold" style="font-size: 6rem; color: var(--dm-muted)" />
      <div class="absolute flex items-center justify-center" :style="{ right: '-0.8rem', bottom: '0.2rem', width: '2.6rem', height: '2.6rem', borderRadius: '50%', background: 'var(--dm-navy)', opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }"><div class="i-ph-lock-bold text-2xl" style="color: #fff" /></div>
    </div>
    <div class="mt-3 text-base" style="color: var(--dm-muted)">Decks · publications ·<br>reports · HR data</div>
  </div>
  <div class="i-ph-arrow-left-bold text-5xl mx-auto" :style="{ color: 'var(--dm-navy)', opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }" />
  <div class="text-center" :style="{ opacity: $clicks >= 3 ? 1 : 0, transition: 'opacity 0.3s' }">
    <div class="flex justify-center items-center gap-4" style="color: var(--dm-navy)">
      <div class="i-ph-lock-bold text-6xl" />
      <div class="i-ph-key-bold text-6xl" />
    </div>
    <div class="mt-5" style="font-family: ui-monospace, Menlo, monospace; font-size: 14px; letter-spacing: 0.14em; color: var(--dm-purple)">THE ORGANISATION</div>
    <div class="text-xl mt-2" style="text-wrap: balance; min-height: 4.2rem">As closed as necessary, as open as possible</div>
    <div class="text-lg mt-2 whitespace-nowrap" style="color: var(--dm-muted)">About <b style="color: var(--dm-purple); font-size: 1.6rem">100,000</b> documents</div>
  </div>
</div>
