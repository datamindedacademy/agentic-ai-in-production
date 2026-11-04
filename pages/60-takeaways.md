---
layout: values
outline: 60
tag: Wrap-up
---

# Most of it is not even <span class="dm-accent">Agentic AI</span>

<style>
.dm-values-head h1, h1 { position: relative; top: 20px; }
.dm-values-row { gap: 2px !important; }
.tk { flex: 1 1 0; }
.tk :deep(.dm-badge-circle) { width: 140px; height: 140px; }
.tk :deep(.dm-badge-icon) { width: 62px; height: 62px; }
.tk :deep(.dm-badge-label) { font-size: 15px; max-width: 176px; min-height: 48px; }
</style>

<!--
If you remember five things.

[click] Buy the commodity, build what makes you different.

[click] Permissions live in the systems, never in the prompt.

[click] Load test and measure cost before launch, and put limits on both.

[click] Assume an injection will get through, and design so it can't do much.

[click] Give every power the least freedom it needs, and when code runs, the box is the boundary.

None of that is GenAI, and none of it is specific to Atlas. All of it is required.
-->

::badges::

<div v-click class="tk" style="margin-top:70px"><div :class="$clicks > 1 && $clicks < 5 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
<DmIconBadge tone="dark" icon="i-ph-shopping-cart-bold" label="Buy the commodity, build the difference" />
</div></div>
<div v-click class="tk" style="margin-top:70px"><div :class="$clicks > 2 && $clicks < 5 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
<DmIconBadge tone="dark" icon="i-ph-lock-key-bold" label="Permissions outside the LLM" />
</div></div>
<div v-click class="tk" style="margin-top:70px"><div :class="$clicks > 3 && $clicks < 5 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
<DmIconBadge tone="dark" icon="i-ph-gauge-bold" label="Measure and limit load and cost" />
</div></div>
<div v-click class="tk" style="margin-top:70px"><div :class="$clicks > 4 && $clicks < 5 ? 'dg-dim' : ''" style="transition: opacity 0.3s">
<DmIconBadge tone="dark" icon="i-ph-shield-warning-bold" label="Assume injection gets through" />
</div></div>
<div v-click class="tk" style="margin-top:70px"><div  style="transition: opacity 0.3s">
<DmIconBadge tone="dark" icon="i-ph-cube-bold" label="Least freedom per power" />
</div></div>
