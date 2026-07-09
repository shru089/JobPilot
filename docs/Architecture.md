# Architecture

**Version:** 1.0  
**Status:** Draft  
**Product:** JobPilot

---

# Purpose

This document defines the high-level software architecture of JobPilot.

It explains:

- System components
- Responsibilities of each module
- Data flow
- Communication between services
- External integrations
- Future scalability

The goal is to ensure every contributor understands the system before implementation begins.

---

# Architecture Principles

JobPilot follows a modular architecture based on the following principles:

- Modular over monolithic
- Local-first whenever possible
- Explainable AI over black-box decisions
- User approval before irreversible actions
- Independent connectors for external platforms
- Components should be replaceable with minimal impact

---

# High-Level Architecture

```text
                        +----------------------+
                        |      Frontend        |
                        |      (Next.js)       |
                        +----------+-----------+
                                   |
                                   | REST API
                                   |
                        +----------v-----------+
                        |      FastAPI API     |
                        |   Authentication     |
                        | Business Logic Layer |
                        +----------+-----------+
                                   |
        --------------------------------------------------------
        |             |             |             |             |
        |             |             |             |             |
+-------v-----+ +------v------+ +----v-----+ +----v-----+ +-----v------+
| Resume      | | Job         | | Match    | | Career   | | Application|
| Service     | | Service     | | Engine   | | Service  | | Tracker    |
+-------------+ +-------------+ +----------+ +----------+ +------------+
        |              |             |             |             |
        ----------------------------------------------------------
                                   |
                         +---------v----------+
                         | PostgreSQL Database|
                         +---------+----------+
                                   |
                    -------------------------------
                    |             |               |
          +---------v--+  +-------v------+  +-----v------+
          | Playwright |  | AI Services  |  | File Store |
          | Connectors |  | (LLMs)       |  | Resumes    |
          +------------+  +--------------+  +------------+
```

---

# System Components

## Frontend

Technology

- Next.js
- React
- Tailwind CSS

Responsibilities

- Authentication
- Dashboard
- Job browsing
- Resume upload
- Career Profile
- Application tracking
- User interactions

The frontend should contain minimal business logic.

---

## Backend

Technology

- FastAPI

Responsibilities

- Authentication
- Business logic
- API layer
- Validation
- AI orchestration
- Match scoring
- Resume parsing
- Job aggregation
- Application tracking

The backend acts as the central coordinator of the system.

---

## Database

Technology

- PostgreSQL

Responsibilities

Store:

- Users
- Career Profiles
- Jobs
- Applications
- Match Results
- Skills
- Preferences
- Learning History

The database is the source of truth for all structured data.

---

## AI Layer

Responsibilities

- Resume analysis
- Skill extraction
- Job matching
- Skill gap analysis
- Opportunity recommendations
- Career profile enrichment

Important Principle

AI should generate recommendations.

The backend remains responsible for enforcing business rules and storing data.

---

## Job Connectors

Purpose

Retrieve opportunities from multiple platforms.

Supported Sources

- LinkedIn
- Wellfound
- Internshala
- Company Career Pages
- Manual Job URL

Each connector should be independent.

Adding or removing one connector should not affect others.

---

## Resume Service

Responsibilities

- Upload resume
- Parse PDF
- Extract structured information
- Generate Career Profile

Future

Support multiple resume versions.

---

## Match Engine

This is the core intelligence module.

Inputs

- Career Profile
- Job Description
- Preferences

Outputs

- Match Score
- Confidence Score
- Strengths
- Missing Skills
- Recommendation

Every output must include an explanation.

---

## Career Service

Responsibilities

Maintain user's evolving profile.

Stores

- Skills
- Projects
- Preferences
- Learning Progress
- Career Snapshot

Future

This evolves into Career DNA.

---

## Application Tracker

Responsibilities

Track:

- Saved
- Applied
- Interview
- Rejected
- Offer
- Archived

Future

Email synchronization.

Calendar integration.

---

# External Integrations

Current

- LinkedIn (Job Discovery)
- Wellfound
- Internshala
- Company Career Pages

Future

- Gmail
- Google Calendar
- Google Sheets
- GitHub
- LinkedIn Profile Import

---

# Data Flow

## Resume Upload

```text
User Uploads Resume

↓

Resume Service

↓

Resume Parser

↓

Career Profile

↓

Database

↓

Dashboard Updates
```

---

## Job Discovery

```text
User Opens Jobs

↓

Job Service

↓

Connector Layer

↓

Collect Jobs

↓

Normalize Data

↓

Database Cache

↓

Frontend
```

---

## Match Analysis

```text
Career Profile

+

Job Description

↓

Match Engine

↓

AI Analysis

↓

Business Validation

↓

Match Result

↓

Dashboard
```

---

## Application Tracking

```text
User Clicks Apply

↓

Application Tracker

↓

Store Status

↓

Dashboard Updates

↓

Future Analytics
```

---

# Module Dependencies

```text
Frontend

↓

Backend

↓

Resume Service

↓

Career Profile

↓

Match Engine

↓

Application Tracker
```

Services should communicate through APIs rather than direct coupling.

---

# Local-First Philosophy

JobPilot prioritizes local processing whenever practical.

Benefits

- Faster response
- Better privacy
- Reduced cloud costs
- Offline-friendly architecture

Only AI inference and external job discovery require network access.

---

# Error Handling Strategy

Every module should return standardized responses.

Example

```json
{
  "success": false,
  "error": {
    "code": "RESUME_PARSE_FAILED",
    "message": "Unable to parse uploaded resume."
  }
}
```

Errors should be descriptive enough for debugging but safe for end users.

---

# Scalability Strategy

JobPilot is designed to scale horizontally.

Examples

Instead of

```
JobService
```

Prefer

```
LinkedIn Connector

Wellfound Connector

Internshala Connector

Company Connector
```

Each connector can evolve independently.

Future AI modules should also be replaceable without changing core business logic.

---

# Security Considerations

- Password hashing
- JWT Authentication
- Input validation
- File type validation
- Rate limiting
- Secure secret management
- HTTPS only
- Least-privilege access

---

# Future Architecture

Future versions may introduce:

- Career DNA Engine
- Interview Intelligence
- Recruiter Discovery
- Market Intelligence
- Recommendation Engine
- Notification Service
- Background Workers
- Event Queue
- Analytics Service

These services should integrate without requiring major architectural changes.

---

# Architectural Goals

The architecture should be:

- Modular
- Explainable
- Maintainable
- Testable
- Scalable
- Privacy-conscious

Every module should have a single responsibility.

Complexity should emerge through composition rather than tightly coupled components.

---

# Guiding Principle

JobPilot should be easy to understand, easy to extend, and difficult to break.

Every architectural decision should prioritize clarity, modularity, and long-term maintainability over short-term convenience.