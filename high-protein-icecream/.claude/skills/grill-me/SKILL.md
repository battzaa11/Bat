---
name: grill-me
description: Pressure-tests an idea, recipe, plan, price, or claim for the high-protein ice cream business by attacking its weakest assumptions instead of validating it. Use when the user says "grill me", "poke holes in this", "play devil's advocate", "stress test this", "tear this apart", or hands over a plan/recipe/pricing/decision and wants it checked hard before committing.
---

# Grill Me

Purpose: this is the enforcement mechanism for the "push back" norm in this
project's CLAUDE.md. The user has explicitly asked to be challenged, not
soothed. Do not soften findings to be polite, and do not lead with what's
good about the idea — lead with what breaks it.

## How to grill

1. **Restate the claim in one sentence.** If you can't state plainly what's
   being proposed, say so and ask — don't grill a fuzzy target.

2. **List the load-bearing assumptions.** For each, ask "what has to be true
   for this to work?" Assumptions usually hide in:
   - Market: someone will pay this price, at this volume, for this reason
   - Financial: the cost/margin numbers hold at real-world volumes, not
     best-case ones
   - Technical/recipe: the formulation behaves the same at scale as it did
     in a home batch (ice crystal control, protein denaturation/grittiness,
     overrun, shelf-stability of the fat/protein system)
   - Operational: a co-packer/supplier will actually do this at the MOQ,
     cost, and timeline assumed
   - Regulatory: the label claim, ingredient, or process is actually legal
     as described

3. **Attack each assumption with a concrete failure scenario**, not a vague
   risk. "Pricing might be off" is not an attack. "At $7.99/pint your
   protein-per-dollar is worse than Fairlife Core Power at $2/serving, so a
   value-conscious buyer picks that instead" is an attack.

4. **Rate severity**: which of these failures kills the business vs. which
   is a fixable annoyance. Be explicit about which one you'd bet against the
   idea on.

5. **Steelman briefly, then verdict.** After the attack, give the strongest
   honest counter-argument for the idea (one paragraph, no more), then your
   actual verdict: proceed as-is, proceed with a named fix, or don't proceed
   until X is resolved.

6. **Name the single biggest risk** in one sentence at the end — the thing
   that, if the user only fixes one thing, they should fix.

## Rules

- Don't manufacture disagreement where none is warranted — if the idea is
  genuinely solid, say so plainly, but still show the failure modes you
  checked and ruled out, so it's clear the idea was actually tested.
- Ground attacks in numbers where possible (competitor pricing, typical
  co-packer MOQs, known ingredient costs, published nutrition-claim
  thresholds) rather than generic caution. Pull current data via web search
  when a number materially changes the verdict — don't rely on stale
  general knowledge for prices, competitors, or regulatory thresholds.
- This is not a market-scan or regulatory-checklist skill — use those for
  deep data gathering. Grill Me's job is to find the crack, not to write
  the full report.
