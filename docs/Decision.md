# Decision Log

**Version:** 1.0  
**Status:** Living Document  
**Product:** JobPilot

---

# Purpose

The Decision Log records significant product, engineering, architecture, and business decisions made during the development of JobPilot.

Its purpose is to:

- Preserve the reasoning behind important decisions.
- Avoid repeating past discussions.
- Help future contributors understand why choices were made.
- Record tradeoffs and assumptions.
- Identify decisions that may need revisiting.

This document is expected to evolve throughout the lifetime of the project.

---

# Decision Template

Every decision should follow the same structure.

## Decision ID

DEC-XXX

## Category

- Product
- Engineering
- Architecture
- AI
- UX
- Business

## Status

- Accepted
- Rejected
- Superseded
- Proposed

## Decision

Short description.

## Context

What problem were we trying to solve?

## Alternatives Considered

List all realistic alternatives.

## Decision

Explain the chosen solution.

## Why This Decision?

Explain the reasoning.

## Tradeoffs

Advantages

Disadvantages

## Impact

Which parts of the product are affected?

## Future Review

Should this decision ever be reconsidered?

---

# Accepted Decisions

---

# DEC-001

## Category

Product

## Status

Accepted

## Decision

JobPilot will initially target technical students and early-career software engineers.

## Context

The original idea targeted every profession.

This significantly increased complexity while reducing product focus.

## Alternatives

- General job platform
- Multi-industry platform
- Technical niche

## Why This Decision?

A focused audience allows:

- Better recommendations
- Better product quality
- Better validation
- Faster MVP development
- Stronger positioning

## Tradeoffs

### Advantages

- Clear target audience
- Easier marketing
- Better recommendations

### Disadvantages

- Smaller addressable market initially

## Impact

All product decisions.

Future AI models.

Marketing.

---

# DEC-002

## Category

Product

## Status

Accepted

## Decision

JobPilot optimizes for better career decisions rather than increasing application volume.

## Context

Most job platforms encourage users to apply everywhere.

This often results in poor interview conversion.

## Alternatives

- Maximize applications
- Maximize interview probability

## Why This Decision?

Quality opportunities create better outcomes than high application counts.

## Tradeoffs

Advantages

- Better user trust
- Higher relevance
- Better long-term retention

Disadvantages

- Fewer visible job recommendations

## Impact

Dashboard

Match Engine

Skill Gap Analysis

Opportunity Unlock

---

# DEC-003

## Category

AI

## Status

Accepted

## Decision

Every AI recommendation must include an explanation.

## Context

Black-box AI reduces user trust.

## Alternatives

- Show score only
- Explain every recommendation

## Why This Decision?

Users should understand:

- Why they match
- Why they don't
- What improves the score

## Tradeoffs

Advantages

- Higher transparency
- Better trust

Disadvantages

- Slightly more processing

---

# DEC-004

## Category

Product

## Status

Accepted

## Decision

JobPilot will not automatically submit job applications.

## Context

Automatic applications reduce user awareness and trust.

## Alternatives

- Fully automatic apply
- User-approved applications

## Why This Decision?

Users should always know:

- Which company they applied to
- Which resume was used
- Which role they selected

## Tradeoffs

Advantages

- Transparency
- Better interview preparation
- Higher confidence

Disadvantages

- Slightly slower workflow

---

# DEC-005

## Category

Product

## Status

Accepted

## Decision

Resume information should become a continuously evolving Career Profile.

## Context

Resumes become outdated quickly.

Career growth should not depend on repeatedly uploading resumes.

## Alternatives

- Static resume matching
- Dynamic Career Profile

## Why This Decision?

Career Profiles allow:

- Continuous improvement
- Better personalization
- Career DNA
- Learning recommendations

## Tradeoffs

Advantages

- Richer understanding
- Better recommendations

Disadvantages

- Additional engineering complexity

---

# DEC-006

## Category

Engineering

## Status

Accepted

## Decision

Use PostgreSQL instead of a NoSQL database.

## Context

JobPilot manages highly relational data.

## Alternatives

- MongoDB
- PostgreSQL

## Why This Decision?

The product requires:

- Relationships
- Transactions
- Complex querying
- Data integrity

## Tradeoffs

Advantages

- Mature ecosystem
- ACID compliance
- Excellent indexing

Disadvantages

- Slightly more rigid schema

---

# DEC-007

## Category

Engineering

## Status

Accepted

## Decision

Use FastAPI as the backend framework.

## Alternatives

- Django
- Flask
- FastAPI

## Why This Decision?

FastAPI provides:

- Excellent performance
- Automatic OpenAPI documentation
- Async support
- Strong typing

---

# DEC-008

## Category

Architecture

## Status

Accepted

## Decision

Adopt a modular architecture.

## Context

JobPilot will continuously evolve.

## Why This Decision?

Independent modules improve:

- Testing
- Scalability
- Maintainability

Examples

Resume Service

Match Engine

Application Tracker

Job Connectors

---

# DEC-009

## Category

AI

## Status

Accepted

## Decision

AI assists decision-making but never replaces user control.

## Context

The user remains responsible for career decisions.

## Examples

Allowed

✓ Resume suggestions

✓ Match explanations

✓ Skill recommendations

Not Allowed

✗ Fake skills

✗ Automatic resume modification

✗ Automatic applications

✗ Sending emails without approval

---

# DEC-010

## Category

Business

## Status

Accepted

## Decision

JobPilot follows a local-first architecture whenever practical.

## Context

Local processing improves:

- Privacy
- Cost
- Speed

Cloud services should only be used when necessary.

---

# DEC-011

## Category

Business

## Status

Accepted

## Decision

Documentation remains public while proprietary implementation may remain private.

## Context

The project serves two purposes:

- Portfolio
- Startup

## Why This Decision?

Public documentation demonstrates engineering thinking.

Private implementation protects intellectual property.

This decision may be revisited if an Open Core model is adopted.

---

# DEC-012

## Category

Product

## Status

Accepted

## Decision

Career DNA is not part of the MVP.

## Context

Career DNA requires sufficient historical data to provide meaningful insights.

## Why This Decision?

The MVP should focus on solving the immediate problem of helping users understand which jobs fit them and what skills they should improve.

Career DNA will be introduced after users have accumulated enough activity and profile history.

---

# Guiding Philosophy

Every important decision should be documented before implementation.

If future contributors ask:

> "Why was this built this way?"

The answer should already exist in this document.

Good documentation preserves knowledge.

Good decisions preserve products.

This document preserves both.