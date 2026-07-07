# JobPilot — Product Requirements Document

> **Source of truth:** Founder_Context.md
> **Audience:** Developers, UI/UX Designers, AI Engineers, Backend Engineers, Future Contributors
> **Scope:** MVP implementation only, unless explicitly marked as future scope
> **Status:** Draft v1 — ready for design and engineering breakdown

This document defines *what* must be built for JobPilot's MVP. It does not define implementation, APIs, database schemas, or UI mockups. Where the Founder Context leaves something undefined, this document creates an **Open Question** rather than inventing an answer.

**Companion documents** (referenced throughout, maintained separately from this PRD):
- `docs/05_ProductPersonality.md` — JobPilot's tone, voice, and character
- `docs/14_ProductLoop.md` — Core, Daily, Weekly, and Long-Term product loops in full detail
- `docs/24_DesignPrinciples.md` — Design principles for UI/UX consistency

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Problem Statement](#2-problem-statement)
3. [Product Goals](#3-product-goals)
4. [Target Users](#4-target-users)
5. [User Stories](#5-user-stories)
6. [Functional Requirements](#6-functional-requirements)
7. [Dashboard Requirements](#7-dashboard-requirements)
8. [Match Engine Requirements](#8-match-engine-requirements)
9. [User Journey](#9-user-journey)
10. [Product Flow & Core Product Loop](#10-product-flow--core-product-loop)
11. [MVP Scope (MoSCoW)](#11-mvp-scope-moscow)
12. [Success Metrics](#12-success-metrics)
13. [Empty States](#13-empty-states)
14. [Error States](#14-error-states)
15. [Notifications](#15-notifications)
16. [Product Principles](#16-product-principles)
17. [Risks](#17-risks)
18. [Open Questions](#18-open-questions)
19. [Future Scope](#19-future-scope)
20. [Acceptance Criteria](#20-acceptance-criteria)
21. [Out of Scope](#21-out-of-scope)
22. [Glossary](#22-glossary)
23. [Appendix](#23-appendix)

---

## 1. Executive Summary

**Product overview**
JobPilot is a Career Intelligence Platform for technical students and early-career software engineers. It ingests a user's resume, builds a structured Career Profile, discovers relevant jobs across multiple sources, and scores each job against the user's profile with an explained, confidence-rated Match Score. It identifies skill gaps tied to concrete opportunity unlock, and tracks the user's real-world application outcomes.

**Why it exists**
Existing job platforms answer "what jobs exist." JobPilot answers "which jobs are right for me, why, and how do I unlock more opportunities." No mainstream product today combines resume-derived profiling, explained match scoring, and skill-gap-to-opportunity mapping into one connected, trust-first loop.

**MVP objective**
Within 60 seconds of a resume upload, deliver a personalized dashboard that shows matching jobs, an explained match score, strengths, missing skills, and a clear next improvement action — establishing the core "upload → understand → act" loop that all future functionality builds on.

**The transformation JobPilot delivers**

| | Before JobPilot | After JobPilot |
|---|---|---|
| Job feed | 500 unfiltered listings | 42 relevant jobs → 8 strong matches |
| Decision state | Confused, no sense of fit | Clear ranking with explained reasoning |
| Application behavior | Random, high-volume, low-conversion applications | Targeted applications to jobs the user is actually positioned to win |
| Learning direction | Unclear what to learn next | One clear, prioritized next skill tied to opportunity unlock |
| Outcome trajectory | Flat or unclear interview conversion | Rising interview conversion as skill gaps close |

This transformation — from *volume and confusion* to *clarity and conviction* — is the product's core value proposition and should anchor onboarding copy, marketing framing, and internal prioritization decisions alike.

---

## 2. Problem Statement

**Current problems**
Technical students and early-career engineers lack a reliable way to answer basic but high-stakes questions about their own candidacy: which jobs suit them, why they're rejected, what to learn next, and what their realistic chances are at a given interview.

**Existing workflow**
A student typically searches job boards manually, applies broadly with a single generic resume, receives little or no explained feedback on rejections, and has no structured way to connect a skill gap to a specific missed opportunity. Application tracking, if it happens at all, is done manually in spreadsheets or not at all.

**Pain points**

| Pain Point | Consequence |
|---|---|
| No visibility into job fit before applying | Wasted applications, low conversion |
| No explanation for rejections | No actionable learning loop |
| No skill-to-opportunity mapping | Learning effort is unfocused |
| No centralized application tracking | Lost visibility into pipeline and outcomes |
| Job discovery is fragmented across platforms | High manual effort, inconsistent coverage |

**Opportunity**
A single connected system — profile, discovery, matching, skill gaps, tracking — can replace this fragmented, low-feedback workflow with a coherent, evidence-based loop that improves the user's actual interview conversion rate over time.

---

## 3. Product Goals

### Business Goals
- Establish JobPilot as the trusted, evidence-based alternative to generic job boards for technical early-career users.
- Prove the core "resume → match → apply → track → improve" loop retains users on a weekly basis.
- Build the foundation (Career Profile) that will evolve into the long-term Career DNA data asset.

### User Goals
- Understand, within minutes, which jobs are realistically a good fit.
- Understand *why* a job is or isn't a good match, not just a score.
- Know exactly which skill to learn next, and what it unlocks.
- Track applications in one place instead of spreadsheets or memory.

### Success Goals
- High-quality first-session experience (the "Wow Moment," see [Section 9](#9-user-journey)).
- Users return weekly to check new matches and update their profile.
- Match Score quality improves over time as users apply and profile data grows.

### Non-Goals
Restated from Founder Context — JobPilot is explicitly **not**:
- LinkedIn
- A Resume Builder
- A Coding Platform
- An AI Chatbot
- A Social Network
- A Fully Autonomous Job Application Tool

---

## 4. Target Users

### Primary Users
B.Tech CSE, B.Tech IT, AI/ML, Data Science, and Cybersecurity students; MCA students; students seeking internships; fresh graduates (0–3 years); Junior Software Engineers.

### Secondary Users
None defined for MVP. Recruiter-facing or institution-facing (college/bootcamp) user types are not in scope for MVP — see [Open Questions](#18-open-questions).

### User Characteristics
- Technically literate but not necessarily experienced in job-market navigation.
- Time-constrained (balancing coursework or a first job with job search).
- Often applying to a high volume of roles with low visibility into fit.
- Motivated by clear, actionable next steps rather than open-ended advice.

### Current Workflow
Manual search across multiple job boards, generic resume submission, no structured feedback loop, inconsistent or no application tracking.

### Pain Points
See [Section 2](#2-problem-statement).

### Expected Outcomes
- Reduced time spent searching for relevant jobs.
- Increased clarity on personal skill gaps and their priority.
- Increased interview conversion rate over time.
- A single source of truth for application status.

---

## 5. User Stories

Organized by MVP module. Each story follows: *As a [user], I want [capability], so that [outcome].*

### Authentication
- As a student, I want to create an account and log in securely, so that my Career Profile and application data are saved and private to me.
- As a returning user, I want to log back in without re-uploading my resume, so that my existing profile and data persist across sessions.

### Resume Upload
- As a student, I want to upload my resume, so that JobPilot can build my Career Profile without manual data entry.
- As a student, I want to know if my resume failed to upload or parse, so that I can fix the issue instead of getting a broken experience.
- As a student, I want to re-upload an updated resume, so that my Career Profile reflects my most current skills and experience.

### Career Profile
- As a student, I want to see the structured profile JobPilot extracted from my resume, so that I can verify it's accurate.
- As a student, I want to correct or add missing information to my Career Profile, so that my matches are based on accurate data.
- As a student, I want to set my preferences (roles, locations, seniority), so that job discovery and matching reflect what I actually want.

### Job Discovery
- As a student, I want JobPilot to automatically discover relevant jobs from multiple sources, so that I don't have to manually search each platform.
- As a student, I want to add a job URL myself, so that I can get a match score on a role I found independently.
- As a student, I want to know when no new relevant jobs are available, so that I understand the state of my job feed rather than assuming the product is broken.

### Match Engine
- As a student, I want to see a match score for each job, so that I can prioritize where to apply.
- As a student, I want to understand *why* I received a given match score, so that I can trust and act on it.
- As a student, I want to know how confident JobPilot is in a given match, so that I can weigh it appropriately.

### Skill Gap Analysis
- As a student, I want to see which skills I'm missing for roles I want, so that I know what to learn.
- As a student, I want to know which missing skill would unlock the most new opportunities, so that I can prioritize my learning effort.

### Application Tracker
- As a student, I want to save a job I'm interested in, so that I can track it without applying immediately.
- As a student, I want to update a job's status (Applied, Interview, Rejected, Offer), so that I have a single accurate view of my pipeline.
- As a student, I want to see all my tracked applications in one place, so that I don't lose track of where I stand with each opportunity.

### Dashboard
- As a student, I want a single dashboard summarizing my matches, strengths, and next steps, so that I know what to do next without hunting for information.

### Settings
- As a student, I want to manage my account, preferences, and data (including deletion), so that I remain in control of my information.

---

## 6. Functional Requirements

Each module below defines: Purpose, Inputs, Outputs, User Actions, System Behaviour, Edge Cases, and Acceptance Criteria.

### 6.1 Authentication

**Purpose:** Provide secure access to a user's private JobPilot account and data.

**Inputs:** Email/credential or supported sign-in method; login/logout actions.

**Outputs:** Authenticated session; access to the user's Career Profile, tracked applications, and preferences.

**User Actions:** Sign up, log in, log out, reset credentials.

**System Behaviour:** Validates credentials; creates and maintains a session; restricts all user-specific data to the authenticated owner.

**Edge Cases:**
- User attempts to sign up with an already-registered identity.
- Session expires mid-use.
- User forgets credentials and requests recovery.

**Acceptance Criteria:**
- A new user can create an account and immediately proceed to Resume Upload.
- A returning user can log in and land on their existing Dashboard state.
- No user can access another user's Career Profile, applications, or preferences.

---

### 6.2 Resume Upload

**Purpose:** Capture the resume as the seed input for the Career Profile.

**Inputs:** Uploaded resume file.

**Outputs:** Stored resume; trigger for Career Profile generation (Resume Intelligence, per Founder Context).

**User Actions:** Upload resume; re-upload an updated resume; view upload status.

**System Behaviour:** Accepts the uploaded file, confirms successful receipt, and initiates profile extraction. Communicates progress and completion to the user.

**Edge Cases:**
- Unsupported file format.
- Corrupted or unreadable file.
- Resume with little to no extractable structured content (e.g., a purely graphical resume).
- Re-upload while a previous parse is still in progress.

**Acceptance Criteria:**
- A supported resume file uploads successfully and the user is informed once processing begins.
- A failed upload or parse produces a clear, specific error rather than a silent failure (see [Section 14](#14-error-states)).
- A successful upload results in a generated Career Profile within the stated MVP performance target (see [Open Questions](#18-open-questions) regarding the exact 60-second target's scope).

---

### 6.3 Career Profile

**Purpose:** Maintain the structured representation of the user — skills, experience, projects, and preferences — that all downstream modules (Job Discovery, Match Engine, Skill Gap Analysis) reference.

**Inputs:** Resume-derived data; user-entered corrections; user-stated preferences (roles, locations, seniority).

**Outputs:** A structured, user-viewable and user-editable Career Profile.

**User Actions:** View profile; correct or add information; update preferences.

**System Behaviour:** Presents extracted profile data for user review; persists user edits; treats the corrected profile, not the raw resume, as the reference used by other modules going forward.

**Edge Cases:**
- Extraction produces incomplete or clearly incorrect data.
- User provides conflicting preferences (e.g., a target seniority inconsistent with stated experience).
- User has no prior work experience (student/internship-seeker case).

**Acceptance Criteria:**
- The user can view every field JobPilot extracted from their resume.
- The user can edit or correct any extracted field, and the correction persists and is reflected in subsequent matches.
- The Career Profile remains the single reference point consumed by Job Discovery, Match Engine, and Skill Gap Analysis.

---

### 6.4 Job Discovery (Connector Architecture)

**Purpose:** Source relevant job listings from multiple channels and normalize them into a single feed for matching.

**Inputs:** Career Profile (skills, preferences); the following independent connectors:

| Connector | Type |
|---|---|
| LinkedIn Connector | Platform connector |
| Wellfound Connector | Platform connector |
| Internshala Connector | Platform connector |
| Company Connector | Direct-source connector (company career pages) |
| Manual URL Connector | User-submitted connector |

Each is treated as an independently swappable module — a new connector can be added, or an existing one temporarily disabled, without redesigning Job Discovery as a whole. This is a core architectural requirement, not an implementation detail left to engineering discretion.

**Outputs:** A normalized, de-duplicated feed of job listings available for scoring by the Match Engine.

**User Actions:** View discovered jobs; submit a job URL manually (via the Manual URL Connector).

**System Behaviour:** Each connector operates independently. Discovered jobs are normalized into a consistent internal representation before being passed to the Match Engine, regardless of originating connector.

**Edge Cases:**
- A connector source is temporarily unavailable (see [Section 14](#14-error-states)).
- Duplicate job listings across sources.
- A user-submitted URL points to an unsupported or invalid page.
- No relevant jobs are available for a given profile (see [Section 13](#13-empty-states)).

**Acceptance Criteria:**
- Jobs from all active connectors appear in a single unified feed.
- Duplicate listings for the same underlying job are not shown as separate entries.
- A user-submitted URL is accepted and, if successfully processed, enters the same feed and scoring pipeline as connector-sourced jobs.

---

### 6.5 Match Engine

See also [Section 8](#8-match-engine-requirements) for detailed requirements.

**Purpose:** Score each discovered job against the user's Career Profile and explain the result.

**Inputs:** Career Profile; job listing data (skills required, location, role details).

**Outputs:** A Match Score per job; a plain-language explanation of the score; a confidence level for the score.

**User Actions:** View match score and explanation for any job in the feed.

**System Behaviour:** Every score generated must be accompanied by both an explanation and a confidence level — this is a hard requirement per the Trust Framework, not an optional enhancement.

**Edge Cases:**
- Insufficient Career Profile data to generate a confident score.
- A job listing with incomplete or ambiguous requirements data.
- A job with an unusually high or low score relative to user expectations.

**Acceptance Criteria:**
- No match score is displayed without an accompanying explanation.
- No match score is displayed without an accompanying confidence level.
- Low-confidence scores are visually and textually distinguished from high-confidence scores.

---

### 6.6 Skill Gap Analysis

**Purpose:** Identify missing skills relative to target roles and prioritize which to learn based on opportunity impact.

**Inputs:** Career Profile; aggregate skill requirements across the discovered/matched job feed.

**Outputs:** A list of missing skills; for each, an indication of how many/which opportunities it would unlock; a prioritized learning order.

**User Actions:** View skill gaps and their associated opportunity unlock and priority.

**System Behaviour:** Aggregates skill requirements across relevant jobs, compares against the Career Profile, and ranks missing skills by opportunity impact rather than presenting an unordered list.

**Edge Cases:**
- Too few jobs in the feed to produce a statistically meaningful skill-gap ranking.
- A user already meets all identified skill requirements for their current job feed.

**Acceptance Criteria:**
- Every listed missing skill is tied to a stated opportunity unlock (how it affects the user's matches).
- Skills are presented in a clear priority order, not an arbitrary list.

---

### 6.7 Application Tracker

**Purpose:** Let users track the real-world status of jobs they've engaged with.

**Inputs:** User actions on jobs (save, mark applied, update status).

**Outputs:** A per-user pipeline view across the five defined statuses: Saved, Applied, Interview, Rejected, Offer.

**User Actions:** Save a job; move a job between statuses; view full tracked pipeline.

**System Behaviour:** Persists status changes per job per user; reflects current state accurately across sessions.

**Edge Cases:**
- A user attempts to move a job to a status out of the expected sequence (e.g., directly to Offer without Applied).
- A tracked job is later removed or expired from the source connector.

**Acceptance Criteria:**
- A user can save any job in the feed with a single action.
- A user can update a job's status at any time, and the change persists.
- The tracker reflects the user's full pipeline across all five statuses.

---

### 6.8 Dashboard

See [Section 7](#7-dashboard-requirements) for full detail.

**Purpose:** Provide a single, unified view summarizing the user's current state — matches, strengths, gaps, and next actions.

**Inputs:** Career Profile; Match Engine output; Skill Gap Analysis output; Application Tracker state.

**Outputs:** A consolidated dashboard view.

**User Actions:** View dashboard; navigate to detail views (job list, profile, tracker) from dashboard entry points.

**System Behaviour:** Aggregates output from all other modules into one coherent summary view, prioritized by relevance and recency.

**Edge Cases:** See [Section 13](#13-empty-states).

**Acceptance Criteria:** See [Section 20](#20-acceptance-criteria).

---

### 6.9 Settings

**Purpose:** Give users control over their account, preferences, and data.

**Inputs:** User-initiated changes to account details, job/location/seniority preferences, and data management actions.

**Outputs:** Updated account state reflected across the product.

**User Actions:** Update preferences; update account details; request data deletion.

**System Behaviour:** Applies changes immediately to affect subsequent Job Discovery and Match Engine behavior; processes data deletion requests per defined policy.

**Edge Cases:**
- User deletes their account while jobs are actively tracked.
- Preference change invalidates previously discovered/matched jobs.

**Acceptance Criteria:**
- Preference updates are reflected in subsequent Job Discovery and Match Engine runs.
- Data deletion requests are honored per policy (see [Open Questions](#18-open-questions) — retention/deletion policy is not yet defined).

---

## 7. Dashboard Requirements

The Dashboard is the first screen a user sees on every visit and the primary surface through which JobPilot delivers its core value. Sections are organized into four priority tiers, top to bottom, in the order a user should encounter them. This ordering is a requirement, not a suggestion — it determines both visual hierarchy and build sequencing.

### Priority 1 — Today's Opportunities

The reason the user opened the app. Must be the first thing seen, above the fold.

| Section | What's Displayed | Why | When It Appears |
|---|---|---|---|
| Matching Jobs | List of top matched jobs with score | Core value delivery — the primary reason a user opens the product | Immediately after Career Profile is generated; on every subsequent login |
| Match Score + Explanation | Score and plain-language reasoning per job | Builds trust; enables action (per Trust Framework) | Alongside every job in Matching Jobs |

### Priority 2 — Career Snapshot

Grounds the user in their current standing before they act.

| Section | What's Displayed | Why | When It Appears |
|---|---|---|---|
| Strengths | Summary of the user's strongest matched attributes | Gives positive, motivating context, not just gaps | On first dashboard view and ongoing |
| Career Profile Summary | Condensed view of the user's current profile | Lets the user verify accuracy at a glance | Always visible or one click away |

### Priority 3 — Action Center

Converts insight into a decision. This is where "decisions, not more information" is enforced most directly.

| Section | What's Displayed | Why | When It Appears |
|---|---|---|---|
| Next Improvement Opportunity | Single clearest next action for the user | Prevents decision paralysis | On every dashboard view |
| Application Pipeline Summary | Condensed view of tracked applications by status | Keeps tracking visible without requiring a separate visit | Once at least one job is tracked (Should Have) |

### Priority 4 — Learning

Supports the loop back into skill-building; lowest position because it's a follow-through action, not the initial hook.

| Section | What's Displayed | Why | When It Appears |
|---|---|---|---|
| Missing Skills | Top skill gaps with opportunity unlock context (see [Section 8](#8-match-engine-requirements)) | Directs the user's next concrete learning action | On first dashboard view and ongoing |

### Cross-Tier Requirement

| Section | What's Displayed | Why | When It Appears |
|---|---|---|---|
| Empty/Onboarding State | Guidance when no resume or no matches exist yet | Prevents a blank or broken-feeling first experience | Before resume upload or before any matches exist |

All Priority 1–4 sections and the Empty/Onboarding State are **Must Have** for MVP unless otherwise noted above.

---

## 8. Match Engine Requirements

**Inputs:** Career Profile (skills, projects, location, preferences); normalized job listing data from Job Discovery.

**Outputs:** Per job — a Match Score, a confidence score, and a human-readable explanation.

### Confidence Score

Every Match Score must be paired with a confidence level indicating how reliable that score is, based on the completeness and clarity of both the Career Profile and the job listing data. Low-confidence scores must be clearly communicated as such rather than presented with the same visual/textual weight as high-confidence scores.

Confidence levels must be defined discretely, not left as an unspecified internal number:

| Confidence | Meaning | Example Trigger |
|---|---|---|
| **High** | Strong, well-structured Career Profile matched against a clear, well-specified job listing. | Resume has detailed, relevant project/skill data; job listing has explicit skill and location requirements. |
| **Medium** | Either the Career Profile or the job listing has some ambiguity or missing detail, but enough signal exists to produce a directionally useful score. | Job listing lacks a clear seniority band, or the user's profile has sparse project detail. |
| **Low** | Limited information on either side, or a weak/incomplete Career Profile, makes the score unreliable. | New user with a minimal resume; job listing with vague or missing requirements. |

A Low confidence label must always be paired with a stated reason (e.g., "Limited project data in your profile"), consistent with the Trust Framework principle of never presenting assumptions as facts.

### Explanation Engine

Every Match Score must be accompanied by a plain-language explanation of the factors that produced it (e.g., relevant skills matched, project relevance, location fit). This is a hard requirement derived directly from the Founder Context Trust Framework — a score without an explanation is not an acceptable output.

### Opportunity Unlock

Opportunity Unlock is one of JobPilot's primary differentiators and must be presented as a first-class, structured output — not a single sentence buried inside Skill Gap Analysis.

For every identified missing skill, the product must surface:

| Field | Description |
|---|---|
| Skill | The specific missing skill |
| Unlocks | The number of additional matched opportunities this skill would open up |
| Estimated Match Increase | The estimated improvement to the user's average match score if this skill is acquired |
| Priority | High / Medium / Low, based on relative opportunity impact versus other missing skills |
| Reason | A concrete, evidence-based justification tied to the current job feed |

**Example:**

| Skill | Unlocks | Estimated Match Increase | Priority | Reason |
|---|---|---|---|---|
| Docker | +93 Backend Jobs | 18% | High | Appears in 63% of backend jobs matching your goals. |

This structure — not just a skill name — is what makes Skill Gap Analysis actionable rather than generic. Every missing skill shown to a user must include all five fields above; a skill listed without an "Unlocks" and "Reason" value is an incomplete implementation of this requirement.

### Skill Gap

The Match Engine's scoring output (which skills contributed positively or negatively to a score) is the direct input to Skill Gap Analysis; the two modules are tightly coupled by design. Skill Gap Analysis consumes this output specifically to populate the Opportunity Unlock structure above for every missing skill.

### Success Criteria
- Every displayed Match Score has both an explanation and a confidence level — no exceptions.
- Match Scores are directionally consistent with a user's actual fit as validated through Application Tracker outcomes over time (i.e., higher-scored jobs should correlate with better real-world outcomes).
- Users can act on a Match Score without needing to ask "why" separately — the explanation is presented alongside the score by default.

---

## 9. User Journey

### Happy Path
1. User signs up and logs in.
2. User uploads their resume.
3. Career Profile is generated and presented for review.
4. User confirms or edits their profile and sets preferences.
5. Job Discovery runs across connectors and produces a matched job feed.
6. Dashboard displays matching jobs, scores, strengths, missing skills, and next improvement opportunity — within the stated 60-second target.
7. User reviews a job's match score and explanation, decides to apply, and saves/tracks it.
8. User updates application status over time as they progress through Applied → Interview → Rejected/Offer.
9. User returns periodically to check new matches and updated skill-gap priorities.

### Alternative Paths
- User uploads a resume but does not immediately set preferences — system proceeds with resume-derived data only until preferences are added.
- User adds a job via a manually submitted URL rather than waiting for connector discovery.
- User edits their Career Profile significantly after initial generation, triggering a refresh of matches.

### Failure Paths
- Resume fails to parse — user is shown a clear error and prompted to re-upload or manually complete key profile fields (see [Section 14](#14-error-states)).
- No jobs are discovered for the user's profile/preferences — user is shown an empty state with guidance rather than a blank dashboard (see [Section 13](#13-empty-states)).
- A job connector is unavailable — the feed degrades gracefully using available connectors rather than failing entirely.

---

## 10. Product Flow & Core Product Loop

### End-to-End Product Flow

```mermaid
flowchart TD
    A[Resume] --> B[Career Profile]
    B --> C[Job Discovery]
    C --> D[Match Engine]
    D --> E[Apply]
    E --> F[Application Tracker]
    F --> G[Skill Gap Analysis / Improve]
    G --> B
```

### Core Product Loop

Every successful product is defined by a repeatable loop (GitHub: code → commit → pull request → repeat; Duolingo: lesson → XP → streak → repeat). JobPilot's core loop is the mechanism the entire MVP exists to support, and every module maps to exactly one stage of it:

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

This loop is the product's "heartbeat" — a user should never be more than one step away from understanding which stage of the loop they're in and what the next stage requires of them. It compounds: a completed cycle should measurably improve the user's Match Score and available opportunities, which is what makes retention self-reinforcing rather than dependent on external prompts alone.

**This is distinct from the Daily Loop** (why a user opens JobPilot on a given morning) and the Weekly/Long-Term Loop (how Career DNA compounds over months). Full detail on all four loop timescales — Core, Daily, Weekly, and Long-Term — lives in `docs/14_ProductLoop.md`, which should be treated as required reading alongside this PRD for anyone designing onboarding, notifications, or retention mechanics.

---

## 11. MVP Scope (MoSCoW)

### Must Have
- Authentication (sign up, log in, log out)
- Resume Upload with success/failure feedback
- Career Profile generation, review, and editing
- Job Discovery via defined connectors (LinkedIn, Wellfound, Internshala, Company Career Pages, User-Provided URLs)
- Match Engine with explanation and confidence score for every match
- Skill Gap Analysis with opportunity unlock and priority ordering
- Application Tracker with all five statuses
- Dashboard consolidating matches, strengths, gaps, and next action
- Core empty and error states (see Sections 13–14)

### Should Have
- Application Pipeline Summary on the Dashboard
- Preference management in Settings affecting live matching

### Could Have
- Notification preferences beyond the minimal MVP set (see [Section 15](#15-notifications))
- Manual refresh/re-run of Job Discovery on demand

### Won't Have (this release)
Per Founder Context "Not in MVP": HR Discovery, Cold Email Drafting, Interview Kit, Company Research, Salary Intelligence, Career News, Automatic Applications, Chrome Extension, Mobile App.

---

## 12. Success Metrics

**North Star:** Interview Conversion Rate.

| Category | Metric |
|---|---|
| Activation | Resume Upload Completion rate |
| Engagement | Weekly Active Users |
| Match Quality | Average Match Score across active users |
| Adoption | Applications Tracked per active user |
| Retention | Users Returning (week-over-week) |
| Outcome | Improvement in Match Scores over time (indicating profile/skill growth) |

---

## 13. Empty States

| Situation | Required Behavior |
|---|---|
| No resume uploaded | Dashboard shows an onboarding prompt directing the user to upload a resume; no matches or profile data are shown. |
| No jobs discovered | Feed shows a clear message that no relevant jobs were found, with guidance (e.g., broaden preferences) rather than a blank list. |
| No matches above a meaningful threshold | Dashboard communicates this explicitly rather than silently showing low-relevance jobs as if they were strong matches. |
| Low confidence across available matches | Matches are shown but visually and textually flagged as low-confidence, with an explanation of why (e.g., incomplete profile data). |
| Resume parsing produced no usable data | User is prompted to manually complete key Career Profile fields rather than being blocked entirely. |
| No applications tracked yet | Application Tracker/Dashboard pipeline summary shows a prompt to save or track a job, rather than an empty, unexplained section. |

---

## 14. Error States

| Error | Required Behavior |
|---|---|
| Resume parsing fails | Clear, specific error message; option to re-upload or manually enter key fields; user is never left on a blank or stuck screen. |
| Unsupported PDF or file format | Immediate, specific feedback identifying the format issue before any processing is attempted. |
| Corrupted resume file | Distinct error from "unsupported format," clearly indicating the file itself is unreadable. |
| Job connector unavailable | Feed degrades gracefully, showing results from available connectors and indicating that one or more sources are temporarily unavailable — not a full feature failure. |
| No internet / connectivity loss | User is informed of connectivity loss; no silent failures or infinite loading states. |
| Low confidence match (system-level, not user-facing empty state) | Score is still shown but clearly labeled low-confidence with the contributing reason, consistent with the Trust Framework's "never present assumptions as facts" principle. |

---

## 15. Notifications

**Principle:** Notifications must be tied to genuine decision-relevant events, not engagement-maximization. This directly follows the Founder Context principle of optimizing for decisions over volume.

**Recommended triggers (MVP-relevant only):**
- Career Profile / resume processing has completed and the Dashboard is ready to view.
- A new high-confidence, high-relevance match has been discovered since the user's last visit.
- A tracked application's status requires user attention (e.g., user-initiated reminders around applications marked "Applied" for an extended period) — see [Open Questions](#18-open-questions) for whether this is in MVP scope.

**Avoid spam by:**
- Not notifying for every newly discovered job regardless of relevance.
- Batching relevant updates rather than sending one notification per event.
- Giving users control over notification frequency/type in Settings.

Exact notification channels (email, in-app, push) and specific thresholds are not defined in the Founder Context — see [Open Questions](#18-open-questions).

---

## 16. Product Principles

Restated from Founder Context, with direct UX implications:

| Principle | UX Implication |
|---|---|
| Never fake skills / never invent experience | Career Profile must only reflect resume-derived or user-confirmed data — no inferred skills presented as fact. |
| Every recommendation explains WHY | No score, ranking, or suggestion appears in the UI without a visible explanation. |
| Every recommendation provides evidence whenever possible | Explanations reference specific profile attributes (skills, projects) rather than generic statements. |
| Career Profile is more valuable than resume keywords | UI should foreground the structured profile as the primary object of value, not the raw resume file. |
| Users remain in control before every application | The product never auto-submits applications; Apply is always a user-initiated external action. |
| Learning recommendations directly increase opportunities | Skill Gap Analysis must always state the opportunity impact, not just list a skill name. |
| Optimize for interview conversion over application count | Dashboard and metrics emphasize match quality and outcomes, not raw application volume. |
| Quality over quantity | Feed and dashboard prioritize fewer, well-explained, high-confidence items over exhaustive low-value listings. |
| Transparency builds trust | Confidence levels and uncertainty are always visible, never hidden to make the product appear more "finished." |

---

## 17. Risks

### Product Risks
- A degraded first-session experience (unexplained or low-confidence matches) undermines the core trust differentiator before the user has reason to trust the product.
- Skill Gap Analysis may feel generic if the underlying job feed is too small to produce meaningful opportunity-unlock rankings.

### Technical Risks
- Job connector fragility: source platforms may change structure or restrict access, breaking Job Discovery.
- Resume parsing accuracy directly determines Career Profile quality; poor extraction cascades into poor matching and poor skill-gap analysis.
- Confidence scoring requires a calibrated model — a naive or arbitrary confidence label undermines the Trust Framework rather than supporting it.

### Business Risks
- No monetization model is defined at the PRD level (this is inherited from Founder Context and remains an open question there).
- Reliance on external job platforms for core functionality introduces dependency risk outside JobPilot's control.

### User Risks
- Users may over-trust a match score or confidence level if the explanation is not sufficiently clear, undermining the "supports decisions, doesn't replace users" philosophy.
- Incomplete Career Profiles (e.g., students with minimal experience) may receive low-confidence matches across the board, reducing perceived value at the exact moment (first use) it matters most.

---

## 18. Open Questions

The following are not resolved in the Founder Context and are intentionally left open rather than assumed:

1. **Resume parsing performance target:** Does the "within 60 seconds" Wow Moment target include resume parsing + job discovery + matching end-to-end, or only the dashboard render once data is available?
2. **Preference conflict handling:** How should the system behave when a user's stated preferences (e.g., seniority, location) conflict with their resume-derived profile?
3. **Connector failure policy:** If a connector is unavailable for an extended period, is the user explicitly informed on an ongoing basis, or only at the point of a fresh discovery run?
4. **Application Tracker status transitions:** Are status transitions (Saved → Applied → Interview → Rejected/Offer) enforced in strict sequence, or can a user set any status at any time?
5. **Notification channels and thresholds:** Which channels (email, push, in-app) are supported in MVP, and what specific thresholds define a "high-confidence, high-relevance" new match worth notifying about?
6. **Data retention and deletion policy:** What is the exact policy and timeline for data deletion upon account closure or user request?
7. **Minimum data threshold for confidence scoring:** What is considered "insufficient" Career Profile or job data such that a match should be withheld or heavily flagged as low-confidence, versus simply shown with a lower confidence label?
8. **Manual re-run of Job Discovery:** Is on-demand refresh of job discovery in MVP scope, or does discovery run only on a fixed schedule?
9. **Secondary user types:** Are there any secondary users (e.g., college placement cells, bootcamp administrators) in scope for MVP, or is JobPilot single-user-only at this stage?

---

## 19. Future Scope

Based only on the Founder Context's stated long-term direction:

### Version 1.5
- Recruiter Intelligence module (identifying and understanding recruiter/hiring-manager behavior).
- Expanded notification and engagement capabilities beyond the minimal MVP set.

### Version 2
- Interview Intelligence module (interview preparation tailored to specific roles/companies).
- HR Discovery, Cold Email Drafting, and Company Research modules.
- Career DNA: evolving the static Career Profile into a continuously-learning representation informed by resume updates, applications, learning progress, preferences, projects, and interactions.

**Career Profile → Career DNA Evolution**

```mermaid
flowchart TD
    R[Resume] --> CP[Career Profile]
    CP --> AP[Applications]
    AP --> L[Learning]
    L --> PR[Projects]
    PR --> IO[Interview Outcomes]
    IO --> DNA[Career DNA]
```

Career DNA is not a feature to be switched on — it is *earned* over time as a user accumulates applications, learning progress, projects, and real interview outcomes on top of their initial Career Profile. This distinction matters for planning: Career DNA cannot be meaningfully built or demoed against a single user session, and any Version 2 work here should be scoped with a data-accumulation runway in mind.

### Version 3
- Salary Intelligence.
- Career News.
- Potential expansion beyond technical careers, once the technical-careers loop is proven (per Founder Context's implied long-term trajectory).

Chrome Extension, Mobile App, and Fully Autonomous Job Application are named in Founder Context as excluded from MVP but are not explicitly assigned to a future version — see [Open Questions](#18-open-questions) if roadmap sequencing for these is needed.

---

## 20. Acceptance Criteria

**Authentication**
DONE means:
- A new user can sign up and reach Resume Upload.
- A returning user can log in and reach their existing Dashboard state.
- No cross-user data access is possible.

**Resume Upload**
DONE means:
- Resume uploads successfully.
- Career Profile is generated.
- User sees the Dashboard.
- Parsing errors are handled with a clear, specific message.

**Career Profile**
DONE means:
- Extracted profile data is fully viewable by the user.
- User edits persist and propagate to Job Discovery, Match Engine, and Skill Gap Analysis.
- Preferences (roles, locations, seniority) are captured and used in matching.

**Job Discovery**
DONE means:
- Jobs from all active connectors appear in a single, de-duplicated feed.
- User-submitted URLs are accepted and enter the same feed.
- Unavailable connectors degrade gracefully without breaking the feed.

**Match Engine**
DONE means:
- Every job in the feed has a Match Score.
- Every Match Score has an explanation and a confidence level.
- Low-confidence scores are visually and textually distinguishable.

**Skill Gap Analysis**
DONE means:
- Missing skills are identified relative to the current job feed.
- Each missing skill states its opportunity unlock.
- Skills are presented in priority order.

**Application Tracker**
DONE means:
- User can save any job.
- User can update a job's status across all five defined statuses.
- Status changes persist across sessions.

**Dashboard**
DONE means:
- All Must Have dashboard sections (Section 7) render correctly given available data.
- Appropriate empty states render when underlying data is not yet available.
- The "Next Improvement Opportunity" is always present and singular (not a list of unprioritized options).

**Settings**
DONE means:
- Preference changes are reflected in subsequent Job Discovery and Match Engine runs.
- Data deletion requests are processed per policy (pending resolution — see [Open Questions](#18-open-questions)).

---

## 21. Out of Scope

Restated from Founder Context "Not in MVP," and confirmed as out of scope for this PRD:

- HR Discovery
- Cold Email Drafting
- Interview Kit
- Company Research
- Salary Intelligence
- Career News
- Automatic Applications
- Chrome Extension
- Mobile App

Additionally, out of scope for this PRD specifically (regardless of MVP status): implementation details, database schemas, API definitions, and UI mockups.

---

## 22. Glossary

| Term | Definition |
|---|---|
| **Career Profile** | The structured representation of a user's skills, experience, projects, and preferences, derived from their resume and their own edits. Serves as the reference point for Job Discovery, Match Engine, and Skill Gap Analysis. |
| **Career DNA** | The long-term evolution of the Career Profile into a continuously-learning representation, updated from resume changes, applications, learning progress, preferences, projects, and interactions. |
| **Opportunity Unlock** | The measure of how many/which additional job matches a specific skill, if acquired, would make available to the user. |
| **Match Score** | A per-job score indicating how well a job fits a user's Career Profile, based on skills, projects, and location. |
| **Confidence Score** | A rating of how reliable a given Match Score is, based on the completeness and clarity of the underlying profile and job data. |
| **Application Tracker** | The module that lets users track a job's status through five stages: Saved, Applied, Interview, Rejected, Offer. |
| **Skill Gap** | A skill identified as missing from a user's Career Profile relative to their target roles, prioritized by opportunity impact. |
| **Career Intelligence** | The umbrella system synthesizing Career Profile, Job Discovery, Match, Skill, and Resume Intelligence into holistic career guidance over time. |

---

## 23. Appendix

### Assumptions
(Restated and scoped from Founder Context, relevant to implementation planning)
- Job source connector access (LinkedIn, Wellfound, Internshala) is assumed technically and legally feasible; this is not yet confirmed (see Founder Context Risks).
- Resume parsing is assumed to reach an accuracy level sufficient for a trustworthy Career Profile without heavy manual correction in MVP.
- The initial user base is assumed to be primarily India-based, based on the named connectors and user segments, though this is not explicitly confirmed.

### Dependencies
- Availability and stability of external job platforms (LinkedIn, Wellfound, Internshala) and company career pages as data sources.
- Resume parsing capability (Resume Intelligence) as a prerequisite for Career Profile generation.
- Career Profile as a prerequisite for Job Discovery, Match Engine, and Skill Gap Analysis — all three depend on it directly.

### External Systems
- LinkedIn (connector)
- Wellfound (connector)
- Internshala (connector)
- Company Career Pages (connector)
- User-Provided URLs (manual connector)

### Connector Overview

```mermaid
flowchart LR
    subgraph Connectors
        L[LinkedIn]
        W[Wellfound]
        I[Internshala]
        C[Company Career Pages]
        U[User-Provided URLs]
    end
    Connectors --> N[Normalized Job Feed]
    N --> M[Match Engine]
    M --> D[Dashboard]
    M --> S[Skill Gap Analysis]
```

Each connector is treated as an independent, swappable module per the Founder Context's architectural principle — enabling new job sources to be added without redesigning Job Discovery as a whole.

---

*End of PRD.*