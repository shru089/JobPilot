# JobPilot — API Specification (v1.1)

> **Source of truth:** Founder_Context.md, JobPilot_PRD.md, and companion docs (`docs/14_ProductLoop.md`, `docs/05_ProductPersonality.md`, `docs/24_DesignPrinciples.md`)
> **Status:** v1.1 — reviewed and frozen for initial implementation. Future changes should be scoped as a new version rather than further pre-build iteration.
> **Audience:** Backend engineers, frontend engineers, AI engineers implementing against this API.

This document defines the contract. It does not define implementation, database schema, or backend code.

---

## Version History

### v1.1 (this version) — Review Changes Applied

| # | Change | Reason |
|---|---|---|
| 1 | Moved `POST /auth/forgot-password` and `POST /auth/reset-password` to [Future APIs](#17-future-apis) | Not required for MVP; keeps auth surface lean |
| 2 | Moved the entire Notifications module to [Future APIs](#17-future-apis) | Not committed to MVP build; PRD only defines notification principles, not a shipped module |
| 3 | Removed the standalone Learning module (`GET /learning`, `POST /learning/progress`, `GET /learning/recommendations`) | Learning was never a distinct service — it's produced by Career Profile → Skill Gap → Opportunity Unlock. `GET /opportunity-unlock` and the existing skill-update path already cover it |
| 4 | Consolidated `PATCH /profile/preferences`, `PATCH /profile/skills`, `PATCH /profile/projects`, and `PATCH /career-profile` into a single `PATCH /career-profile` accepting partial updates | Five overlapping PATCH endpoints for the same underlying resource was unnecessary surface area |
| 5 | Added [Connector APIs](#7-jobs) (`POST /connectors/{source}/sync`, `GET /connectors/status`) | Job Discovery doesn't run itself — something has to trigger each connector, and this was missing entirely from v1.0 |
| 6 | Added [Internal AI Service Endpoints](#9-internal-ai-service-endpoints) | Match Engine, Skill Gap, and Career Profile generation are AI-driven processes that need their own internal contract, separate from the public-facing endpoints that consume their output |
| 7 | Added dashboard caching behavior and `POST /dashboard/refresh` | `GET /dashboard` recomputing the full pipeline on every request doesn't scale; now it serves a cached payload with an explicit refresh trigger |
| 8 | Added `GET /career-memory` to [Future APIs](#17-future-apis) | Career DNA depends on an underlying Career Memory layer (resume + projects + applications + corrections + learning) that v1.0 never named explicitly |
| 9 | Added `POST /feedback` | Lets users flag an incorrect recommendation — direct input into improving Match Engine and Skill Gap accuracy over time |
| 10 | Marked AI service endpoints as internal, not publicly exposed | Prevents them from being mistaken for client-callable API surface |

All other v1.0 content (response format, error codes, status codes, Resume, Match Engine, Skill Gap structure, Applications, Health) is unchanged and carried forward as-is.

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Authentication](#2-authentication)
3. [User Profile](#3-user-profile)
4. [Resume](#4-resume)
5. [Career Profile](#5-career-profile)
6. [Dashboard](#6-dashboard)
7. [Jobs](#7-jobs)
8. [Match Engine](#8-match-engine)
9. [Internal AI Service Endpoints](#9-internal-ai-service-endpoints)
10. [Skill Gap](#10-skill-gap)
11. [Applications](#11-applications)
12. [Feedback](#12-feedback)
13. [Health](#13-health)
14. [API Summary Table](#14-api-summary-table)
15. [Authentication Matrix](#15-authentication-matrix)
16. [Endpoint Dependency Diagram](#16-endpoint-dependency-diagram)
17. [Future APIs](#17-future-apis)
18. [Open Questions](#18-open-questions)

---

## 1. Introduction

### Purpose

This specification defines every REST API endpoint required to implement JobPilot's MVP, as scoped in `JobPilot_PRD.md`. It is written so that frontend and backend engineers can begin implementation directly from this document without re-reading the PRD.

### API Philosophy

JobPilot's API follows the same principles as the product itself (see `docs/05_ProductPersonality.md`):

- **Explainable by default.** Endpoints that return AI-derived output (Match Engine, Skill Gap) always include an explanation and confidence field — never a bare score.
- **Predictable and boring.** Consistent naming, consistent response shape, consistent error format. No endpoint should surprise a developer who has used another endpoint in this API.
- **User remains in control.** No endpoint auto-submits a job application on the user's behalf. `POST /applications` always represents a user-confirmed action.
- **Lean MVP surface.** Endpoints that don't serve the Core Product Loop (`docs/14_ProductLoop.md`) directly are deferred rather than built speculatively — see [Future APIs](#17-future-apis).

### Versioning Strategy

All endpoints are prefixed with `/api/v1/`. Breaking changes will be introduced under a new version prefix (`/api/v2/`); the previous version remains available for a deprecation window (**📌 Assumption — exact deprecation window not yet defined, see Open Questions**).

### Authentication Overview

JobPilot uses **JWT (JSON Web Token)** authentication. Authenticated requests must include:

```
Authorization: Bearer <access_token>
```

- Access tokens are short-lived.
- Refresh tokens are used to obtain new access tokens via `POST /auth/refresh`.
- The API is fully **stateless** — no server-side session state is maintained between requests.

### Response Format

All responses follow one of two shapes.

**Success**
```json
{
  "success": true,
  "data": {}
}
```

**Failure**
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable description of what went wrong."
  }
}
```

### Error Handling

| Error Code | Typical HTTP Status | Meaning |
|---|---|---|
| `UNAUTHORIZED` | 401 | Missing, invalid, or expired authentication token. |
| `FORBIDDEN` | 403 | Authenticated, but not permitted to perform this action on this resource. |
| `VALIDATION_ERROR` | 422 | Request body or parameters failed validation. |
| `NOT_FOUND` | 404 | The requested resource does not exist or does not belong to the caller. |
| `FILE_TOO_LARGE` | 413 | Uploaded file exceeds the configured size limit. |
| `UNSUPPORTED_FORMAT` | 422 | Uploaded file is not one of the supported formats. |
| `RESUME_PARSE_FAILED` | 422 | Resume was received but could not be parsed into structured data. |
| `MATCH_ENGINE_FAILED` | 500 | Match Engine could not produce a score for the requested job/profile pair. |
| `JOB_NOT_FOUND` | 404 | The referenced job listing does not exist or is no longer available. |
| `APPLICATION_NOT_FOUND` | 404 | The referenced tracked application does not exist for this user. |
| `CONNECTOR_UNAVAILABLE` | 503 | A requested connector sync could not run because the source is temporarily unreachable. |
| `RATE_LIMIT_EXCEEDED` | 429 | Caller has exceeded the allowed request rate. |
| `INTERNAL_SERVER_ERROR` | 500 | An unexpected server-side failure occurred. |

### HTTP Status Codes Used

| Code | Meaning | Used For |
|---|---|---|
| 200 | OK | Successful GET/PATCH returning data |
| 201 | Created | Successful resource creation |
| 202 | Accepted | Request accepted for asynchronous processing |
| 204 | No Content | Successful action with no body to return (e.g., DELETE) |
| 400 | Bad Request | Malformed request syntax |
| 401 | Unauthorized | Authentication missing or invalid |
| 403 | Forbidden | Authenticated but not authorized |
| 404 | Not Found | Resource does not exist |
| 409 | Conflict | Request conflicts with current resource state |
| 413 | Payload Too Large | File exceeds size limit |
| 422 | Unprocessable Entity | Validation failure or unsupported format |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Unexpected failure |
| 503 | Service Unavailable | A dependency (e.g., a connector source) is temporarily unreachable |

---

## 2. Authentication

> **v1.1 change:** Forgot/reset password moved to [Future APIs](#17-future-apis) — not required to ship the MVP loop.

### `POST /api/v1/auth/register`

**Purpose:** Create a new JobPilot user account.
**Auth Required:** No

**Request Body**
```json
{
  "email": "user@example.com",
  "password": "string (min 8 chars)",
  "full_name": "string"
}
```

**Validation Rules**

| Field | Rule |
|---|---|
| `email` | Required, valid email format, must not already be registered |
| `password` | Required, minimum 8 characters (**📌 Assumption**) |
| `full_name` | Required, non-empty string |

**Business Rules**
- Duplicate email registration returns `409 Conflict`.

**Success Response** `201 Created`
```json
{
  "success": true,
  "data": { "user_id": "usr_123", "email": "user@example.com", "full_name": "Shru Singh", "created_at": "2026-07-09T10:00:00Z" }
}
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 409 | `VALIDATION_ERROR` | Email already registered |
| 422 | `VALIDATION_ERROR` | Missing/invalid fields |

**Acceptance Criteria:** A valid, unique email + valid password creates a new account and returns `201`; a duplicate email returns `409` without creating a second account.

**Dependencies:** None (entry point).

---

### `POST /api/v1/auth/login`

**Purpose:** Authenticate an existing user and issue access/refresh tokens.
**Auth Required:** No

**Request Body**
```json
{ "email": "user@example.com", "password": "string" }
```

**Business Rules:** Incorrect credentials return `401 UNAUTHORIZED` regardless of whether the email exists, to avoid leaking account existence.

**Success Response** `200 OK`
```json
{
  "success": true,
  "data": { "access_token": "eyJ...", "refresh_token": "eyJ...", "expires_in": 900, "user_id": "usr_123" }
}
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 401 | `UNAUTHORIZED` | Invalid email/password combination |
| 422 | `VALIDATION_ERROR` | Missing fields |
| 429 | `RATE_LIMIT_EXCEEDED` | Too many failed login attempts |

**Acceptance Criteria:** Correct credentials return a valid token pair; incorrect credentials never reveal whether the email is registered.

**Dependencies:** `POST /auth/register`.

---

### `POST /api/v1/auth/logout`

**Purpose:** Invalidate the current session's refresh token.
**Auth Required:** Yes

**Request Body**
```json
{ "refresh_token": "eyJ..." }
```

**Success Response** `204 No Content`

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 401 | `UNAUTHORIZED` | Missing/invalid access token |
| 422 | `VALIDATION_ERROR` | Missing refresh token in body |

**Acceptance Criteria:** After logout, the provided refresh token can no longer be used at `POST /auth/refresh`.

**Dependencies:** `POST /auth/login`.

---

### `POST /api/v1/auth/refresh`

**Purpose:** Exchange a valid refresh token for a new access token.
**Auth Required:** No (refresh token itself is the credential)

**Request Body**
```json
{ "refresh_token": "eyJ..." }
```

**Success Response** `200 OK`
```json
{ "success": true, "data": { "access_token": "eyJ...", "expires_in": 900 } }
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 401 | `UNAUTHORIZED` | Refresh token invalid, expired, or revoked |

**Acceptance Criteria:** A valid, non-revoked refresh token returns a new access token; a revoked or expired one is rejected.

**Dependencies:** `POST /auth/login`, `POST /auth/logout`.

---

## 3. User Profile

> **Scope note (v1.1):** This section is strictly account identity (name, email, account deletion). All career-related fields — skills, projects, experience, preferences — now live exclusively under [Career Profile](#5-career-profile) via a single consolidated `PATCH /career-profile`.

### `GET /api/v1/profile`

**Purpose:** Retrieve the authenticated user's account profile.
**Auth Required:** Yes

**Success Response** `200 OK`
```json
{
  "success": true,
  "data": { "user_id": "usr_123", "email": "shru@example.com", "full_name": "Shru Singh", "created_at": "2026-01-10T09:00:00Z" }
}
```

**Error Responses:** `401 UNAUTHORIZED`.

**Acceptance Criteria:** Returns only the authenticated user's own data.

**Dependencies:** `POST /auth/login`.

---

### `PATCH /api/v1/profile`

**Purpose:** Update account-level fields (name, email) only.
**Auth Required:** Yes

**Request Body**
```json
{ "full_name": "string (optional)", "email": "string (optional)" }
```

**Validation Rules**

| Field | Rule |
|---|---|
| `email` | If provided, must be valid format and not already in use |
| `full_name` | If provided, non-empty |

**Success Response** `200 OK` — returns updated profile object.

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 409 | `VALIDATION_ERROR` | New email already in use |
| 422 | `VALIDATION_ERROR` | Invalid field values |

**Acceptance Criteria:** Only provided fields are updated.

**Dependencies:** `GET /profile`.

---

### `DELETE /api/v1/profile`

**Purpose:** Delete the authenticated user's account and associated data.
**Auth Required:** Yes

**Business Rules:** Destructive, likely irreversible (**📌 Assumption — exact retention/deletion policy remains an Open Question**). Cascades to Resume, Career Profile, and Applications.

**Success Response** `204 No Content`

**Error Responses:** `401 UNAUTHORIZED`.

**Acceptance Criteria:** After deletion, the user's credentials no longer authenticate.

**Dependencies:** All modules storing user-linked data.

---

## 4. Resume

### `POST /api/v1/resume/upload`

**Purpose:** Upload a resume file to seed or refresh the Career Profile.
**Auth Required:** Yes

**Request Body:** `multipart/form-data` with a single `file` field.

**File Limits**

| Constraint | Value |
|---|---|
| Max file size | 5 MB (**📌 Assumption**) |
| Supported formats | `.pdf`, `.docx` (**📌 Assumption**) |

**Validation Rules**

| Rule | Failure Code |
|---|---|
| File must be present | `VALIDATION_ERROR` |
| File must not exceed max size | `FILE_TOO_LARGE` |
| File must be a supported format | `UNSUPPORTED_FORMAT` |

**Business Rules:** Triggers Resume Intelligence (see [Internal AI Service Endpoints](#9-internal-ai-service-endpoints)) to generate/update the Career Profile. A resume with little extractable content should complete with a partial parse and prompt manual completion, not hard-fail.

**Success Response** `201 Created`
```json
{ "success": true, "data": { "resume_id": "res_456", "status": "processing", "uploaded_at": "2026-07-09T10:00:00Z" } }
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 413 | `FILE_TOO_LARGE` | File exceeds max size |
| 422 | `UNSUPPORTED_FORMAT` | File is not `.pdf` or `.docx` |
| 422 | `RESUME_PARSE_FAILED` | File is a supported format but corrupted/unreadable |

**Acceptance Criteria:** A supported, valid resume uploads successfully and returns a `resume_id` with `status: "processing"`.

**Dependencies:** `POST /career-profile/generate` (triggered automatically).

---

### `GET /api/v1/resume`

**Purpose:** Retrieve metadata and status for the user's current resume.
**Auth Required:** Yes

**Success Response** `200 OK`
```json
{ "success": true, "data": { "resume_id": "res_456", "filename": "shru_resume.pdf", "status": "parsed", "uploaded_at": "2026-07-09T10:00:00Z" } }
```

**Error Responses:** `404 NOT_FOUND` if no resume has been uploaded.

**Dependencies:** `POST /resume/upload`.

---

### `DELETE /api/v1/resume`

**Purpose:** Remove the user's current resume file.
**Auth Required:** Yes

**Business Rules:** Does not delete the already-generated Career Profile (see [Open Questions](#18-open-questions)).

**Success Response** `204 No Content`

**Error Responses:** `404 NOT_FOUND`.

**Dependencies:** None.

---

### `POST /api/v1/resume/reparse`

**Purpose:** Re-run Resume Intelligence on the existing uploaded resume.
**Auth Required:** Yes

**Business Rules:** Overwrites resume-derived fields; user-added manual corrections should be preserved rather than overwritten (**📌 Assumption — merge behavior unresolved, see Open Questions**).

**Success Response** `202 Accepted`
```json
{ "success": true, "data": { "resume_id": "res_456", "status": "processing" } }
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `NOT_FOUND` | No resume exists to reparse |
| 422 | `RESUME_PARSE_FAILED` | Reparse attempted but failed |

**Dependencies:** `POST /resume/upload`, Career Profile generation.

---

### `GET /api/v1/resume/history`

**Purpose:** List previously uploaded resume versions.
**Auth Required:** Yes

**Query Parameters**

| Param | Type | Default |
|---|---|---|
| `page` | integer | 1 |
| `page_size` | integer | 20 |

**Success Response** `200 OK`
```json
{ "success": true, "data": { "items": [{ "resume_id": "res_455", "filename": "old_resume.pdf", "uploaded_at": "2026-05-01T10:00:00Z" }], "page": 1, "page_size": 20, "total": 1 } }
```

**Acceptance Criteria:** Returns resumes in reverse-chronological order.

**Dependencies:** `POST /resume/version`.

---

### `POST /api/v1/resume/version`

**Purpose:** Save the current resume as a named version before uploading a new one.
**Auth Required:** Yes

**Request Body**
```json
{ "label": "string (optional)" }
```

**Success Response** `201 Created`
```json
{ "success": true, "data": { "resume_id": "res_456", "label": "Pre-internship-season update", "archived_at": "2026-07-09T10:00:00Z" } }
```

**Error Responses:** `404 NOT_FOUND` if no current resume exists.

**Dependencies:** `GET /resume/history`.

---

## 5. Career Profile

> **v1.1 change:** All career-related updates — skills, projects, experience, preferences — now go through one consolidated `PATCH /career-profile` accepting a partial body. `GET` sub-views for skills/projects/preferences remain as convenience reads only.

### `GET /api/v1/career-profile`

**Purpose:** Retrieve the full structured Career Profile.
**Auth Required:** Yes

**Success Response** `200 OK`
```json
{
  "success": true,
  "data": {
    "skills": [{ "name": "Python", "source": "resume" }, { "name": "Docker", "source": "user_added" }],
    "projects": [{ "id": "prj_1", "title": "JobPilot", "description": "...", "source": "resume" }],
    "experience": [{ "title": "AI Intern", "company": "...", "duration": "3 months" }],
    "preferences": { "target_roles": ["Backend Engineer"], "locations": ["Mumbai"], "seniority": "entry-level" },
    "generated_at": "2026-07-09T10:01:00Z",
    "last_updated_at": "2026-07-09T10:01:00Z"
  }
}
```

**Error Responses:** `404 NOT_FOUND` if no Career Profile has been generated yet.

**Acceptance Criteria:** Reflects both resume-derived data and any user corrections.

**Dependencies:** `POST /career-profile/generate`.

---

### `POST /api/v1/career-profile/generate`

**Purpose:** Generate (or regenerate) the Career Profile from the current resume.
**Auth Required:** Yes

**Business Rules:** Typically auto-triggered by `POST /resume/upload`; exists standalone for explicit re-generation after `POST /resume/reparse`. Prerequisite for Job Discovery, Match Engine, and Skill Gap Analysis.

**Success Response** `202 Accepted`
```json
{ "success": true, "data": { "status": "processing" } }
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `NOT_FOUND` | No resume exists to generate from |
| 422 | `RESUME_PARSE_FAILED` | Underlying resume could not be parsed |

**Dependencies:** `POST /resume/upload`; feeds Job Discovery, Match Engine, Skill Gap Analysis.

---

### `PATCH /api/v1/career-profile`

**Purpose:** The single endpoint for all Career Profile edits — skills, projects, experience, and preferences — each accepted as an optional partial field. Replaces v1.0's separate `PATCH /profile/preferences`, `PATCH /profile/skills`, and `PATCH /profile/projects`.
**Auth Required:** Yes

**Request Body** *(all fields optional — only send what's changing)*
```json
{
  "skills": { "add": ["Kubernetes"], "remove": ["jQuery"] },
  "projects": {
    "add": [{ "title": "string", "description": "string" }],
    "update": [{ "id": "prj_1", "title": "string", "description": "string" }],
    "remove": ["prj_2"]
  },
  "experience": [{ "title": "string", "company": "string", "duration": "string" }],
  "preferences": { "target_roles": ["Backend Engineer"], "locations": ["Mumbai"], "seniority": "entry-level" }
}
```

**Validation Rules**

| Field | Rule |
|---|---|
| `skills.remove` | Must reference skills currently on the profile |
| `projects.update[].id` / `projects.remove` | Must reference project IDs owned by the user |
| `preferences.seniority` | Optional enum: `student` \| `entry-level` \| `mid-level` (**📌 Assumption**) |

**Business Rules**
- Per Product Principle "never fake skills," skills only enter the profile via resume extraction or this endpoint — never silently inferred elsewhere.
- Any change made here must propagate to the next `GET /matches` and `GET /skill-gap` call, and should trigger `POST /matches/refresh` internally.

**Success Response** `200 OK` — returns the full updated Career Profile (same shape as `GET /career-profile`).

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `NOT_FOUND` | `projects.update`/`projects.remove` references an ID that doesn't exist for this user |
| 422 | `VALIDATION_ERROR` | Invalid field values (e.g., removing a skill not present, invalid seniority enum) |

**Acceptance Criteria:** A request touching only one field (e.g., just `preferences`) leaves all other Career Profile data untouched; edits are reflected in the next Match Engine and Skill Gap run.

**Dependencies / Related Services:** Match Engine, Skill Gap Analysis.

---

### `GET /api/v1/career-profile/summary`

**Purpose:** Condensed Career Profile view for the Dashboard's "Career Snapshot" (Priority 2 tier).
**Auth Required:** Yes

**Success Response** `200 OK`
```json
{ "success": true, "data": { "top_skills": ["Python", "FastAPI"], "strengths": ["Strong backend project depth", "Relevant internship experience"], "profile_completeness": 0.82 } }
```

**Dependencies:** `GET /dashboard`.

---

### `GET /api/v1/career-profile/readiness`

**Purpose:** Assessment of how "ready" the Career Profile is to produce high-confidence matches.
**Auth Required:** Yes

**Success Response** `200 OK`
```json
{ "success": true, "data": { "readiness_level": "medium", "missing_fields": ["projects", "preferred_locations"], "reason": "Adding project details will improve match confidence." } }
```

**Acceptance Criteria:** `readiness_level` uses the same `high`/`medium`/`low` vocabulary as Match Engine confidence.

**Dependencies:** Match Engine (confidence scoring).

---

## 6. Dashboard

> **v1.1 change:** `GET /dashboard` now serves a **cached** payload rather than recomputing the full pipeline on every call. `POST /dashboard/refresh` explicitly triggers recomputation.

### `GET /api/v1/dashboard`

**Purpose:** Return the consolidated Dashboard payload, per PRD Section 7's four priority tiers.
**Auth Required:** Yes

**Query Parameters**

| Param | Type | Default | Description |
|---|---|---|---|
| `jobs_limit` | integer | 10 | Max number of jobs returned in `recommended_jobs` (**📌 Assumption**) |

**Business Rules**
- Returns the **last computed** dashboard payload, not a live recalculation. A `generated_at` timestamp is always included so the client can show staleness if relevant.
- Recomputation happens via `POST /dashboard/refresh`, either triggered explicitly by the client or internally after events that should invalidate the cache (resume reparse, Career Profile edit, new Job Discovery sync completing).

**Success Response** `200 OK`
```json
{
  "success": true,
  "data": {
    "generated_at": "2026-07-09T09:00:00Z",
    "recommended_jobs": [{ "job_id": "job_789", "title": "Backend Engineer", "company": "Acme Corp", "match_score": 78, "confidence": "high" }],
    "application_summary": { "saved": 4, "applied": 6, "interview": 1, "rejected": 2, "offer": 0 },
    "career_snapshot": { "top_skills": ["Python", "FastAPI"], "strengths": ["Strong backend project depth"] },
    "opportunity_unlock": [
      { "skill": "Docker", "unlocks_count": 93, "estimated_match_increase": "18%", "priority": "high", "reason": "Appears in 63% of backend jobs matching your goals." }
    ],
    "recent_activity": [
      { "type": "match_found", "job_id": "job_789", "timestamp": "2026-07-09T09:00:00Z" },
      { "type": "status_updated", "application_id": "app_12", "new_status": "Interview", "timestamp": "2026-07-08T14:00:00Z" }
    ],
    "next_improvement_opportunity": { "type": "skill", "skill": "Docker", "message": "Learning Docker would unlock 93 more backend opportunities." }
  }
}
```

**Error Responses:** `401 UNAUTHORIZED`.

**Acceptance Criteria:** All Priority 1–4 tiers render correctly given available cached data, with appropriate empty states when a section has never been computed (e.g., no resume uploaded yet).

**Dependencies:** `POST /dashboard/refresh`.

---

### `POST /api/v1/dashboard/refresh`

**Purpose:** Trigger a full recomputation of the dashboard pipeline: Career Profile → Job Discovery → Match Engine → Skill Gap → Dashboard.
**Auth Required:** Yes

**Business Rules**
- Asynchronous — returns immediately with a processing status; the client should poll `GET /dashboard` or listen for a future webhook/event (see [Future APIs](#17-future-apis) on Webhooks) to know when the refresh is complete.
- Should be triggered automatically after: `POST /career-profile/generate` completes, `PATCH /career-profile` is called, or a connector sync (`POST /connectors/{source}/sync`) completes.

**Success Response** `202 Accepted`
```json
{ "success": true, "data": { "status": "processing", "requested_at": "2026-07-09T09:05:00Z" } }
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `NOT_FOUND` | No Career Profile exists yet to compute a dashboard from |

**Acceptance Criteria:** Following completion, `GET /dashboard` returns a payload with an updated `generated_at` timestamp.

**Dependencies / Related Services:** Career Profile, Job Discovery, Match Engine, Skill Gap Analysis — this is the orchestration endpoint tying all of them together.

---

## 7. Jobs

### `GET /api/v1/jobs`

**Purpose:** Retrieve the normalized, de-duplicated job feed produced by Job Discovery connectors.
**Auth Required:** Yes

**Query Parameters**

| Param | Type | Default | Description |
|---|---|---|---|
| `page` | integer | 1 | Pagination page |
| `page_size` | integer | 20 | Items per page |
| `sort` | string | `match_score_desc` | Sort order (**📌 Assumption**) |

**Success Response** `200 OK`
```json
{ "success": true, "data": { "items": [{ "job_id": "job_789", "title": "Backend Engineer", "company": "Acme Corp", "source": "linkedin_connector", "location": "Mumbai" }], "page": 1, "page_size": 20, "total": 42 } }
```

**Acceptance Criteria:** Jobs from all active connectors appear in a single unified, de-duplicated list.

**Dependencies:** Connector APIs (below).

---

### `GET /api/v1/jobs/{id}`

**Purpose:** Retrieve full detail for a single job listing.
**Auth Required:** Yes

**Path Parameters**

| Param | Type | Description |
|---|---|---|
| `id` | string | Job ID |

**Success Response** `200 OK`
```json
{ "success": true, "data": { "job_id": "job_789", "title": "Backend Engineer", "company": "Acme Corp", "description": "...", "required_skills": ["Python", "Docker"], "location": "Mumbai", "source": "linkedin_connector", "posted_at": "2026-07-01T00:00:00Z" } }
```

**Error Responses:** `404 JOB_NOT_FOUND`.

**Dependencies:** `GET /jobs`.

---

### `POST /api/v1/jobs/search`

**Purpose:** Full-text search across the job feed.
**Auth Required:** Yes

**Request Body**
```json
{ "query": "backend engineer" }
```

**Error Responses:** `422 VALIDATION_ERROR` for empty query.

**Dependencies:** `GET /jobs`.

---

### `POST /api/v1/jobs/filter`

**Purpose:** Filter the job feed by structured criteria.
**Auth Required:** Yes

**Request Body**
```json
{ "locations": ["Mumbai", "Remote"], "sources": ["linkedin_connector"], "min_match_score": 60 }
```

**Success Response** `200 OK` — same shape as `GET /jobs`.

**Acceptance Criteria:** Filters combine with AND logic across fields; multiple values within one field combine with OR logic.

**Dependencies:** `GET /jobs`, Match Engine.

---

### `POST /api/v1/jobs/manual-url`

**Purpose:** Submit a job URL manually via the Manual URL Connector.
**Auth Required:** Yes

**Request Body**
```json
{ "url": "https://example.com/careers/backend-engineer" }
```

**Validation Rules**

| Field | Rule |
|---|---|
| `url` | Required, must be a well-formed, reachable URL |

**Success Response** `201 Created`
```json
{ "success": true, "data": { "job_id": "job_900", "status": "processing" } }
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 422 | `VALIDATION_ERROR` | Malformed URL |
| 422 | `UNSUPPORTED_FORMAT` | URL cannot be parsed as a job listing |

**Dependencies:** Job Discovery, Match Engine.

---

### `GET /api/v1/jobs/saved`

**Purpose:** Retrieve jobs the user has saved.
**Auth Required:** Yes

**Success Response** `200 OK` — same item shape as `GET /jobs`, filtered to saved jobs only.

**Dependencies:** `POST /jobs/save`.

---

### `POST /api/v1/jobs/save`

**Purpose:** Save a job to the Application Tracker with status `Saved`.
**Auth Required:** Yes

**Request Body**
```json
{ "job_id": "job_789" }
```

**Success Response** `201 Created`
```json
{ "success": true, "data": { "application_id": "app_12", "job_id": "job_789", "status": "Saved" } }
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `JOB_NOT_FOUND` | Job does not exist |
| 409 | `VALIDATION_ERROR` | Job is already saved/tracked |

**Dependencies:** Application Tracker.

---

### `DELETE /api/v1/jobs/save/{id}`

**Purpose:** Remove a job from the user's saved list.
**Auth Required:** Yes

**Success Response** `204 No Content`

**Error Responses:** `404 NOT_FOUND`.

**Dependencies:** `POST /jobs/save`.

---

### Connector APIs *(New in v1.1)*

Job Discovery doesn't run itself — these endpoints trigger and monitor the connectors that populate the job feed. Primarily called by internal schedulers/admin tooling rather than the end-user frontend, but documented publicly for backend/ops clarity.

### `POST /api/v1/connectors/{source}/sync`

**Purpose:** Trigger a fetch/sync cycle for a specific connector.
**Auth Required:** Yes (admin/service-level token — **📌 Assumption: exact permission model not yet defined, see Open Questions**)

**Path Parameters**

| Param | Type | Description |
|---|---|---|
| `source` | string | One of: `linkedin`, `wellfound`, `internshala`, `company` |

**Business Rules**
- `manual` is handled separately via `POST /jobs/manual-url` (user-facing), not through this sync endpoint.
- Each connector runs independently; a failure in one does not block others, consistent with PRD Section 6.4's "graceful degradation" requirement.

**Success Response** `202 Accepted`
```json
{ "success": true, "data": { "source": "linkedin", "status": "syncing", "started_at": "2026-07-09T09:00:00Z" } }
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `NOT_FOUND` | Unknown `source` value |
| 503 | `CONNECTOR_UNAVAILABLE` | Source is temporarily unreachable |

**Acceptance Criteria:** A successful sync results in new/updated jobs appearing in `GET /jobs` from that source; an unavailable connector fails gracefully with a clear status rather than affecting other connectors.

**Dependencies / Related Services:** `GET /jobs`, `GET /connectors/status`.

---

### `GET /api/v1/connectors/status`

**Purpose:** Report the current sync status and health of each connector.
**Auth Required:** Yes

**Success Response** `200 OK`
```json
{
  "success": true,
  "data": {
    "connectors": [
      { "source": "linkedin", "status": "healthy", "last_synced_at": "2026-07-09T09:00:00Z" },
      { "source": "wellfound", "status": "unavailable", "last_synced_at": "2026-07-08T09:00:00Z" }
    ]
  }
}
```

**Acceptance Criteria:** Directly supports the PRD's Job Discovery empty/error state requirement — a user-facing "one or more sources temporarily unavailable" message should be sourced from this endpoint.

**Dependencies:** `POST /connectors/{source}/sync`.

---

## 8. Match Engine

### `GET /api/v1/matches`

**Purpose:** Retrieve Match Scores for all jobs currently in the user's feed.
**Auth Required:** Yes

**Query Parameters**

| Param | Type | Default | Description |
|---|---|---|---|
| `page` | integer | 1 | Pagination page |
| `page_size` | integer | 20 | Items per page |
| `min_confidence` | string | — | Optional filter: `high` \| `medium` \| `low` |

**Success Response** `200 OK`
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "job_id": "job_789",
        "match_score": 78,
        "confidence": "high",
        "strengths": ["Strong Python match", "Relevant project: JobPilot backend"],
        "weaknesses": ["No prior production Docker experience"],
        "missing_skills": ["Docker"],
        "recommendation": "Strong candidate — consider applying.",
        "explanation": "Your Python and FastAPI experience closely match this role's core requirements."
      }
    ],
    "page": 1, "page_size": 20, "total": 42
  }
}
```

**Business Rules:** No match score is ever returned without an explanation and a confidence level — a hard requirement, not optional.

**Error Responses:** `500 MATCH_ENGINE_FAILED`.

**Acceptance Criteria:** Every item includes `match_score`, `confidence`, `strengths`, `weaknesses`, `missing_skills`, `recommendation`, and `explanation`.

**Dependencies:** Career Profile, Job Discovery, Skill Gap Analysis (consumes `missing_skills`).

---

### `GET /api/v1/matches/{jobId}`

**Purpose:** Retrieve the full Match Score detail for a single job.
**Auth Required:** Yes

**Success Response** `200 OK` — same shape as a single item in `GET /matches`.

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `JOB_NOT_FOUND` | Job does not exist |
| 500 | `MATCH_ENGINE_FAILED` | Score could not be computed |

**Dependencies:** `GET /jobs/{id}`.

---

### `POST /api/v1/matches/evaluate`

**Purpose:** Force an on-demand match evaluation for a specific job not yet scored.
**Auth Required:** Yes

**Request Body**
```json
{ "job_id": "job_900" }
```

**Success Response** `200 OK` — same shape as a single `GET /matches/{jobId}` result.

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `JOB_NOT_FOUND` | Job does not exist |
| 500 | `MATCH_ENGINE_FAILED` | Evaluation failed |

**Dependencies:** `POST /jobs/manual-url`, Career Profile.

---

### `POST /api/v1/matches/refresh`

**Purpose:** Re-run Match Engine scoring across the full feed after a Career Profile change.
**Auth Required:** Yes

**Business Rules:** Typically auto-triggered by `PATCH /career-profile`; exists standalone for explicit manual refresh.

**Success Response** `202 Accepted`
```json
{ "success": true, "data": { "status": "processing" } }
```

**Error Responses:** `500 MATCH_ENGINE_FAILED`.

**Dependencies:** Career Profile, Job Discovery.

---

## 9. Internal AI Service Endpoints

*(New in v1.1 — internal only, not part of the public client-facing API surface. Documented here so backend/AI engineers share one contract for these processes rather than each team inventing its own internal interface.)*

These endpoints back the public endpoints above (`POST /resume/upload`, `POST /career-profile/generate`, `GET /matches`, `GET /skill-gap`) but are not intended to be called directly by the frontend.

### `POST /internal/ai/extract-resume`

**Purpose:** Extract structured Career Profile data (skills, projects, experience) from a raw resume file.
**Called by:** `POST /resume/upload`, `POST /resume/reparse`, `POST /career-profile/generate`.

**Input:** Resume file reference.
**Output:** Structured extraction result, or a `RESUME_PARSE_FAILED` condition with a reason.

**Acceptance Criteria:** Never returns a skill or project not actually present in the source resume — a direct enforcement point for "never fake skills, never invent experience."

---

### `POST /internal/ai/evaluate-match`

**Purpose:** Compute a Match Score, confidence level, and explanation for a single Career Profile / job pair.
**Called by:** `GET /matches`, `GET /matches/{jobId}`, `POST /matches/evaluate`, `POST /matches/refresh`.

**Input:** Career Profile snapshot, job listing data.
**Output:** `match_score`, `confidence`, `explanation`, `strengths`, `weaknesses`.

**Acceptance Criteria:** Every output must populate `confidence` and `explanation` — an output missing either field must be treated as a failed evaluation (`MATCH_ENGINE_FAILED`), not a partial success.

---

### `POST /internal/ai/skill-gap`

**Purpose:** Aggregate missing-skill analysis across a user's matched job feed.
**Called by:** `GET /skill-gap`, `GET /skill-gap/{jobId}`, `POST /skill-gap/analyze`.

**Input:** Career Profile, aggregated Match Engine output across the feed.
**Output:** Ranked list of missing skills.

---

### `POST /internal/ai/opportunity-unlock`

**Purpose:** For each missing skill, compute the number of additional matched opportunities it would unlock, the estimated match increase, and a human-readable reason.
**Called by:** `GET /opportunity-unlock`, `GET /dashboard`.

**Output fields:** `skill`, `unlocks_count`, `estimated_match_increase`, `priority`, `reason` — the same five fields required at the public API layer (see [Skill Gap](#10-skill-gap)).

---

## 10. Skill Gap

### `GET /api/v1/skill-gap`

**Purpose:** Retrieve the user's aggregate Skill Gap Analysis across the current job feed.
**Auth Required:** Yes

**Success Response** `200 OK`
```json
{
  "success": true,
  "data": {
    "missing_skills": [
      { "skill": "Docker", "unlocks_count": 93, "estimated_match_increase": "18%", "priority": "high", "reason": "Appears in 63% of backend jobs matching your goals." }
    ]
  }
}
```

**Business Rules:** Every entry must include all five fields — `skill`, `unlocks_count`, `estimated_match_increase`, `priority`, `reason`. Skills are ordered by priority, not alphabetically.

**Error Responses:** `404 NOT_FOUND` if no Career Profile exists yet.

**Dependencies:** Match Engine, Career Profile.

---

### `GET /api/v1/skill-gap/{jobId}`

**Purpose:** Retrieve the skill gap specific to one job.
**Auth Required:** Yes

**Success Response** `200 OK`
```json
{ "success": true, "data": { "job_id": "job_789", "missing_skills": ["Docker"], "explanation": "This role lists Docker as a core requirement not currently reflected on your profile." } }
```

**Error Responses:** `404 JOB_NOT_FOUND`.

**Dependencies:** `GET /matches/{jobId}`.

---

### `POST /api/v1/skill-gap/analyze`

**Purpose:** Force a recomputation of Skill Gap Analysis.
**Auth Required:** Yes

**Success Response** `202 Accepted`
```json
{ "success": true, "data": { "status": "processing" } }
```

**Error Responses:** `404 NOT_FOUND` if no Career Profile exists.

**Dependencies:** Match Engine, Career Profile.

---

### `GET /api/v1/opportunity-unlock`

**Purpose:** Retrieve the Opportunity Unlock breakdown as a standalone resource.
**Auth Required:** Yes

> **v1.1 note:** This endpoint, combined with the existing skill-editing path in `PATCH /career-profile`, now fully covers what v1.0's separate Learning module (`GET /learning`, `POST /learning/progress`, `GET /learning/recommendations`) attempted to do. Marking a recommended skill as learned is a `PATCH /career-profile` call with `skills.add`; there is no separate Learning service.

**Success Response** `200 OK` — same array shape as the `missing_skills` field in `GET /skill-gap`.

**Acceptance Criteria:** Content identical to `GET /skill-gap`'s `missing_skills` field.

**Dependencies:** `GET /skill-gap`.

---

## 11. Applications

Application statuses: `Saved` → `Applied` → `Interview` → `Rejected` / `Offer`.

### `GET /api/v1/applications`

**Purpose:** Retrieve the user's full application pipeline.
**Auth Required:** Yes

**Query Parameters**

| Param | Type | Default | Description |
|---|---|---|---|
| `status` | string | — | Optional filter by status |
| `page` | integer | 1 | Pagination page |
| `page_size` | integer | 20 | Items per page |

**Success Response** `200 OK`
```json
{ "success": true, "data": { "items": [{ "application_id": "app_12", "job_id": "job_789", "status": "Applied", "updated_at": "2026-07-08T14:00:00Z" }], "page": 1, "page_size": 20, "total": 13 } }
```

**Dependencies:** `POST /jobs/save`.

---

### `POST /api/v1/applications`

**Purpose:** Create a tracked application directly.
**Auth Required:** Yes

**Request Body**
```json
{ "job_id": "job_789", "status": "Applied" }
```

**Success Response** `201 Created`
```json
{ "success": true, "data": { "application_id": "app_13", "job_id": "job_789", "status": "Applied" } }
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `JOB_NOT_FOUND` | Job does not exist |
| 409 | `VALIDATION_ERROR` | Application already exists for this job/user |

**Acceptance Criteria:** Never auto-triggered by JobPilot — only called as a direct result of explicit user action.

**Dependencies:** `GET /jobs/{id}`.

---

### `PATCH /api/v1/applications/{id}`

**Purpose:** Update a tracked application's status or notes.
**Auth Required:** Yes

**Request Body**
```json
{ "status": "Interview" }
```

**Business Rules:** Whether status transitions must follow strict sequence is unresolved — see [Open Questions](#18-open-questions). This spec assumes free-form status setting pending confirmation.

**Success Response** `200 OK` — returns updated application object.

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `APPLICATION_NOT_FOUND` | Application does not exist for this user |
| 422 | `VALIDATION_ERROR` | Invalid status value |

**Dependencies:** `GET /applications`, `GET /dashboard`.

---

### `DELETE /api/v1/applications/{id}`

**Purpose:** Remove a tracked application entirely.
**Auth Required:** Yes

**Success Response** `204 No Content`

**Error Responses:** `404 APPLICATION_NOT_FOUND`.

**Dependencies:** `GET /applications`.

---

### `GET /api/v1/applications/history`

**Purpose:** Retrieve a full audit trail of status changes.
**Auth Required:** Yes

**Query Parameters**

| Param | Type | Description |
|---|---|---|
| `application_id` | string | Optional — filter to a single application's history |

**Success Response** `200 OK`
```json
{ "success": true, "data": { "items": [{ "application_id": "app_12", "from_status": "Applied", "to_status": "Interview", "changed_at": "2026-07-08T14:00:00Z" }] } }
```

**Dependencies:** `PATCH /applications/{id}`, `PATCH /applications/status`.

---

### `PATCH /api/v1/applications/status`

**Purpose:** Bulk-update status for multiple applications in a single call.
**Auth Required:** Yes

**Request Body**
```json
{ "updates": [{ "application_id": "app_12", "status": "Interview" }, { "application_id": "app_13", "status": "Rejected" }] }
```

**Success Response** `200 OK`
```json
{ "success": true, "data": { "updated": 2, "failed": 0 } }
```

**Error Responses:** `422 VALIDATION_ERROR` for empty/malformed `updates`.

**Acceptance Criteria:** Partial success supported — one invalid `application_id` should not fail the entire request (**📌 Assumption**).

**Dependencies:** `PATCH /applications/{id}`.

---

## 12. Feedback

*(New in v1.1)*

### `POST /api/v1/feedback`

**Purpose:** Let a user flag that a specific recommendation (a match score, a skill gap entry, an opportunity unlock claim) was inaccurate or unhelpful — direct signal for improving Match Engine and Skill Gap accuracy over time.
**Auth Required:** Yes

**Request Body**
```json
{
  "target_type": "match",
  "target_id": "job_789",
  "reason": "wrong_skills",
  "comment": "string (optional)"
}
```

**Validation Rules**

| Field | Rule |
|---|---|
| `target_type` | Required, enum: `match` \| `skill_gap` \| `opportunity_unlock` |
| `target_id` | Required, must reference an existing resource of the given type |
| `reason` | Required, enum: `wrong_skills` \| `wrong_score` \| `not_relevant` \| `other` (**📌 Assumption — taxonomy not defined upstream**) |

**Business Rules**
- Feedback does not change the target resource in real time; it is recorded as a signal for future model/logic improvement, not an instant override.
- Consistent with the Trust Framework: feedback is a way for the system to be corrected, not a way for the user to force a specific score.

**Success Response** `201 Created`
```json
{ "success": true, "data": { "feedback_id": "fb_1", "received_at": "2026-07-09T09:10:00Z" } }
```

**Error Responses**

| Status | Code | Condition |
|---|---|---|
| 404 | `NOT_FOUND` | `target_id` does not reference an existing resource |
| 422 | `VALIDATION_ERROR` | Invalid `target_type` or `reason` |

**Acceptance Criteria:** Feedback is recorded and retrievable for internal review; submitting feedback never itself alters `GET /matches` or `GET /skill-gap` output in the same request cycle.

**Dependencies / Related Services:** Match Engine, Skill Gap Analysis (as downstream consumers of aggregated feedback, not real-time dependents).

---

## 13. Health

### `GET /api/v1/health`

**Purpose:** Liveness/readiness check for infrastructure monitoring.
**Auth Required:** No

**Success Response** `200 OK`
```json
{ "success": true, "data": { "status": "ok" } }
```

**Dependencies:** None.

---

### `GET /api/v1/version`

**Purpose:** Return the currently deployed API version.
**Auth Required:** No

**Success Response** `200 OK`
```json
{ "success": true, "data": { "version": "1.1.0", "environment": "production" } }
```

**Dependencies:** None.

---

## 14. API Summary Table

| Method | Endpoint | Auth | Purpose |
|---|---|---|---|
| POST | `/auth/register` | No | Create account |
| POST | `/auth/login` | No | Authenticate, issue tokens |
| POST | `/auth/logout` | Yes | Invalidate refresh token |
| POST | `/auth/refresh` | No* | Exchange refresh token for access token |
| GET | `/profile` | Yes | Get account profile |
| PATCH | `/profile` | Yes | Update account name/email |
| DELETE | `/profile` | Yes | Delete account |
| POST | `/resume/upload` | Yes | Upload resume |
| GET | `/resume` | Yes | Get resume metadata/status |
| DELETE | `/resume` | Yes | Delete resume file |
| POST | `/resume/reparse` | Yes | Re-run parsing on existing resume |
| GET | `/resume/history` | Yes | List past resume versions |
| POST | `/resume/version` | Yes | Archive current resume as a version |
| GET | `/career-profile` | Yes | Get full Career Profile |
| POST | `/career-profile/generate` | Yes | Generate/regenerate Career Profile |
| PATCH | `/career-profile` | Yes | Update skills/projects/experience/preferences (consolidated) |
| GET | `/career-profile/summary` | Yes | Condensed profile for Dashboard |
| GET | `/career-profile/readiness` | Yes | Profile readiness/confidence input |
| GET | `/dashboard` | Yes | Cached consolidated dashboard payload |
| POST | `/dashboard/refresh` | Yes | Recompute full dashboard pipeline |
| GET | `/jobs` | Yes | List job feed |
| GET | `/jobs/{id}` | Yes | Get single job |
| POST | `/jobs/search` | Yes | Full-text job search |
| POST | `/jobs/filter` | Yes | Structured job filtering |
| POST | `/jobs/manual-url` | Yes | Submit job via manual URL |
| GET | `/jobs/saved` | Yes | List saved jobs |
| POST | `/jobs/save` | Yes | Save a job |
| DELETE | `/jobs/save/{id}` | Yes | Unsave a job |
| POST | `/connectors/{source}/sync` | Yes (admin/service) | Trigger a connector sync |
| GET | `/connectors/status` | Yes | Connector health/status |
| GET | `/matches` | Yes | List match scores |
| GET | `/matches/{jobId}` | Yes | Get single match score |
| POST | `/matches/evaluate` | Yes | Force-evaluate a specific job |
| POST | `/matches/refresh` | Yes | Re-score full feed |
| POST | `/internal/ai/extract-resume` | Internal | Resume → structured data |
| POST | `/internal/ai/evaluate-match` | Internal | Compute a single match score |
| POST | `/internal/ai/skill-gap` | Internal | Compute aggregate skill gap |
| POST | `/internal/ai/opportunity-unlock` | Internal | Compute opportunity unlock detail |
| GET | `/skill-gap` | Yes | Aggregate skill gap analysis |
| GET | `/skill-gap/{jobId}` | Yes | Per-job skill gap |
| POST | `/skill-gap/analyze` | Yes | Force skill gap recomputation |
| GET | `/opportunity-unlock` | Yes | Standalone opportunity unlock view |
| GET | `/applications` | Yes | List tracked applications |
| POST | `/applications` | Yes | Create tracked application |
| PATCH | `/applications/{id}` | Yes | Update application status/notes |
| DELETE | `/applications/{id}` | Yes | Remove tracked application |
| GET | `/applications/history` | Yes | Application status audit trail |
| PATCH | `/applications/status` | Yes | Bulk status update |
| POST | `/feedback` | Yes | Flag an inaccurate recommendation |
| GET | `/health` | No | Liveness/readiness check |
| GET | `/version` | No | Deployed version info |

\* Authenticated via a credential in the request body (refresh token) rather than a bearer access token.

---

## 15. Authentication Matrix

| Module | Requires Access Token | Requires Ownership Check | Notes |
|---|---|---|---|
| Authentication | No (register/login) | N/A | `logout` requires an access token |
| User Profile | Yes | Yes | Account identity only |
| Resume | Yes | Yes | Strictly private to owner |
| Career Profile | Yes | Yes | Derived from owner's resume/edits only |
| Dashboard | Yes | Yes | Fully user-scoped, cached aggregate view |
| Jobs | Yes | No (shared catalog) | Ownership applies only to saved/tracked state |
| Connector APIs | Yes (admin/service-level) | N/A | Not user-scoped — operates on the shared job catalog |
| Match Engine | Yes | Yes | Computed per user/job pair |
| Internal AI Endpoints | Internal service-to-service only | N/A | Never exposed to the frontend client |
| Skill Gap | Yes | Yes | Computed against the owner's Career Profile |
| Applications | Yes | Yes | Strictly scoped to owner |
| Feedback | Yes | Yes | Submitted by and attributed to the owner |
| Health / Version | No | N/A | Infrastructure-level, unauthenticated |

---

## 16. Endpoint Dependency Diagram

```mermaid
flowchart TD
    Auth[Authentication] --> Profile[User Profile]
    Profile --> Resume[Resume]
    Resume --> AIExtract[Internal: extract-resume]
    AIExtract --> CP[Career Profile]
    Connectors[Connector APIs] --> JD[Jobs / Job Discovery]
    CP --> JD
    CP --> ME[Match Engine]
    JD --> ME
    ME --> AIEval[Internal: evaluate-match]
    ME --> SG[Skill Gap / Opportunity Unlock]
    SG --> AISkill[Internal: skill-gap + opportunity-unlock]
    ME --> APP[Applications]
    JD --> APP
    APP --> FB[Feedback]
    ME --> FB
    CP --> Dash[Dashboard]
    JD --> Dash
    ME --> Dash
    SG --> Dash
    APP --> Dash
    Dash --> Refresh[Dashboard Refresh]
```

This mirrors the Core Product Loop in `docs/14_ProductLoop.md`: Career Profile feeds Job Discovery and the Match Engine; the Match Engine feeds Skill Gap Analysis and Applications; Feedback closes the loop back into Match Engine and Skill Gap quality; and the Dashboard sits on top as the cached aggregate read surface, recomputed via `POST /dashboard/refresh`.

---

## 17. Future APIs

The following are **not** part of MVP scope. No endpoints below should be built against this spec until a corresponding PRD update exists.

| Future Module | Anticipated Endpoints (illustrative only) | Notes |
|---|---|---|
| **Password Recovery** | `POST /auth/forgot-password`, `POST /auth/reset-password` | Deferred from v1.0 — not required to ship the MVP loop |
| **Notifications** | `GET /notifications`, `PATCH /notifications/read`, `DELETE /notifications` | PRD Section 15 defines notification principles but does not commit a full module to MVP build |
| **Career Memory** | `GET /career-memory` | The underlying layer Career DNA depends on — accumulates resume history, projects, applications, corrections, and learning signal over time, distinct from the point-in-time Career Profile. Not modeled anywhere in v1.0; added here as the necessary precursor to Career DNA. |
| **Career DNA** | `GET /career-dna`, `POST /career-dna/sync` | Continuous learning representation built on top of Career Memory. |
| **Interview Intelligence** | `GET /interview-prep/{jobId}`, `POST /interview-prep/feedback` | |
| **Recruiter Discovery** | `GET /recruiters/{companyId}`, `POST /recruiters/contact-draft` | |
| **Market Intelligence** | `GET /market/salary-benchmarks`, `GET /market/trends` | |
| **Webhooks** | Events such as `job.found`, `resume.changed`, `application.updated`, `dashboard.refreshed` | Would replace client polling of `POST /dashboard/refresh` results with push-based events once volume justifies it. |

---

## 18. Open Questions

1. **Does `POST /auth/register` auto-issue tokens**, or does it require a separate `POST /auth/login` call afterward?
2. **What is the exact JWT access/refresh token lifetime and rotation policy?**
3. **What is the finalized resume file size limit and supported format list?** This spec assumes 5MB and `.pdf`/`.docx`.
4. **What is the merge behavior between `POST /resume/reparse` and existing manual corrections** made via `PATCH /career-profile`? Preserved, or overwritten?
5. **Does deleting a resume (`DELETE /resume`) also delete the derived Career Profile**, or does it persist independently once generated?
6. **Are Application status transitions enforced in strict sequence**, or can any status be set at any time? (Also open in the PRD itself.)
7. **Is `POST /matches/evaluate` synchronous or asynchronous?**
8. **What are the exact rate-limit thresholds** for sensitive endpoints (`/auth/login`)?
9. **What is the API version deprecation window** once `/api/v2/` is introduced?
10. **Does `PATCH /applications/status` (bulk update) support partial success**, or does one invalid `application_id` fail the whole batch?
11. **What is the permission model for Connector API calls** (`POST /connectors/{source}/sync`)? Assumed admin/service-level in this spec, but not yet formally defined — is this exposed to any user-facing "refresh my jobs" action, or purely internal/scheduled?
12. **What is the polling/notification mechanism for `POST /dashboard/refresh` completion** before Webhooks (Future APIs) exist? Client polling of `GET /dashboard`'s `generated_at` field is assumed as the interim approach.
13. **What is the reason-code taxonomy for `POST /feedback`?** This spec proposes `wrong_skills` / `wrong_score` / `not_relevant` / `other` as a starting point, pending product confirmation.
14. **How does aggregated feedback actually feed back into Match Engine / Skill Gap logic?** This spec intentionally does not define that mechanism, since it's a model/logic concern rather than an API contract concern — flagged here so it isn't lost.

---

*End of API Specification — v1.1, frozen for initial implementation.*