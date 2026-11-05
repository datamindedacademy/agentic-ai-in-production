---
layout: default
outline: 36
tag: Scale and cost
---

# A cache keeps work that's <span class="dm-accent">already done</span>

<!--
First: what is a cache? Think of a restaurant kitchen. They chop the onions once in the morning and keep them in the fridge, so every order that needs onions skips the chopping. The provider does the same with your prompt. The model reads it token by token, and that reading is the work you pay for. The provider keeps that work for a while after its last use, minutes by default: not the text, the model's notes on it.

[click] The next request starts exactly the same, and only the end is new. Cache hit: everything up to the first difference comes from the cache, and the model only reads the new tokens at the end. The answer is the same as without the cache; only the work is less.

[click] Now change one token at the very start, a date or a user name. Everything after it now means something slightly different, so none of the notes fit. Cache miss: the model reads all of it again. The cache only matches from the start. Now let's put that on the agent loop.
-->

<svg class="dg" viewBox="0 0 900 340" style="margin: 0.6rem auto 0; width: 94%">
  <defs>
    <marker id="arr-c34" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>

  <g>
    <rect x="20" y="95" width="316" height="152" rx="4" style="fill:#fff;stroke:var(--dm-card-border)"/>
    <rect x="20" y="95" width="316" height="30" rx="4" style="fill:var(--dm-navy)"/>
    <text x="34" y="115" style="font-size:14px;font-weight:700;fill:#fff;letter-spacing:0.06em">ORIGINAL PROMPT</text>
    <text x="322" y="115" text-anchor="end" style="font-size:13px;fill:#cacdf9">44 tokens</text>
    <circle cx="48" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="74" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="100" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="126" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="152" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="178" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="204" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="230" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="256" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="282" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="308" cy="147" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="48" cy="173" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="74" cy="173" r="8.0" style="fill:var(--dm-navy)"/>
    <path d="M100 164.0 L109.0 181.0 L91.0 181.0 z" style="fill:var(--dm-navy)"/>
    <circle cx="126" cy="173" r="8.0" style="fill:var(--dm-navy)"/>
    <rect x="145.0" y="166.0" width="14" height="14" style="fill:var(--dm-navy)"/>
    <rect x="171.0" y="166.0" width="14" height="14" style="fill:var(--dm-navy)"/>
    <circle cx="204" cy="173" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="230" cy="173" r="8.0" style="fill:var(--dm-navy)"/>
    <path d="M256 164.0 L265.0 181.0 L247.0 181.0 z" style="fill:var(--dm-navy)"/>
    <circle cx="282" cy="173" r="8.0" style="fill:var(--dm-navy)"/>
    <rect x="301.0" y="166.0" width="14" height="14" style="fill:var(--dm-navy)"/>
    <rect x="41.0" y="192.0" width="14" height="14" style="fill:var(--dm-navy)"/>
    <path d="M74 190.0 L83.0 207.0 L65.0 207.0 z" style="fill:var(--dm-navy)"/>
    <circle cx="100" cy="199" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="126" cy="199" r="8.0" style="fill:var(--dm-navy)"/>
    <path d="M152 190.0 L161.0 207.0 L143.0 207.0 z" style="fill:var(--dm-navy)"/>
    <rect x="171.0" y="192.0" width="14" height="14" style="fill:var(--dm-navy)"/>
    <circle cx="204" cy="199" r="8.0" style="fill:var(--dm-navy)"/>
    <path d="M230 190.0 L239.0 207.0 L221.0 207.0 z" style="fill:var(--dm-navy)"/>
    <circle cx="256" cy="199" r="8.0" style="fill:var(--dm-navy)"/>
    <rect x="275.0" y="192.0" width="14" height="14" style="fill:var(--dm-navy)"/>
    <circle cx="308" cy="199" r="8.0" style="fill:var(--dm-navy)"/>
    <path d="M48 216.0 L57.0 233.0 L39.0 233.0 z" style="fill:var(--dm-navy)"/>
    <circle cx="74" cy="225" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="100" cy="225" r="8.0" style="fill:var(--dm-navy)"/>
    <path d="M126 216.0 L135.0 233.0 L117.0 233.0 z" style="fill:var(--dm-navy)"/>
    <circle cx="152" cy="225" r="8.0" style="fill:var(--dm-navy)"/>
    <circle cx="178" cy="225" r="8.0" style="fill:var(--dm-navy)"/>
    <path d="M204 216.0 L213.0 233.0 L195.0 233.0 z" style="fill:var(--dm-navy)"/>
    <circle cx="230" cy="225" r="8.0" style="fill:var(--dm-navy)"/>
    <rect x="249.0" y="218.0" width="14" height="14" style="fill:var(--dm-navy)"/>
    <rect x="275.0" y="218.0" width="14" height="14" style="fill:var(--dm-navy)"/>
    <circle cx="308" cy="225" r="8.0" style="fill:var(--dm-navy)"/>
  </g>

  <g v-click>
    <path d="M336 171 H450 V86 H560" class="dg-line" marker-end="url(#arr-c34)"/>
    <text x="505" y="76" text-anchor="middle" class="dg-cap" style="font-size:11px">SAME START</text>
    <g :class="$clicks >= 2 ? 'dg-dim' : ''">
    <rect x="570" y="10" width="316" height="152" rx="4" style="fill:#fff;stroke:var(--dm-card-border)"/>
    <rect x="570" y="10" width="316" height="30" rx="4" style="fill:var(--dm-purple)"/>
    <text x="584" y="30" style="font-size:14px;font-weight:700;fill:#fff;letter-spacing:0.06em">CACHE HIT</text>
    <text x="872" y="30" text-anchor="end" style="font-size:13px;fill:#cacdf9">reads 2</text>
    <circle cx="598" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="624" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="650" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="676" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="702" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="728" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="754" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="780" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="806" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="832" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="858" cy="62" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="598" cy="88" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="624" cy="88" r="8.0" style="fill:var(--dm-purple)"/>
    <path d="M650 79.0 L659.0 96.0 L641.0 96.0 z" style="fill:var(--dm-purple)"/>
    <circle cx="676" cy="88" r="8.0" style="fill:var(--dm-purple)"/>
    <rect x="695.0" y="81.0" width="14" height="14" style="fill:var(--dm-purple)"/>
    <rect x="721.0" y="81.0" width="14" height="14" style="fill:var(--dm-purple)"/>
    <circle cx="754" cy="88" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="780" cy="88" r="8.0" style="fill:var(--dm-purple)"/>
    <path d="M806 79.0 L815.0 96.0 L797.0 96.0 z" style="fill:var(--dm-purple)"/>
    <circle cx="832" cy="88" r="8.0" style="fill:var(--dm-purple)"/>
    <rect x="851.0" y="81.0" width="14" height="14" style="fill:var(--dm-purple)"/>
    <rect x="591.0" y="107.0" width="14" height="14" style="fill:var(--dm-purple)"/>
    <path d="M624 105.0 L633.0 122.0 L615.0 122.0 z" style="fill:var(--dm-purple)"/>
    <circle cx="650" cy="114" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="676" cy="114" r="8.0" style="fill:var(--dm-purple)"/>
    <path d="M702 105.0 L711.0 122.0 L693.0 122.0 z" style="fill:var(--dm-purple)"/>
    <rect x="721.0" y="107.0" width="14" height="14" style="fill:var(--dm-purple)"/>
    <circle cx="754" cy="114" r="8.0" style="fill:var(--dm-purple)"/>
    <path d="M780 105.0 L789.0 122.0 L771.0 122.0 z" style="fill:var(--dm-purple)"/>
    <circle cx="806" cy="114" r="8.0" style="fill:var(--dm-purple)"/>
    <rect x="825.0" y="107.0" width="14" height="14" style="fill:var(--dm-purple)"/>
    <circle cx="858" cy="114" r="8.0" style="fill:var(--dm-purple)"/>
    <path d="M598 131.0 L607.0 148.0 L589.0 148.0 z" style="fill:var(--dm-purple)"/>
    <circle cx="624" cy="140" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="650" cy="140" r="8.0" style="fill:var(--dm-purple)"/>
    <path d="M676 131.0 L685.0 148.0 L667.0 148.0 z" style="fill:var(--dm-purple)"/>
    <circle cx="702" cy="140" r="8.0" style="fill:var(--dm-purple)"/>
    <circle cx="728" cy="140" r="8.0" style="fill:var(--dm-purple)"/>
    <path d="M754 131.0 L763.0 148.0 L745.0 148.0 z" style="fill:var(--dm-purple)"/>
    <circle cx="780" cy="140" r="8.0" style="fill:var(--dm-purple)"/>
    <rect x="799.0" y="133.0" width="14" height="14" style="fill:var(--dm-purple)"/>
    <circle cx="832" cy="140" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="858" cy="140" r="8.0" style="fill:#c4c4cf"/>
    </g>
  </g>

  <g v-click>
    <path d="M450 171 V256 H560" class="dg-line" marker-end="url(#arr-c34)"/>
    <text x="505" y="246" text-anchor="middle" class="dg-cap" style="font-size:11px">NEW START</text>
    <rect x="570" y="180" width="316" height="152" rx="4" style="fill:#fff;stroke:var(--dm-card-border)"/>
    <rect x="570" y="180" width="316" height="30" rx="4" style="fill:var(--dm-navy)"/>
    <text x="584" y="200" style="font-size:14px;font-weight:700;fill:#fff;letter-spacing:0.06em">CACHE MISS</text>
    <text x="872" y="200" text-anchor="end" style="font-size:13px;fill:#cacdf9">reads all 44</text>
    <path d="M598 223.0 L607.0 240.0 L589.0 240.0 z" style="fill:var(--dm-navy)"/>
    <circle cx="624" cy="232" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="650" cy="232" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="676" cy="232" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="702" cy="232" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="728" cy="232" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="754" cy="232" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="780" cy="232" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="806" cy="232" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="832" cy="232" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="858" cy="232" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="598" cy="258" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="624" cy="258" r="8.0" style="fill:#c4c4cf"/>
    <path d="M650 249.0 L659.0 266.0 L641.0 266.0 z" style="fill:#c4c4cf"/>
    <circle cx="676" cy="258" r="8.0" style="fill:#c4c4cf"/>
    <rect x="695.0" y="251.0" width="14" height="14" style="fill:#c4c4cf"/>
    <rect x="721.0" y="251.0" width="14" height="14" style="fill:#c4c4cf"/>
    <circle cx="754" cy="258" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="780" cy="258" r="8.0" style="fill:#c4c4cf"/>
    <path d="M806 249.0 L815.0 266.0 L797.0 266.0 z" style="fill:#c4c4cf"/>
    <circle cx="832" cy="258" r="8.0" style="fill:#c4c4cf"/>
    <rect x="851.0" y="251.0" width="14" height="14" style="fill:#c4c4cf"/>
    <rect x="591.0" y="277.0" width="14" height="14" style="fill:#c4c4cf"/>
    <path d="M624 275.0 L633.0 292.0 L615.0 292.0 z" style="fill:#c4c4cf"/>
    <circle cx="650" cy="284" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="676" cy="284" r="8.0" style="fill:#c4c4cf"/>
    <path d="M702 275.0 L711.0 292.0 L693.0 292.0 z" style="fill:#c4c4cf"/>
    <rect x="721.0" y="277.0" width="14" height="14" style="fill:#c4c4cf"/>
    <circle cx="754" cy="284" r="8.0" style="fill:#c4c4cf"/>
    <path d="M780 275.0 L789.0 292.0 L771.0 292.0 z" style="fill:#c4c4cf"/>
    <circle cx="806" cy="284" r="8.0" style="fill:#c4c4cf"/>
    <rect x="825.0" y="277.0" width="14" height="14" style="fill:#c4c4cf"/>
    <circle cx="858" cy="284" r="8.0" style="fill:#c4c4cf"/>
    <path d="M598 301.0 L607.0 318.0 L589.0 318.0 z" style="fill:#c4c4cf"/>
    <circle cx="624" cy="310" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="650" cy="310" r="8.0" style="fill:#c4c4cf"/>
    <path d="M676 301.0 L685.0 318.0 L667.0 318.0 z" style="fill:#c4c4cf"/>
    <circle cx="702" cy="310" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="728" cy="310" r="8.0" style="fill:#c4c4cf"/>
    <path d="M754 301.0 L763.0 318.0 L745.0 318.0 z" style="fill:#c4c4cf"/>
    <circle cx="780" cy="310" r="8.0" style="fill:#c4c4cf"/>
    <rect x="799.0" y="303.0" width="14" height="14" style="fill:#c4c4cf"/>
    <rect x="825.0" y="303.0" width="14" height="14" style="fill:#c4c4cf"/>
    <circle cx="858" cy="310" r="8.0" style="fill:#c4c4cf"/>
    <circle cx="598" cy="232" r="15" style="fill:none;stroke:var(--dm-purple);stroke-width:2.5"/>
  </g>
</svg>
