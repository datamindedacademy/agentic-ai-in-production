---
layout: default
outline: 40
tag: Scale and cost
---

# Let the gateway <span class="dm-accent">pick the model</span>

<!--
Put a gateway between your agent and the models, and it can be the switchboard.

[click] Easy requests go to a small model, hard ones to a big one. Some gateways do it with simple rules, like length or code in the question; Azure's model router is itself a small trained model that reads the prompt and picks. The research says it can work: RouteLLM saved up to 85% on one benchmark while keeping 95% of the big model's quality, though only 35 to 45% on others, and with 2024 models.

[click] Second job: when a deployment answers "too many requests", the gateway sends the call to another deployment or model instead of failing, and spreads load across several. APIM backend pools and circuit breakers do this; LiteLLM calls it fallbacks.

[click] Two cautions. The router is only as good as your eval from the last slide. And switching models mid-conversation throws away the cache, so for an agent route per task, like Atlas's vision agents, not per turn.
-->

<svg class="dg" viewBox="0 0 860 390" style="margin: 0.2rem auto 0; width: 94%">
  <defs>
    <marker id="arr-c38" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#080635"/></marker>
  </defs>
  <g class="dg-node"><rect x="20" y="170" width="130" height="56" rx="4"/></g>
  <text x="85" y="204" text-anchor="middle" style="font-size:17px;font-weight:700">Agent</text>
  <path d="M150 198 H238" class="dg-line" marker-end="url(#arr-c38)"/>
  <g class="dg-solid">
    <rect x="242" y="160" width="200" height="76" rx="4"/>
    <text x="342" y="205" text-anchor="middle" style="font-size:20px;font-weight:700">Gateway</text>
  </g>
  <g v-click>
    <text x="342" y="262" text-anchor="middle" class="dg-note" style="font-size:16px">Rules or a small router model</text>
    <path d="M442 185 C 520 185, 520 90, 600 90" class="dg-line" marker-end="url(#arr-c38)"/>
    <path d="M442 210 C 520 210, 520 198, 600 198" class="dg-line" marker-end="url(#arr-c38)"/>
    <text x="500" y="76" class="dg-cap" style="font-size:12px">EASY</text>
    <text x="500" y="238" class="dg-cap" style="font-size:12px">HARD</text>
    <g class="dg-node"><rect x="604" y="62" width="236" height="56" rx="4"/></g>
    <text x="722" y="96" text-anchor="middle" style="font-size:17px;font-weight:700">Small model</text>
    <g class="dg-node"><rect x="604" y="170" width="236" height="56" rx="4"/></g>
    <text x="722" y="204" text-anchor="middle" style="font-size:17px;font-weight:700">Big model</text>
  </g>
  <g v-click>
    <rect x="620" y="132" width="220" height="28" rx="14" style="fill:var(--dm-coral)"/>
    <text x="730" y="151" text-anchor="middle" style="font-size:14px;font-weight:700;fill:#fff">429 = too many requests</text>
    <path d="M722 226 V302" class="dg-line" style="stroke-dasharray:5 4" marker-end="url(#arr-c38)"/>
    <text x="736" y="270" style="font-size:15px;font-weight:700">fallback</text>
    <g class="dg-ghost"><rect x="604" y="306" width="236" height="56" rx="4"/></g>
    <text x="722" y="340" text-anchor="middle" class="dg-note" style="font-size:17px">Other deployment</text>
  </g>
  <g v-click>
    <g class="dg-node"><rect x="20" y="282" width="420" height="40" rx="20" style="stroke:var(--dm-navy)"/></g>
    <text x="230" y="308" text-anchor="middle" style="font-size:16px;font-weight:700">Test the router like a model</text>
    <g class="dg-node"><rect x="450" y="8" width="390" height="40" rx="20" style="stroke:var(--dm-navy)"/></g>
    <text x="645" y="34" text-anchor="middle" style="font-size:16px;font-weight:700">Switching mid-chat loses the cache</text>
  </g>
</svg>
