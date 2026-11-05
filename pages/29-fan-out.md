---
layout: default
outline: 29
tag: Scale and cost
atlas: true
---

# One question is never <span class="dm-accent">one call</span>

<!--
This one surprised us. One question to Atlas sets off

[click] a reasoning loop with several model calls,

[click] three searches, over slides, metadata and people,

[click] and when slides are involved, one small vision agent per page.

[click] So 100 users are not 100 requests. They're thousands.
-->

<svg class="dg" viewBox="0 0 860 280">
  <defs>
    <marker id="arr-29" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <circle cx="50" cy="140" r="7" fill="#080635"/>
  <text x="50" y="166" text-anchor="middle" class="dg-note">1 user message</text>
  <path d="M60 140 H178" class="dg-line" marker-end="url(#arr-29)"/>
  <g class="dg-solid">
    <rect x="182" y="114" width="130" height="52" rx="3"/>
    <text x="196" y="133" class="dg-cap">ORCHESTRATOR</text>
    <text x="196" y="153" style="font-size:15px;font-weight:700">Atlas agent</text>
  </g>
  <g v-click>
    <path d="M312 140 C 345 140, 345 60, 378 60" class="dg-line-soft"/>
    <text x="388" y="48" class="dg-cap">REASONING</text>
    <text x="500" y="48" class="dg-note" style="font-size:14px">Azure OpenAI · tool-call loop</text>
    <rect x="388" y="56" width="18" height="18" class="dg-block"/>
    <rect x="412" y="56" width="18" height="18" class="dg-block"/>
    <rect x="436" y="56" width="18" height="18" class="dg-block"/>
    <rect x="460" y="56" width="18" height="18" class="dg-block"/>
    <rect x="484" y="56" width="18" height="18" class="dg-block"/>
    <text x="514" y="72" style="font-size:16px;font-weight:700;font-style:italic">model calls × N</text>
  </g>
  <g v-click>
    <path d="M312 140 H378" class="dg-line-soft"/>
    <text x="388" y="128" class="dg-cap">RETRIEVAL</text>
    <text x="500" y="128" class="dg-note" style="font-size:14px">pgvector · slides + metadata + people</text>
    <rect x="388" y="136" width="18" height="18" class="dg-block"/>
    <rect x="412" y="136" width="18" height="18" class="dg-block"/>
    <rect x="436" y="136" width="18" height="18" class="dg-block"/>
    <text x="466" y="152" style="font-size:16px;font-weight:700;font-style:italic">searches × 3</text>
  </g>
  <g v-click>
    <path d="M312 140 C 345 140, 345 220, 378 220" class="dg-line-soft"/>
    <text x="388" y="208" class="dg-cap">VISION</text>
    <text x="500" y="208" class="dg-note" style="font-size:14px">analyze_slides · one throwaway agent per page</text>
    <rect x="388" y="216" width="18" height="18" class="dg-block"/>
    <rect x="412" y="216" width="18" height="18" class="dg-block"/>
    <rect x="436" y="216" width="18" height="18" class="dg-block"/>
    <rect x="460" y="216" width="18" height="18" class="dg-block"/>
    <rect x="484" y="216" width="18" height="18" class="dg-block"/>
    <rect x="508" y="216" width="18" height="18" class="dg-block"/>
    <rect x="532" y="216" width="18" height="18" class="dg-block"/>
    <rect x="556" y="216" width="18" height="18" class="dg-block"/>
    <text x="586" y="232" style="font-size:16px;font-weight:700;font-style:italic">vision agents × pages</text>
  </g>
</svg>

<div v-click class="mt-2">
<DmBanner tone="authentic">100 users ≠ 100 requests</DmBanner>
</div>
