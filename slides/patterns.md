---
theme: ./theme
title: Slide patterns
layout: default
tag: Patterns
---

# One question is never <span class="dm-accent">one call</span>

<!--
Pattern 1: a diagram that builds up. Click state 01 shows only what the first sentence mentions (the message and the agent). Each row appears on its own click, when the speaker mentions it, and stays, because the rows add up to one picture. Use this the first time any diagram is shown. Inline SVG with the .dg classes from theme/styles/dm-components.css. Arrow marker ids must be unique per slide: arr-NN with the outline number.

[click] Reasoning: N LLM calls in the tool loop.

[click] Retrieval: three calls.

[click] Vision: one sub-agent per page.

[click] So 100 users are not 100 requests.
-->

<svg class="dg" viewBox="0 0 860 280">
  <defs>
    <marker id="arr-p1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <circle cx="50" cy="140" r="7" fill="#080635"/>
  <text x="50" y="166" text-anchor="middle" class="dg-note">1 user message</text>
  <path d="M60 140 H178" class="dg-line" marker-end="url(#arr-p1)"/>
  <g class="dg-solid">
    <rect x="182" y="114" width="130" height="52" rx="3"/>
    <text x="196" y="133" class="dg-cap">ORCHESTRATOR</text>
    <text x="196" y="153" style="font-size:15px;font-weight:700">Knowledge agent</text>
  </g>
  <g v-click>
    <path d="M312 140 C 345 140, 345 60, 378 60" class="dg-line-soft"/>
    <text x="388" y="48" class="dg-cap">REASONING</text>
    <text x="470" y="48" class="dg-note">LLM · tool-call loop</text>
    <rect x="388" y="56" width="18" height="18" class="dg-block"/>
    <rect x="412" y="56" width="18" height="18" class="dg-block"/>
    <rect x="436" y="56" width="18" height="18" class="dg-block"/>
    <rect x="460" y="56" width="18" height="18" class="dg-block"/>
    <rect x="484" y="56" width="18" height="18" class="dg-block-soft"/>
    <text x="514" y="72" style="font-size:20px;font-weight:700;font-style:italic">× N</text>
  </g>
  <g v-click>
    <path d="M312 140 H378" class="dg-line-soft"/>
    <text x="388" y="128" class="dg-cap">RETRIEVAL</text>
    <text x="470" y="128" class="dg-note">search index · documents + metadata</text>
    <rect x="388" y="136" width="18" height="18" class="dg-block"/>
    <rect x="412" y="136" width="18" height="18" class="dg-block"/>
    <rect x="436" y="136" width="18" height="18" class="dg-block"/>
    <text x="466" y="152" style="font-size:20px;font-weight:700;font-style:italic">× 3</text>
  </g>
  <g v-click>
    <path d="M312 140 C 345 140, 345 220, 378 220" class="dg-line-soft"/>
    <text x="388" y="208" class="dg-cap">VISION</text>
    <text x="470" y="208" class="dg-note">one throwaway sub-agent per page</text>
    <rect x="388" y="216" width="18" height="18" class="dg-block"/>
    <rect x="412" y="216" width="18" height="18" class="dg-block"/>
    <rect x="436" y="216" width="18" height="18" class="dg-block"/>
    <rect x="460" y="216" width="18" height="18" class="dg-block"/>
    <rect x="484" y="216" width="18" height="18" class="dg-block"/>
    <rect x="508" y="216" width="18" height="18" class="dg-block-soft"/>
    <rect x="532" y="216" width="18" height="18" class="dg-block-soft"/>
    <rect x="556" y="216" width="18" height="18" class="dg-block-soft"/>
    <text x="586" y="232" style="font-size:20px;font-weight:700;font-style:italic">× N</text>
  </g>
</svg>

<div v-click class="mt-2">
<DmBanner tone="authentic">100 users ≠ 100 requests</DmBanner>
</div>


---
layout: default
tag: Patterns
practice: true
---

# Every hop checks <span class="dm-accent">who's calling</span>

<!--
Pattern 2: a diagram the audience has already seen built returns as grey context, and only the new elements appear on top. Only use this when the same diagram was built earlier with pattern 1 (slide 20 reuses slide 10, slide 9 reuses slide 3). The geometry is the one of slide 10, copied as is: same boxes, same coordinates, same marker style. Everything that was built before sits inside one dg-dim group. The keys (dg-key) are drawn after that group, so they stay full strength; they appear one by one and stay (they add up). The caption under the diagram follows the clicks through $clicks (v-switch would add its own clicks), so only the current hop is explained. On outline slide 10, the first time this diagram is shown, build it group by group with pattern 1 and no keys.

[click] The user signs in with their company identity.

[click] The gateway checks the token.

[click] The agent calls retrieval with its own key plus the user's token.

[click] The policy engine decides what this user may see.
-->

<svg class="dg" viewBox="0 60 860 280">
  <defs>
    <marker id="arr-p2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-dim">
  <g>
    <g transform="translate(22 108)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
    <text x="22" y="134" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>
    <g class="dg-group"><rect x="44" y="70" width="380" height="96" rx="6"/></g>
    <text x="54" y="88" class="dg-cap">ENTRYPOINT</text>
    <g class="dg-node">
      <rect x="54" y="100" width="100" height="40" rx="3"/>
      <text x="104" y="125" text-anchor="middle" style="font-size:14px">Chat client</text>
      <rect x="184" y="100" width="100" height="40" rx="3"/>
      <text x="234" y="117" text-anchor="middle" style="font-size:14px">API</text>
      <text x="234" y="133" text-anchor="middle" style="font-size:14px">gateway</text>
      <rect x="304" y="100" width="110" height="40" rx="3"/>
      <text x="359" y="117" text-anchor="middle" style="font-size:13px">Web application</text>
      <text x="359" y="133" text-anchor="middle" style="font-size:13px">firewall</text>
    </g>
    <path d="M36 112 H52" class="dg-line" marker-end="url(#arr-p2)"/>
    <path d="M154 120 H182" class="dg-line" marker-end="url(#arr-p2)"/>
    <path d="M284 120 H302" class="dg-line" marker-end="url(#arr-p2)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="442" y="70" width="276" height="86" rx="6"/></g>
    <text x="452" y="88" class="dg-cap">ORCHESTRATION</text>
    <g class="dg-solid">
      <rect x="452" y="100" width="256" height="40" rx="3"/>
      <text x="580" y="125" text-anchor="middle" style="font-size:14px">Agent orchestration</text>
    </g>
    <g class="dg-group"><rect x="736" y="70" width="124" height="86" rx="6"/></g>
    <text x="746" y="88" class="dg-cap">LLM</text>
    <g class="dg-node">
      <rect x="746" y="100" width="104" height="40" rx="3"/>
      <text x="798" y="125" text-anchor="middle" style="font-size:14px">LLM</text>
    </g>
    <path d="M414 120 H450" class="dg-line" marker-end="url(#arr-p2)"/>
    <path d="M708 120 H744" class="dg-line" marker-start="url(#arr-p2)" marker-end="url(#arr-p2)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="442" y="176" width="276" height="76" rx="6"/></g>
    <text x="452" y="194" class="dg-cap">TOOLS AND ACTIONS</text>
    <g class="dg-node">
      <rect x="452" y="204" width="256" height="38" rx="3"/>
      <text x="580" y="228" text-anchor="middle" style="font-size:14px">Retrieval API</text>
    </g>
    <path d="M660 140 V202" class="dg-line" marker-end="url(#arr-p2)"/>
    <g class="dg-node">
      <rect x="746" y="196" width="104" height="44" rx="3"/>
      <text x="798" y="215" text-anchor="middle" style="font-size:14px">Policy</text>
      <text x="798" y="231" text-anchor="middle" style="font-size:14px">engine</text>
    </g>
    <path d="M708 223 H744" class="dg-line" marker-start="url(#arr-p2)" marker-end="url(#arr-p2)"/>
  </g>
  <g>
    <g class="dg-group"><rect x="442" y="272" width="276" height="62" rx="6"/></g>
    <text x="452" y="289" class="dg-cap">INTERNAL KNOWLEDGE</text>
    <g class="dg-node">
      <rect x="452" y="296" width="256" height="30" rx="3"/>
      <text x="580" y="316" text-anchor="middle" style="font-size:14px">Data</text>
    </g>
    <path d="M660 242 V294" class="dg-line" marker-end="url(#arr-p2)"/>
    <g class="dg-group"><rect x="184" y="272" width="240" height="62" rx="6"/></g>
    <text x="194" y="289" class="dg-cap">MONITORING</text>
    <g class="dg-node">
      <rect x="194" y="296" width="220" height="30" rx="3"/>
      <text x="304" y="316" text-anchor="middle" style="font-size:14px">Tracing</text>
    </g>
    <path d="M442 134 H433 V311 H416" class="dg-line" fill="none" marker-end="url(#arr-p2)"/>
  </g>
  </g>
  <!-- keys: one per click, they stay, drawn outside the dimmed group -->
  <g v-click class="dg-key" transform="translate(44 98)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <g v-click class="dg-key" transform="translate(234 90)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <g v-click class="dg-key" transform="translate(660 170)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
  <g v-click class="dg-key" transform="translate(746 196)"><circle r="10"/><path d="M-6 0 a2.6 2.6 0 1 0 5.2 0 a2.6 2.6 0 1 0 -5.2 0 M-0.8 0 H6 M4 0 V3"/></g>
</svg>

<div class="text-sm text-center mt-1" style="color: var(--dm-muted); min-height: 1.4rem">
{{ ["", "User signs in with a company identity", "The gateway checks the token", "The agent sends its own key plus the user&#39;s token", "The policy engine decides what this user may see"][$clicks] }}
</div>

---
layout: default
tag: Patterns
---

# Three levers <span class="dm-accent">cut the bill</span>

<!--
Pattern 3: separate points. Each point appears when the speaker mentions it, and the earlier ones dim once the next one appears. The v-click sits on the outer element and the $clicks dimming on the inner one: never both on the same element. dg-dim is the only dimming class in the deck.

[click] Caching: repeated input costs a fraction.

[click] Smaller models: a mini model reads slide images.

[click] Fewer turns: one tool instead of a skill chain.
-->

<div class="grid grid-cols-3 gap-6 mt-10">
  <div v-click><div :class="$clicks > 1 ? 'dg-dim' : ''" class="text-center" style="transition: opacity 0.3s">
    <div class="i-ph-database-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 font-bold">Caching</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">Repeated input at ~0.1× price</div>
  </div></div>
  <div v-click><div :class="$clicks > 2 ? 'dg-dim' : ''" class="text-center" style="transition: opacity 0.3s">
    <div class="i-ph-arrows-down-up-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 font-bold">Smaller models</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">Mini model for slide images</div>
  </div></div>
  <div v-click><div class="text-center">
    <div class="i-ph-arrows-clockwise-bold text-5xl mx-auto" style="color: var(--dm-purple)" />
    <div class="mt-3 font-bold">Fewer turns</div>
    <div class="text-sm mt-1" style="color: var(--dm-muted)">One tool instead of a skill chain</div>
  </div></div>
</div>

---
layout: default
tag: Patterns
practice: true
---

# When the path never changes, <span class="dm-accent">make it code</span>


<!--
Pattern 4: numbers. At most two Stat per slide, each on its own click. A v-mark draws attention to the one phrase that matters at the moment it is said.

[click] Tokens per question: from about 40 thousand to about one thousand.

[click] Time to answer: from a minute and a half to 20 seconds.

[click] Skills to discover the path, tools once it's stable.
-->

<div class="grid grid-cols-2 gap-16 mt-10 px-16">
  <div v-click><Stat value="40k → 1k" label="tokens per question" /></div>
  <div v-click><Stat value="1m30s → 20s" label="time to answer" /></div>
</div>

<div v-click class="mt-10 text-center">
Skills to discover the path, <span v-mark.underline.purple="3">tools once it's stable</span>
</div>

---
layout: default
tag: Patterns
clicks: 4
---

# The map: <span class="dm-accent">DmMap</span>

<!--
Pattern 5, the map. DmMap is the component map of slide 3 as one inline SVG. It builds one step per click on slide 3 and returns in grey on slide 9, with the same geometry. All props are plain values, so a page binds them to $clicks and the component keeps no state. Always give it a unique uid (the slide number is fine): it is the stem of the marker ids, so two maps never clash. Always set a width when the slide has other content: style="width: 86%; margin: 0 auto". The three questions are not on the map: they live on the anchor (next pattern).

Props: uid (string, required). step (number, optional, 0 to 3: 0 the laptop (orchestration, LLM, tools), 1 adds the entrypoint, 2 knowledge, memory and monitoring, 3 outside systems; default: all). dim (boolean, the whole map as grey context, as on slide 9).

Usage lines: slide 3: <DmMap uid="03" :step="Math.min($clicks, 3)" /> with clicks: 4 and, on click 4, a dashed violet area in the slot around everything except the LLM. Slide 9: <DmMap uid="12" dim style="width: 74%; flex: none"> with the Buy and Build badges in the slot.

Default slot: whatever you put inside <DmMap> is drawn inside the svg, on top of the map, in the map's own coordinates (viewBox 0 -22 860 372). Centres: Entrypoint 120,175 · Orchestration 410,175 · LLM 770,175 · Internal knowledge 305,31 · Tools and actions 515,31 · Outside systems 765,31 · Memory 305,317 · Monitoring 515,317. Arrows run Entrypoint-Orchestration at y 160 and 190 (x 190 to 298) and Orchestration-LLM at y 160 and 190 (x 520 to 698). Marker ids for your own arrows: arr-<uid> (navy), arrp-<uid> (violet), arrc-<uid> (coral). The demo on this slide draws a violet ring on the LLM and a coral arrow into Outside systems; this is how slide 9 adds its pieces.

[click] step 1: the entrypoint and the orchestration.

[click] step 2: the LLM, the loop.

[click] step 3: the tools and actions.

[click] step 4: the memory and the monitoring.
-->

<DmMap uid="p5" :step="$clicks + 1" style="width: 86%; margin: 0 auto">
  <circle cx="770" cy="175" r="52" fill="none" stroke="#543edc" stroke-width="3" stroke-dasharray="6 5"/>
  <path d="M765 -20 V0" class="dg-line" style="stroke:#fc6b51;stroke-width:3" :marker-end="`url(#arrc-p5)`"/>
</DmMap>

---
layout: default
tag: Patterns
clicks: 5
---

# The anchor: <span class="dm-accent">DmAnchor</span>

<!--
Pattern 6, the anchor. DmAnchor is the circuit of slide 4: a closed track that runs clockwise with no finish line, the three questions as stations on it, and the agent in the middle as a hub. "Is it safe?" (padlock) and "Will it scale?" (gauge) sit on the top straight under the small cap MAKE IT GOOD, "What does it cost?" (€ coin) at the bottom under MAKE IT EFFICIENT. The hub reads "Make it work · Earlier modules" with a grey tick, or "In production · with real users" once the agent is live. It is a loop, not a road: you can go live with only safety answered, and when something changes you join the track again, before safety. The questions are never pinned to a part of the agent. All props are plain values; always give it a unique uid (the slide number is fine), it is the stem of the marker ids.

Props: uid (string, required). step (number, slide 4 builds 0 to 4, and 5 is the state slide 11 opens in: 0 the hub alone, 1 the top straight with safe and scale, 2 the rest of the track with cost, 3 safety ticked and the hub live while scale and cost stay open (dashed), 4 the "Something changes" on-ramp in violet, 5 safety lit again and the rest muted). current ('safe' | 'scale' | 'cost', the lit station; the ones before it are ticked, the ones after it muted). compact (boolean, the track alone, cropped, with the lit question named in the middle under its phase: the corner of the goal slides, and slides 16 and 27). harm (number 0 to 2, with compact current="safe": the misuse cards beside the track, joined to the lit station; 1 shows INSIDERS ("See or do more than they should" → access controls), 2 adds OUTSIDERS × POWER ("Trick an agent that can do too much" → attackers and agent power); the newest card is lit). insidersDone (boolean, with harm: insiders ticked, outsiders marked NEXT). done (number, stations ticked in order: slide 58). again (boolean, the on-ramp joins and safety is asked again, earlier ticks fade). live (boolean, the hub shows In production). grey (boolean, labels and hub in grey: the callback on slide 58).

Usage lines: slide 4: <DmAnchor uid="04" :step="$clicks" style="width: 75%; margin: 2rem auto 0" /> with clicks: 4. The goal slides 11, 40 and 48: <DmAnchor uid="45" compact current="scale" /> inside a 36% wide corner box (see the goal pattern). Slide 16: <DmAnchor uid="20" compact current="safe" :harm="$clicks" style="width: 100%; margin-top: 4rem" /> with clicks: 2. Slide 27, the last click of the access remember: <DmAnchor v-else uid="31" compact current="safe" :harm="2" insidersDone style="width: 100%; margin-top: 4rem" /> (see the remember pattern). Slide 58: <DmAnchor uid="64" grey live :done="Math.min($clicks, 3)" :again="$clicks >= 4" style="width: 75%; margin: 2rem auto 0" /> with clicks: 4.

[click] make it good: safe and scale on the top straight.

[click] make it efficient: the track closes, with cost.

[click] safety ticked, the agent is live, scale and cost still open.

[click] something changes: the on-ramp joins before safety.

[click] safety asked again.
-->

<DmAnchor uid="p6" :step="$clicks" style="width: 75%; margin: 2rem auto 0" />

---
layout: default
tag: Patterns
clicks: 4
---

# One agent, three stages: <span class="dm-accent">DmAgents</span>

<!--
Pattern 7. DmAgents shows the one knowledge agent in three stages on one scale: READS (today), ACTS (what if: shares a document for you) and RUNS CODE (what if: writes a Python report and runs it). All texts live in the component, so the slides cannot drift: never retype them. One prop, rows, and the rows add up over three slides: rows 1 is the tiles and the scale (slide 12), rows 2 returns the tiles muted and adds WORST CASE in coral (slide 14), rows 3 returns rows 1 and 2 muted and compact and adds CONTAINED BY in navy, each with a small slide reference (slide 38). The newest row is the emphasised one. The component registers its own clicks, do not add v-click around it.

Click counts: rows 1 = 4 clicks (tile, tile, tile, the scale). rows 2 = 3 clicks (one worst case per stage). rows 3 = 4 clicks (rows 1 and 2 return on the first, then one containment per stage). Set clicks in the frontmatter to match, and use the same count for any speaker notes.

The stage icons (magnifying glass, share network, terminal window) belong to the stages: other slides that point at a stage reuse them (slide 33's staircase, the ACTS tile on slide 23).

Usage lines: slide 12: <DmAgents :rows="1" />. Slide 14: <DmAgents :rows="2" />. Slide 38: <DmAgents :rows="3" />. The demo on this slide is rows 3, the fullest state.

[click] rows 1 and 2 come back muted.

[click] reads: what contains it.

[click] acts.

[click] runs code.
-->

<DmAgents :rows="3" />

---
layout: default
tag: Patterns
clicks: 4
---

# The bill: <span class="dm-accent">DmBill</span>

<!--
Pattern 8. DmBill is the four-term bill: QUESTIONS × TURNS × TOKENS PER TURN × PRICE PER TOKEN, each with its gloss. The texts live in the component. Props: lit (array of term keys to highlight: 'questions' | 'turns' | 'tokens' | 'price'; none = all neutral), size ('strip' | 'full'; default 'strip').

size="strip" is the thin version for slides 49 to 56: drop it in at the top of the body and put the slide's own content below. Bind lit to $clicks when the lit term moves: :lit="[['questions'], ['turns'], ['tokens'], ['price']][$clicks - 1]" (an empty or undefined value is fine). Slide 49 shows all four lit: <DmBill :lit="['questions', 'turns', 'tokens', 'price']" />.

size="full" is slide 57: the same four terms bigger, with one lever under each term through named slots, one slot per term key (#questions, #turns, #tokens, #price). Wrap each lever as <div v-click class="dmb-lever-item">text</div> so it appears on its own click and gets its own connector line. The demo below is exactly that. The last click of slide 57 should end on the full strip; slide 57 uses this as its whole body.

[click] questions: the first lever.

[click] turns: the second lever.

[click] tokens: the third lever.

[click] price: the fourth lever.
-->

<DmBill size="full" :lit="[['questions'], ['turns'], ['tokens'], ['price']][$clicks - 1]">
  <template #questions><div v-click class="dmb-lever-item">budgets</div></template>
  <template #turns><div v-click class="dmb-lever-item">step limits, code for fixed paths</div></template>
  <template #tokens><div v-click class="dmb-lever-item">skills on demand</div></template>
  <template #price><div v-click class="dmb-lever-item">caching, a smaller model, routing</div></template>
</DmBill>

---
layout: default
tag: Patterns
clicks: 4
---

# Remember: <span class="dm-accent">access</span>

<!--
Pattern 9, the remember slide. It closes a part of the course. The small cap "REMEMBER", one sentence at statement size, and three chips that appear one per click. The title is "Remember: <topic>". On the last click the body swaps for the anchor: the v-if on $clicks hides the sentence and chips and shows DmAnchor compact with current="safe", both misuse cards and insidersDone, so the transition to the next part is one picture. This is the slide 27 pattern (access done, outsiders NEXT). The chips use v-click on clicks 1 to 3; the swap is click 4, so set clicks: 4 in the frontmatter. Do not put v-click inside the DmAnchor branch.

Two remember slides have a component as body instead: slide 38 uses <DmAgents :rows="3" /> after its sentence and three chips, and slide 57 uses <DmBill size="full"> with the lever slots (see the two patterns before). The cap, sentence and chips are only for 31 and the other text-only remembers.

[click] first chip.

[click] second chip.

[click] third chip.

[click] the body swaps for the anchor: insiders are done, outsiders × power come next.
-->

<div v-if="$clicks < 4">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">REMEMBER</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Identity travels with every call, the systems around the agent check it, and the agent never decides.</p>
  <div class="grid grid-cols-3 gap-4 mt-10">
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">Who is calling</div><div style="color: var(--dm-muted)">→ a token on every call</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">What they may see</div><div style="color: var(--dm-muted)">→ the policy engine decides</div></div>
    <div v-click class="px-4 py-3 rounded-lg" style="background: var(--dm-surface)"><div class="font-bold">What the agent may do</div><div style="color: var(--dm-muted)">→ limits in the API, a human for the big ones</div></div>
  </div>
</div>
<DmAnchor v-else uid="p9" compact current="safe" :harm="2" insidersDone style="width: 100%; margin-top: 4rem" />

---
layout: default
tag: Patterns
practice: true
---

# One person, <span class="dm-accent">one glyph</span>

<!--
Pattern 10, the user glyph. Every person in a diagram is this one shape: a head and shoulders in navy (#080635), with the word "User" under it in dg-note. Never draw a stick figure and never use another icon for a person. It is defined once, here, and copied as is: only the translate moves it. The glyph is 24 wide and about 26 high, centred on the point you translate to. Put the label 26 below the glyph centre, at the same x, with text-anchor="middle". Slide 10 uses it at translate(22 108) with the label at y=134.

<g transform="translate(22 108)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
<text x="22" y="134" text-anchor="middle" class="dg-note" style="font-size:13px">User</text>

An arrow into the first box starts 14 right of the glyph centre: <path d="M36 108 H52" class="dg-line" marker-end="url(#arr-NN)"/>.
-->

<svg class="dg" viewBox="0 0 860 200" style="max-height: 14rem">
  <defs>
    <marker id="arr-p10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g transform="translate(60 90) scale(3)" fill="#080635"><circle cx="0" cy="-9" r="6"/><path d="M-12 11 C-12 2 -6 -2 0 -2 C6 -2 12 2 12 11 Z"/></g>
  <text x="60" y="160" text-anchor="middle" class="dg-note" style="font-size:16px">User (shown at 3×)</text>
  <path d="M120 90 H190" class="dg-line" marker-end="url(#arr-p10)"/>
  <g class="dg-node"><rect x="196" y="62" width="150" height="56" rx="3"/><text x="271" y="96" text-anchor="middle" style="font-size:15px">Chat client</text></g>
</svg>

---
layout: default
tag: Patterns
clicks: 2
---

# The goal: <span class="dm-accent">what and at what cost</span>

<!--
Pattern 11, the goal slide. It opens every section and each part of "Is it safe?" (slides 6, 11, 17, 28, 40, 48). Before the first click only the title and, when the outline says so, a small opener (an example, an evidence card, the anchor in the corner). Click 1: the small cap "GOAL" and one sentence at statement size. Click 2: the small cap "TRADE-OFF" and one line at body size. Nothing else: no bullets, no icons. When the section answers one of the three questions (11, 40, 48), the anchor sits small in the top-right corner from arrival: <DmAnchor uid="NN" compact current="safe|scale|cost" />, absolutely positioned, 36% wide. Keep the goal and trade-off at max-width 55% so they clear it. When the outline gives an opener that dims, wrap it in a div with :class="{ 'dg-dim': $clicks >= 1 }". The demo is slide 40.

[click] the goal.

[click] the trade-off.
-->

<div style="position: absolute; top: 1.2rem; right: 3.2rem; width: 36%"><DmAnchor uid="p11" compact current="scale" /></div>
<div v-click style="margin-top: 5rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">GOAL</div>
  <p class="font-bold" style="font-size: 2rem; line-height: 1.3; margin-top: 0.6rem; color: var(--dm-navy)">Know how many users it holds, at a speed they accept, before they show up.</p>
</div>
<div v-click style="margin-top: 2rem; max-width: 55%">
  <div style="font-family: ui-monospace, Menlo, monospace; font-size: 0.8rem; letter-spacing: 0.14em; color: var(--dm-purple)">TRADE-OFF</div>
  <p style="font-size: 1.25rem; margin-top: 0.4rem; color: var(--dm-navy)">More capacity, a bigger bill: size it for the load you expect.</p>
</div>

---
layout: default
tag: Patterns
---

# The access strip: <span class="dm-accent">three questions</span>

<!--
Pattern 12, the access strip. The three access questions as a thin strip at the top of the body, on slides 18 (who is calling lit), 21 and 22 (the first ticked, what they may see lit) and 23 (the first two ticked, what the agent may do lit). It is there from arrival and never animates: the lit chip says which question this slide answers. Ticked: a ✓ before the text, muted. Lit: navy background, white text. Grey: surface background, muted text. Put the slide's own content under it. The demo is slide 21.
-->

<div class="flex gap-3" style="font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; letter-spacing: 0.12em">
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-surface); color: var(--dm-muted)">✓ WHO IS CALLING</div>
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-navy); color: #fff">WHAT THEY MAY SEE</div>
  <div class="px-3 py-1 rounded-full" style="background: var(--dm-surface); color: var(--dm-muted)">WHAT THE AGENT MAY DO</div>
</div>

---
layout: default
tag: Patterns
---

# A real incident: <span class="dm-accent">DmEvidence</span>

<!--
Pattern 13, the evidence card. A real incident as a screenshot from public/incidents/, cropped to its headline, slightly tilted, with no label line under it: the screenshot speaks for itself. The screenshot shows vendor names as published; that is the one allowed exception to the names rule. Props: src (the path under public, e.g. /incidents/40-amazon-q.png), tilt (degrees, default -1.2), height (the crop, default 19rem). Slides 23, 30, 32 and 35 show it alone in state 01 and replace it on click 1 (v-if="$clicks < 1"); slide 28 opens with it and dims it on click 1; slide 13 stacks three, one per click, each absolutely positioned with its own small offset and tilt (for example -2, 1, -0.5 degrees) so the earlier ones peek out. The source URL goes in the speaker notes and the outline, never on the card.
-->

<DmEvidence src="/incidents/40-amazon-q.png" />
