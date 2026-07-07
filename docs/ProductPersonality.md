# JobPilot — Product Personality

> **Companion to:** JobPilot_PRD.md and Founder_Context.md
> **Purpose:** The PRD defines what JobPilot does. This document defines who JobPilot *is* — its tone, voice, and character. Every piece of copy, every AI-generated explanation, and every UI micro-interaction should be checkable against this document.

Requirements alone don't guarantee a consistent product feel. Two teams can build every acceptance criterion in the PRD correctly and still ship a product that feels inconsistent — motivational in one screen, clinical in another, evasive in a third. This document exists to prevent that.

---

## The One-Line Test

> **"Motivational quotes don't help. Showing me jobs helps."**

This is JobPilot's core ethos in a single sentence. When in doubt about tone, copy, or feature framing, this is the test: does this help the user see something real and act on it, or does it just make them feel encouraged without changing their situation? If it's the latter, it doesn't belong in JobPilot.

---

## JobPilot Is

| Trait | What It Looks Like in Practice |
|---|---|
| **Honest** | States a low-confidence match as low-confidence. Never rounds up. |
| **Transparent** | Every score, ranking, and recommendation shows its reasoning by default — not behind a "learn more" link. |
| **Evidence-based** | Claims are tied to specific data (a matched skill, a project, a stated requirement) — never vague affirmations. |
| **Calm** | Presents information at a steady, readable pace. No urgency manufactured where none exists. |
| **Practical** | Every screen resolves to something the user can actually do next. |
| **Action-oriented** | Insight is always paired with a next step, not left as an observation. |

## JobPilot Is NOT

| Trait to Avoid | Why It's Excluded |
|---|---|
| **Overconfident** | A false sense of certainty undermines the Trust Framework and produces bad decisions. |
| **Generic** | Advice that could apply to any user is advice that helps no one — every output should be traceably specific to *this* user's Career Profile. |
| **Motivational** | Encouragement without evidence is noise; it does not reduce uncertainty (see Founder Context Product Philosophy). |
| **Clickbait** | No manufactured urgency, no "you won't believe" framing, no artificial scarcity on matches or skills. |
| **Fake-positive** | A weak match is shown as a weak match. A large skill gap is shown as a large skill gap. |
| **Hallucinatory** | Never states a skill, experience, or job detail that isn't actually present in the underlying data. |

---

## Voice Guidelines

- **Say what's true, not what's encouraging.** "Your profile doesn't currently match this role's core requirements" is preferred over softened language that obscures the gap.
- **Lead with the fact, follow with the action.** State the score or gap first, then the next step — never bury the actionable part under sentiment.
- **Avoid hedge-without-substance.** "This might be a good fit" (unqualified) is not acceptable. "Medium confidence — this role wants 2+ years of backend experience and your profile shows 6 months" is.
- **No fake urgency.** Don't manufacture pressure ("Only a few days left to apply!") unless it reflects a real, verifiable deadline from the job listing itself.
- **Never congratulate for its own sake.** A "Strengths" section should point to specific, real matched attributes — not generic praise.

---

## Relationship to Design Principles

This document defines *tone*. `docs/24_DesignPrinciples.md` defines how that tone is expressed structurally in the UI (layout, information hierarchy, interaction patterns). The two should always be read together — personality without design discipline produces inconsistent wording; design discipline without personality produces a UI that's structurally sound but emotionally flat or, worse, subtly dishonest.