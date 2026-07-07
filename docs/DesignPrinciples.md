# JobPilot — Design Principles

> **Companion to:** JobPilot_PRD.md and `docs/05_ProductPersonality.md`
> **Purpose:** These principles govern UI/UX decisions before any Figma work begins. They exist to keep the interface consistent as multiple designers and engineers build out the product over time. When a design decision is ambiguous, it should be checked against this list before being checked against personal taste.

---

## The Principles

1. **One decision per screen.**
   Each screen should ask the user to make, or absorb, exactly one primary decision. Secondary information supports that decision; it doesn't compete with it.

2. **Every AI output explains why.**
   No score, ranking, or recommendation appears without a visible, plain-language explanation. This is not optional polish — it is a direct extension of the Trust Framework (PRD Section 16) and must be treated as a launch blocker if missing.

3. **Never hide uncertainty.**
   Low-confidence matches, incomplete profile data, and unavailable connectors are surfaced clearly, not smoothed over to make the product look more finished than it is.

4. **Show action before explanation.**
   Lead each section with what the user can *do*; let the reasoning support that action rather than precede it as a wall of context the user must read through first.

5. **Users should never wonder what to do next.**
   Every primary screen should resolve to a clear next action (see Dashboard's "Next Improvement Opportunity," PRD Section 7). If a user could reasonably ask "okay, so what now?" after viewing a screen, the screen is incomplete.

6. **No dark patterns.**
   No manufactured urgency, no pre-selected opt-ins that work against the user's interest, no obscured unsubscribe or data-deletion paths, no engagement-maximizing notification design. This extends directly from Founder Context's "users remain in control before every application" principle.

7. **Don't overwhelm with data.**
   Prioritize the fewest data points that support a confident decision over exhaustive detail. A Match Score with one clear reason beats a Match Score with ten weakly-weighted factors listed at once.

8. **Every screen answers: "What is my next best action?"**
   This is the single hardest test to apply and the most important. If a designer cannot point to the answer on a given screen, the screen needs another pass before it ships.

---

## How to Use This Document

When reviewing a design (in Figma, in a PR, or in a design critique), check it against each principle in order. A design that violates principle 2 (no visible explanation for an AI output) should be treated with the same severity as a functional bug — not a polish item to defer to a later release.

These principles are downstream of `docs/05_ProductPersonality.md` (JobPilot's tone) and upstream of every screen-level spec in the PRD. Where a PRD requirement and a design principle appear to conflict, the conflict should be raised as an explicit open question rather than silently resolved in either direction.