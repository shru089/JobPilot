# Technical Specification

**Version:** 1.0  
**Status:** Draft  
**Product:** JobPilot

---

# Purpose

This document defines the technical architecture, technology choices, engineering standards, and development guidelines for JobPilot.

Unlike the Product Requirements Document (PRD), which defines **what** should be built, this document explains **how** the engineering team intends to build it and **why** specific technologies have been selected.

This document serves as the primary engineering reference for all contributors.

---

# Engineering Principles

Every technical decision should align with the following principles:

- Simplicity before complexity
- Modular architecture over tightly coupled systems
- Local-first whenever practical
- Explainability over automation
- Security by default
- Scalability without premature optimization
- Developer experience matters
- Replaceable components over vendor lock-in

---

# Technology Stack

| Layer | Technology | Reason |
|---------|------------|--------|
| Frontend | Next.js 15 | Server Components, App Router, SEO, modern React ecosystem |
| UI | React | Component-based architecture |
| Styling | Tailwind CSS | Fast development and maintainable design system |
| Backend | FastAPI | High performance, async support, automatic OpenAPI docs |
| Language | Python | Excellent AI ecosystem and backend productivity |
| ORM | SQLAlchemy | Mature ORM with strong PostgreSQL support |
| Database | PostgreSQL | Relational data integrity and complex querying |
| Migrations | Alembic | Version-controlled database schema |
| Authentication | JWT | Stateless authentication |
| Containerization | Docker | Consistent development and deployment |
| Job Automation | Playwright | Reliable browser automation for modern websites |
| AI Integration | LLM APIs / Local Models | Resume analysis and intelligent recommendations |
| Version Control | Git + GitHub | Collaboration and code management |

---

# Frontend

## Framework

Next.js

### Why?

- App Router
- React Server Components
- Excellent TypeScript support
- Built-in optimization
- API integration
- Long-term ecosystem support

---

## Styling

Tailwind CSS

Reason

- Utility-first
- Faster UI development
- Consistent spacing
- Responsive by default
- Easy component reuse

---

## State Management

Current

React Context

Future

Zustand (if application complexity increases)

Avoid Redux until genuinely necessary.

---

# Backend

Framework

FastAPI

Why FastAPI?

- Extremely fast
- Async support
- Automatic API documentation
- Type hints
- Excellent Python ecosystem
- Easy testing
- Strong community adoption

FastAPI acts as the central orchestration layer.

---

# Database

Database

PostgreSQL

Reason

JobPilot stores highly relational data.

Examples

- Users
- Jobs
- Applications
- Skills
- Preferences
- Match Results

PostgreSQL provides:

- ACID compliance
- Advanced indexing
- JSON support
- Full-text search
- Reliability

---

# ORM

SQLAlchemy

Purpose

Provides a Python abstraction over SQL while allowing advanced queries when required.

Benefits

- Database portability
- Type safety
- Relationship management
- Cleaner code
- Easier testing

---

# Why SQLAlchemy + PostgreSQL?

PostgreSQL is the database engine.

SQLAlchemy is the application layer used to communicate with the database.

They are not competitors.

Relationship

```
Application

↓

SQLAlchemy

↓

PostgreSQL
```

---

# Authentication

Method

JWT Authentication

Future

OAuth

GitHub Login

Google Login

Microsoft Login

Passwords should always be securely hashed.

---

# AI Layer

Responsibilities

- Resume Analysis
- Skill Extraction
- Match Evaluation
- Skill Gap Analysis
- Opportunity Recommendations

Important Principle

The AI layer produces recommendations.

The backend validates business rules.

AI never directly modifies stored data.

---

# Automation Layer

Technology

Playwright

Purpose

Browser automation for supported job platforms.

Responsibilities

- Job discovery
- Page interaction
- Controlled application assistance

Automation should never perform irreversible actions without explicit user approval.

---

# Deployment Strategy

Development

Docker Compose

Production

Backend

Railway (initial)

Frontend

Vercel

Database

Managed PostgreSQL

Future deployments should remain cloud-agnostic where possible.

---

# Project Structure

```
jobpilot/

backend/

frontend/

automation/

database/

docs/

diagrams/

scripts/

tests/
```

---

# Coding Standards

General

- Clear naming
- Small functions
- Single responsibility
- Type hints
- Meaningful comments

Python

- PEP8
- Black
- Ruff
- Pytest

Frontend

- TypeScript
- ESLint
- Prettier

---

# API Standards

- RESTful endpoints
- JSON responses
- Versioned APIs
- Consistent error format
- JWT authentication
- Input validation

---

# Logging

Development

Readable logs

Production

Structured logging

Never log:

- Passwords
- Tokens
- Sensitive personal information

---

# Error Handling

Errors should be:

- Consistent
- Actionable
- Human-readable
- Traceable

Every API response should follow the same structure.

---

# Security

Principles

- HTTPS only
- JWT authentication
- Password hashing
- Input validation
- Rate limiting
- CSRF protection where applicable
- SQL injection prevention
- Secure secret management

---

# Performance Goals

Dashboard

< 2 seconds

Resume Parsing

< 10 seconds

Job Discovery

Progressive loading

Search

< 500ms (cached)

API Response

< 300ms (excluding AI processing)

---

# Testing Strategy

Unit Tests

Backend services

Integration Tests

API endpoints

End-to-End Tests

Critical user journeys

Automation Tests

Connector validation

---

# Scalability

Designed to support

- New job connectors
- Additional AI models
- Multiple resume versions
- Career DNA
- Interview Intelligence
- Company Research

Modules should be independently replaceable.

---

# Future Technologies

Potential future additions

- Redis
- Celery
- Qdrant
- Ollama
- Kafka
- LangGraph
- Kubernetes

These technologies should only be introduced when justified by product needs.

---

# Technical Decision Philosophy

Every technology choice should answer:

- Why was this selected?
- What problem does it solve?
- Can it be replaced?
- Does it simplify development?
- Does it improve maintainability?

Technology should serve the product.

The product should never be redesigned to justify a technology.

---

# Guiding Principle

JobPilot should remain understandable, maintainable, and extensible.

The architecture should allow contributors to quickly understand the system, make changes confidently, and build new features without introducing unnecessary complexity.

Engineering decisions should prioritize clarity and long-term sustainability over trend-driven choices.