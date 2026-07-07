# JobPilot — Product Loop

> **Companion to:** JobPilot_PRD.md
> **Purpose:** This is the heartbeat document for JobPilot. It defines the loops that make the product work at every timescale — from a single session to a multi-month career journey. Anyone designing onboarding, dashboard prioritization, notifications, or retention mechanics should treat this as required reading.

Every durable product is defined by a loop a user repeats without being forced to. GitHub has code → commit → pull request → repeat. Duolingo has lesson → XP → streak → repeat. JobPilot has four nested loops operating at four different timescales:

1. **Core Loop** — the long-term value cycle the entire product exists to support
2. **Daily Loop** — why a user opens JobPilot on a given morning
3. **Weekly Loop** — the rhythm of meaningful progress a user should feel week over week
4. **Long-Term Loop** — how Career DNA compounds over months into a genuinely differentiated asset

---

## 1. Core Loop

The Core Loop is JobPilot's fundamental unit of value. Every module in the PRD exists to serve exactly one stage of this loop.

```mermaid
flowchart TD
    A[Career Profile] --> B[Job Discovery]
    B --> C[Match Analysis]
    C --> D[Apply]
    D --> E[Track]
    E --> F[Improve Skills]
    F --> G[Higher Match Score]
    G --> H[More Opportunities]
    H --> A
```

**Why this loop matters:** it compounds. Unlike a job board, where searching harder doesn't fundamentally change your odds, completing one cycle of JobPilot's loop should measurably raise the user's Match Score and expand their pool of realistic opportunities. This is what makes the loop self-reinforcing rather than dependent on external motivation.

**Stage-by-stage ownership:**

| Stage | Owning Module |
|---|---|
| Career Profile | Career Profile module |
| Job Discovery | Job Discovery (Connector Architecture) |
| Match Analysis | Match Engine |
| Apply | Application Tracker (user-initiated, external action) |
| Track | Application Tracker |
| Improve Skills | Skill Gap Analysis |
| Higher Match Score / More Opportunities | Match Engine (re-scored against updated profile) |

---

## 2. Daily Loop

The Daily Loop is different from the Core Loop. The Core Loop is why JobPilot exists; the Daily Loop is why a user opens the app **this morning** rather than tomorrow or never.

```mermaid
flowchart TD
    A[Open JobPilot] --> B[New Opportunities]
    B --> C[Review Matches]
    C --> D[Apply]
    D --> E[Update Applications]
    E --> F[Learn One Skill]
    F --> G[Close App]
```

**Design implication:** the Dashboard's Priority 1 tier ("Today's Opportunities," per PRD Section 7) exists specifically to serve the first two stages of this loop. If a user opens JobPilot and doesn't immediately see something new or actionable, the Daily Loop breaks and retention suffers — this is why "Today's Opportunities" must always render first, above the fold, with no exceptions.

**What breaks this loop:**
- No new opportunities and no clear explanation why (see PRD Empty States).
- Match scores without explanations, forcing the user to guess rather than act.
- No clear single next skill to learn (Priority 4 — Learning tier), leaving the loop without a natural close.

---

## 3. Weekly Loop

The Weekly Loop is the rhythm of felt progress. A user should be able to answer, once a week, some version of: *"Am I better positioned than I was last week?"*

Suggested weekly rhythm (implementation detail deliberately light — see Open Questions in PRD for notification thresholds):

- **Start of week:** Dashboard reflects any newly discovered high-confidence matches since last visit.
- **Mid-week:** User reviews and updates Application Tracker status for anything moved forward (Applied → Interview, etc.).
- **End of week:** Skill Gap Analysis reflects any profile or application changes, surfacing whether the top-priority skill recommendation has shifted.

The Weekly Loop is what turns the Daily Loop from a repetitive check-in into a felt sense of forward motion. Without it, daily visits risk feeling like checking a static list rather than progressing through a career journey.

---

## 4. Long-Term Loop

The Long-Term Loop describes how Career Profile evolves into Career DNA over months, and why that evolution is the product's deepest, hardest-to-copy differentiator.

```mermaid
flowchart TD
    R[Resume] --> CP[Career Profile]
    CP --> AP[Applications]
    AP --> L[Learning]
    L --> PR[Projects]
    PR --> IO[Interview Outcomes]
    IO --> DNA[Career DNA]
```

Career DNA cannot be manufactured in a single session — it is **earned** through sustained engagement with the Core and Weekly Loops. This has two direct implications for the team:

1. **Career DNA should never be faked or approximated early to seem more advanced than it is.** A thin profile presented as if it were a rich, learned Career DNA violates the Trust Framework directly (see `docs/05_ProductPersonality.md` and PRD Section 16).
2. **Retention work should treat the first few months as an accumulation phase.** Success metrics tied to Career DNA quality (not just Career Profile completeness) should not be expected to show meaningful signal until users have completed multiple Core Loop cycles.

---

## How the Four Loops Relate

```mermaid
flowchart LR
    subgraph Daily[Daily Loop]
        D1[Open App] --> D2[Review & Act]
    end
    subgraph Weekly[Weekly Loop]
        W1[Felt Progress]
    end
    subgraph Core[Core Loop]
        C1[Profile → Match → Apply → Track → Improve]
    end
    subgraph LongTerm[Long-Term Loop]
        L1[Career DNA Compounds]
    end
    Daily --> Weekly --> Core --> LongTerm
```

Each outer loop is built from repeated cycles of the loop inside it. A single Daily Loop visit is a small step; many Daily Loops compose into a Weekly Loop of felt progress; many Weekly Loops compose into a full Core Loop cycle; and many Core Loop cycles are what actually produce Career DNA. Product decisions at any layer should be checked against whether they strengthen or weaken the loop above and below them.
