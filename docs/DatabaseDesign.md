# Database Design

**Version:** 1.0  
**Status:** Draft  
**Product:** JobPilot

---

# Purpose

This document defines the database schema for JobPilot.

It explains:

- Entities
- Relationships
- Primary keys
- Foreign keys
- Constraints
- Indexing strategy
- Future extensibility

The goal is to ensure a normalized, scalable, and maintainable data model.

---

# Database Philosophy

JobPilot stores **facts**, not AI opinions.

The database should contain:

- user information
- structured resume data
- career profile
- jobs
- applications
- skills
- match results

AI-generated recommendations should always be reproducible from stored data.

---

# Database Technology

Current

- PostgreSQL

ORM

- SQLAlchemy

Migration Tool

- Alembic

---

# Entity Relationship Overview

```text
User
 │
 ├── Resume
 │      │
 │      └── CareerProfile
 │                │
 │                ├── UserSkill
 │                ├── UserProject
 │                ├── Preferences
 │
 ├── MatchResult
 │        │
 │        └── Job
 │
 ├── Application
 │        │
 │        └── Job
 │
 └── LearningHistory
```

---

# Core Tables

---

## Users

Purpose

Stores authentication and basic profile information.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| full_name | TEXT |
| email | TEXT |
| password_hash | TEXT |
| created_at | TIMESTAMP |
| updated_at | TIMESTAMP |

Relationships

```
User

↓

Resume

Career Profile

Applications
```

---

## Resume

Purpose

Stores uploaded resume metadata.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| user_id | UUID |
| filename | TEXT |
| version | INTEGER |
| upload_date | TIMESTAMP |
| parsed | BOOLEAN |

Notes

Actual PDF files are stored separately.

Database stores only metadata.

---

## CareerProfile

Purpose

Structured representation of the user.

Generated after resume parsing.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| user_id | UUID |
| summary | TEXT |
| experience_years | INTEGER |
| github | TEXT |
| linkedin | TEXT |
| portfolio | TEXT |
| updated_at | TIMESTAMP |

Future

Will evolve into Career DNA.

---

## UserSkill

Purpose

Stores verified user skills.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| profile_id | UUID |
| skill_name | TEXT |
| confidence | FLOAT |
| source | TEXT |

Example

```
Python

Confidence: 0.92

Source:

Resume
```

---

## UserProject

Purpose

Stores structured project information.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| profile_id | UUID |
| title | TEXT |
| description | TEXT |
| github_url | TEXT |
| technologies | TEXT[] |

---

## Preferences

Purpose

Stores user job preferences.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| profile_id | UUID |
| preferred_roles | TEXT[] |
| preferred_locations | TEXT[] |
| remote_only | BOOLEAN |
| minimum_salary | INTEGER |

---

# Job Tables

---

## Job

Purpose

Stores normalized job postings.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| source | TEXT |
| company | TEXT |
| title | TEXT |
| description | TEXT |
| location | TEXT |
| salary | TEXT |
| url | TEXT |
| posted_at | TIMESTAMP |

---

## JobSkill

Purpose

Stores extracted skills required by a job.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| job_id | UUID |
| skill | TEXT |
| importance | FLOAT |

Example

```
FastAPI

Importance

0.92
```

---

# Matching Tables

---

## MatchResult

Purpose

Stores analysis between one Career Profile and one Job.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| profile_id | UUID |
| job_id | UUID |
| score | FLOAT |
| confidence | FLOAT |
| explanation | TEXT |
| created_at | TIMESTAMP |

Important

MatchResult is generated.

Never manually edited.

---

## SkillGap

Purpose

Stores missing skills.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| match_result_id | UUID |
| skill | TEXT |
| importance | FLOAT |

Example

```
Docker

Importance

High
```

---

## OpportunityUnlock

Purpose

Shows impact of learning one skill.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| profile_id | UUID |
| skill | TEXT |
| additional_matches | INTEGER |

Example

```
Learn Docker

↓

+74 more jobs
```

---

# Application Tables

---

## Application

Purpose

Tracks every application.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| user_id | UUID |
| job_id | UUID |
| status | TEXT |
| applied_at | TIMESTAMP |
| notes | TEXT |

Status

- Saved
- Applied
- Interview
- Rejected
- Offer
- Archived

---

## ApplicationHistory

Purpose

Maintains status changes.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| application_id | UUID |
| old_status | TEXT |
| new_status | TEXT |
| changed_at | TIMESTAMP |

Example

```
Applied

↓

Interview

↓

Rejected
```

---

# Learning Tables

---

## LearningHistory

Purpose

Tracks completed learning goals.

Fields

| Field | Type |
|--------|------|
| id | UUID |
| profile_id | UUID |
| topic | TEXT |
| completed | BOOLEAN |
| completed_at | TIMESTAMP |

Future

Feeds Career DNA.

---

# Relationships

```
User

↓

Resume

↓

CareerProfile

↓

Skills

Projects

Preferences

↓

MatchResult

↓

SkillGap

↓

OpportunityUnlock
```

Applications connect Users with Jobs independently.

---

# Indexing Strategy

Frequently queried fields should be indexed.

Examples

```
email

job title

company

location

match score

application status
```

Composite indexes

```
(company, title)

(profile_id, score)

(user_id, status)
```

---

# Constraints

Examples

User email

Unique

Resume version

Must be positive

Match Score

0–100

Confidence

0–1

Application Status

Enum

---

# Data Integrity

The system should:

- Never delete user data silently.
- Prefer soft deletes.
- Preserve application history.
- Preserve resume versions.
- Timestamp all important events.

---

# Future Tables

Future versions may introduce:

- CareerDNA
- CompanyResearch
- HRContact
- ColdEmail
- InterviewSession
- InterviewQuestion
- MarketTrend
- SalaryBenchmark
- Notification
- ActivityLog

The current schema is designed to support these additions without major redesign.

---

# Design Principles

The database should remain:

- normalized
- scalable
- modular
- explainable
- migration-friendly

Every table should represent a single responsibility.

Business logic belongs in the backend, not in SQL.

---

# Guiding Principle

The database is the source of truth.

AI may generate insights, but every recommendation must be traceable back to structured, verifiable data stored in the database.