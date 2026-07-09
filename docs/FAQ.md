# Frequently Asked Questions (FAQ)

**Version:** 1.0  
**Status:** Living Document  
**Product:** JobPilot

---

# Purpose

This document answers common questions about JobPilot's vision, product philosophy, technical decisions, privacy, and future direction.

It serves as a reference for users, contributors, and future team members.

---

# General

## What is JobPilot?

JobPilot is an AI-powered Career Intelligence Platform designed specifically for technical students and early-career software engineers.

Instead of encouraging users to apply to as many jobs as possible, JobPilot helps them understand:

- Which jobs fit them
- Why they fit
- What skills they are missing
- What they should learn next
- How they can improve their interview chances

The goal is better career decisions, not higher application counts.

---

## Who is JobPilot built for?

JobPilot currently focuses on:

- Computer Science students
- AI/ML students
- IT students
- Software Engineering students
- Fresh graduates
- Professionals with 0–3 years of experience

Target roles include:

- Software Engineer
- Backend Developer
- Frontend Developer
- Full Stack Developer
- AI/ML Engineer
- Data Analyst
- Data Engineer
- DevOps Engineer
- Cloud Engineer
- Cybersecurity Engineer

Future versions may support additional industries.

---

## Why was JobPilot created?

Many technical students spend hours searching across multiple job portals without knowing:

- Which jobs they are actually qualified for
- Why they keep getting rejected
- What skills would unlock more opportunities

JobPilot exists to reduce this uncertainty.

---

# Product

## How is JobPilot different from LinkedIn or Internshala?

Traditional job portals focus on listing opportunities.

JobPilot focuses on helping users understand:

- Which opportunities are worth applying for
- Why they match
- Why they don't match
- What skills will increase future opportunities

JobPilot complements existing job platforms rather than replacing them.

---

## How is JobPilot different from ChatGPT?

ChatGPT is a general-purpose AI assistant.

JobPilot is a career-specific intelligence system.

JobPilot remembers and continuously updates a structured Career Profile, analyzes hundreds of opportunities together, compares patterns across the market, and provides explainable recommendations.

It is optimized for career decision-making rather than general conversation.

---

## Does JobPilot replace recruiters?

No.

JobPilot helps users prepare better and make informed decisions.

It does not replace recruiters or hiring teams.

---

# Career Intelligence

## What is a Career Profile?

A Career Profile is a structured representation of a user's professional information.

It includes:

- Skills
- Projects
- Experience
- Preferences
- Career goals

Unlike a resume, it continuously evolves.

---

## What is Career Memory?

Career Memory is a future feature.

It stores a user's long-term professional history, including resume versions, projects, application history, corrections, and learning progress.

Career Memory enables Career DNA.

---

## What is Career DNA?

Career DNA is a planned feature that will identify long-term strengths, weaknesses, growth patterns, and career preferences using accumulated Career Memory.

It is intentionally excluded from the MVP.

---

## What is Match Score?

Match Score estimates how closely a user's Career Profile aligns with a job description.

The score is intended to guide decision-making rather than predict hiring outcomes.

---

## Is Match Score guaranteed to be correct?

No.

It is an estimation based on available information.

Hiring decisions involve many additional factors that JobPilot cannot observe.

---

## What is Confidence Score?

Confidence Score indicates how certain JobPilot is about a Match Score.

Higher confidence generally means the Career Profile contains enough relevant information for evaluation.

---

## Why does every recommendation include an explanation?

Transparency builds trust.

Users should understand why a recommendation was made instead of relying on unexplained AI decisions.

---

# Applications

## Does JobPilot automatically apply to jobs?

No.

Applications always require explicit user confirmation.

JobPilot is designed to assist users rather than act on their behalf without approval.

---

## Why doesn't JobPilot auto-apply?

Automatically applying to hundreds of jobs often results in poor-quality applications and reduced interview preparation.

JobPilot prioritizes thoughtful applications over volume.

---

## Can JobPilot track my applications?

Yes.

Users can save, organize, and monitor application status from a single dashboard.

---

# Privacy

## Is my resume stored?

Yes.

Your uploaded resume is stored so it can be parsed and used to generate your Career Profile.

Future versions may allow local-only storage.

---

## Can I delete my data?

Yes.

Users can delete their account and associated data.

Exact retention policies may evolve over time.

---

## Does JobPilot share my data with recruiters?

No.

JobPilot does not sell or automatically share user information with recruiters.

---

# AI

## Does JobPilot generate fake skills?

No.

JobPilot never invents skills, projects, or experience.

Skills originate from:

- Resume parsing
- User-provided edits

Users remain responsible for ensuring their Career Profile is accurate.

---

## Can AI make mistakes?

Yes.

AI recommendations are probabilistic, not perfect.

Users should treat recommendations as guidance rather than absolute truth.

---

## Can users correct AI mistakes?

Yes.

Career Profiles can be edited manually, and users can submit feedback when recommendations are inaccurate.

---

# Technical

## Why FastAPI?

FastAPI provides:

- Excellent performance
- Strong typing
- Automatic API documentation
- Modern Python development experience

---

## Why PostgreSQL?

JobPilot manages structured, relational data such as users, applications, skills, and jobs.

PostgreSQL provides strong consistency and reliability.

---

## Why SQLAlchemy?

SQLAlchemy allows Python applications to communicate with PostgreSQL while simplifying data modeling and maintenance.

---

## Why Docker?

Docker ensures every contributor develops and runs the application in a consistent environment.

---

## Why Playwright instead of Selenium?

Playwright provides better support for modern websites, improved reliability, and faster execution for browser automation tasks.

---

# Open Source

## Is JobPilot open source?

The documentation is public.

Some implementation details may remain private to protect proprietary technology.

Future licensing decisions have not been finalized.

---

## Can I contribute?

Yes.

Contributions are welcome once contribution guidelines are published.

---

# Future

## Will there be a mobile app?

Possibly.

The current priority is delivering a high-quality web application.

---

## Will Career DNA be part of the MVP?

No.

Career DNA depends on long-term user data and will be introduced after the MVP.

---

## Will recruiters use JobPilot?

Not initially.

The first version focuses entirely on helping technical students and early-career engineers.

Recruiter-focused features may be explored later.

---

## What does success look like for JobPilot?

Success is not measured by the number of applications submitted.

Instead, JobPilot aims to help users:

- Understand their market readiness
- Improve relevant skills
- Apply more strategically
- Receive more interview opportunities
- Build long-term career confidence

---

# Contributors

## Where should I start if I want to contribute?

New contributors should read the following documents in order:

1. Vision.md
2. Founder_Context.md
3. PRD.md
4. Architecture.md
5. DatabaseDesign.md
6. APISpec.md
7. TechSpec.md

This provides enough context to begin development.

---

## How should architectural decisions be proposed?

Major technical or product decisions should be documented in `Decision.md` before implementation.

This ensures reasoning is preserved and discussions remain transparent.

---

# Guiding Philosophy

JobPilot is built around one principle:

> Help users make better career decisions through explainable intelligence, not blind automation.

Every feature should reduce uncertainty, increase transparency, and give users greater confidence in navigating their careers.
