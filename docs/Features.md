# Features

**Version:** 1.0
**Status:** Final
**Product:** JobPilot

---

# Purpose

This document defines every major feature included in the MVP.

Each feature includes:

- Purpose
- User Story
- Functional Requirements
- Inputs
- Outputs
- Acceptance Criteria
- Dependencies
- Future Enhancements

The goal is to ensure every developer understands exactly what each feature should accomplish before implementation begins.

---

# Feature 1 — Authentication

## Purpose

Allow users to securely access their JobPilot workspace.

---

## User Story

As a user,

I want to securely log into JobPilot

so that my Career Profile and applications remain private.

---

## Functional Requirements

Users should be able to

- Register
- Login
- Logout
- Reset Password

---

## Inputs

- Email
- Password

---

## Outputs

Authenticated session.

---

## Acceptance Criteria

✓ User can register.

✓ User can login.

✓ Invalid credentials handled.

✓ Session persists.

---

## Future Enhancements

- Google Login
- GitHub Login
- Microsoft Login

---

# Feature 2 — Resume Upload

## Purpose

Generate an initial Career Profile.

---

## User Story

As a student,

I want to upload my resume

so JobPilot can understand my current profile.

---

## Functional Requirements

Users upload

- PDF Resume

System extracts

- Skills
- Projects
- Education
- Experience
- Certifications

Resume remains editable.

---

## Outputs

Career Profile V1.

---

## Acceptance Criteria

✓ Resume uploaded.

✓ Resume parsed.

✓ User reviews extracted information.

✓ User can edit mistakes.

---

## Future Enhancements

- DOCX support
- Multiple resume versions
- Portfolio parsing

---

# Feature 3 — Career Profile

## Purpose

Represent the user's current professional profile.

---

## User Story

As a user,

I want JobPilot to understand me

without filling long forms.

---

## Functional Requirements

Store

- Skills
- Projects
- Preferred Roles
- Preferred Location
- Experience
- Education

Career Profile updates over time.

---

## Outputs

Career Snapshot.

---

## Acceptance Criteria

✓ Profile created.

✓ User editable.

✓ Changes reflected immediately.

---

## Future Enhancements

Career DNA Engine.

---

# Feature 4 — Job Discovery

## Purpose

Aggregate relevant opportunities.

---

## Job Sources

- LinkedIn
- Wellfound
- Internshala
- Company Career Pages
- Manual URL

Architecture should support future connectors.

---

## User Story

As a student,

I want to discover opportunities

without opening multiple websites.

---

## Functional Requirements

Display

- Company
- Position
- Location
- Employment Type
- Source
- Apply Link

Allow

- Search
- Sort
- Filters

---

## Acceptance Criteria

✓ Jobs retrieved.

✓ Duplicate jobs removed.

✓ Filters work correctly.

---

## Future Enhancements

Additional connectors.

---

# Feature 5 — Match Engine

## Purpose

Determine how suitable each opportunity is.

This is JobPilot's core feature.

---

## User Story

As a user,

I want to know whether I should apply

before spending time applying.

---

## Inputs

Career Profile

Job Description

User Preferences

---

## Outputs

Match Score

Confidence

Strengths

Missing Skills

Recommendation

---

## Functional Requirements

Every recommendation must explain

- Why it matches

- Why it doesn't

- What improves the score

---

## Acceptance Criteria

Every job contains

✓ Match Score

✓ Confidence

✓ Explanation

✓ Missing Skills

---

## Future Enhancements

Career DNA powered matching.

---

# Feature 6 — Skill Gap Analysis

## Purpose

Transform missing skills into learning opportunities.

---

## User Story

As a user,

I want to know what to learn next

so I can qualify for more opportunities.

---

## Functional Requirements

Display

- Missing Skills
- Priority
- Explanation
- Opportunity Unlock

---

## Acceptance Criteria

Recommendations should

✓ Explain reasoning.

✓ Connect learning to opportunities.

---

## Future Enhancements

Learning providers.

Courses.

Certificates.

---

# Feature 7 — Dashboard

## Purpose

Provide daily career clarity.

---

## Dashboard Sections

Today's Opportunities

Career Snapshot

Action Center

Learning

Recent Activity

---

## User Story

As a user,

I want to immediately know

what I should do today.

---

## Acceptance Criteria

Dashboard answers

- What should I apply for?

- What should I improve?

- What needs follow-up?

within 30 seconds.

---

# Feature 8 — Application Tracker

## Purpose

Track every application.

---

## Statuses

Saved

Applied

Interview

Rejected

Offer

Archived

---

## User Story

As a user,

I want one place to manage every application.

---

## Functional Requirements

Allow

Status updates

Notes

Application history

---

## Acceptance Criteria

Users always know

the current status of every application.

---

## Future Enhancements

Automatic email parsing.

Calendar integration.

---

# Feature 9 — Opportunity Unlock

## Purpose

Show users the career impact of learning a skill.

---

## User Story

As a user,

I want to understand

whether learning a technology is worth my time.

---

## Functional Requirements

Display

Recommended Skill

Reason

Estimated Opportunity Increase

Priority

---

## Example

Docker

Recommended because it frequently appears in backend internship requirements matching your interests.

---

## Acceptance Criteria

Every learning recommendation

includes

- Reason

- Career impact

- Priority

---

# Feature Relationships

Resume Upload

↓

Career Profile

↓

Job Discovery

↓

Match Engine

↓

Skill Gap

↓

Opportunity Unlock

↓

Application Tracker

↓

Career Growth

---

# Future Features

Not included in MVP

- Resume Tailoring
- Recruiter Discovery
- Cold Email Generation
- Interview Intelligence
- Company Research
- Market Intelligence
- Salary Insights
- Chrome Extension
- Mobile Application

---

# MVP Feature Summary

| Feature | MVP |
|----------|-----|
| Authentication | ✅ |
| Resume Upload | ✅ |
| Career Profile | ✅ |
| Job Discovery | ✅ |
| Match Engine | ✅ |
| Skill Gap | ✅ |
| Dashboard | ✅ |
| Application Tracker | ✅ |
| Opportunity Unlock | ✅ |
| Career DNA | ❌ Future |
| Interview Intelligence | ❌ Future |
| Recruiter Discovery | ❌ Future |
| Resume Tailoring | ❌ Future |

---

# Guiding Principle

Every feature should answer one question:

**"Will this help the user make a better career decision?"**

If the answer is no, the feature should not be included in the MVP.