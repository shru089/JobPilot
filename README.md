# JobPilot

Career intelligence for technical students and early-career software engineers.

JobPilot is an AI-assisted platform designed to answer a harder question than "what jobs exist?":

> Which jobs fit me, why do they fit, and what should I improve next?

Instead of optimizing for application volume, JobPilot is being designed to help users make better career decisions with explainable recommendations, skill-gap visibility, and a connected job-search workflow.

## Current Status

JobPilot is in active early development.

This repository is currently documentation-first:

- Product and technical planning documents are in place
- Core implementation folders exist for `frontend`, `backend`, `automation`, and `database`
- The main product code has not been built out yet

That means this README describes the intended MVP and the current contributor workflow, not a fully shipped application.

## What JobPilot Is Meant To Do

The MVP is scoped around a simple loop:

1. Upload a resume
2. Build a structured Career Profile
3. Discover relevant jobs
4. Score job fit with explanations
5. Identify missing skills
6. Track applications
7. Improve over time

Planned MVP capabilities include:

- Resume upload and parsing
- Career Profile creation and editing
- Multi-source job discovery
- Match Score and Confidence Score
- Skill Gap Analysis
- Opportunity Unlock recommendations
- Dashboard summary
- Application tracking

## Product Principles

JobPilot is being built around a few non-negotiables:

- Explain recommendations instead of presenting black-box scores
- Optimize for decision quality, not spam applications
- Keep the user in control of irreversible actions
- Prefer modular architecture over tightly coupled systems
- Be honest about uncertainty

## Planned Stack

The current technical direction documented in the repo is:

- Frontend: Next.js 15, React, Tailwind CSS
- Backend: FastAPI, Python
- Database: PostgreSQL, SQLAlchemy, Alembic
- Automation: Playwright
- AI layer: LLM-powered analysis and recommendation services
- Dev environment: Docker Compose

See [docs/TechSpec.md](docs/TechSpec.md) and [docs/Architecture.md](docs/Architecture.md) for the detailed rationale.

## Repository Structure

```text
AI_JobPilot/
|-- frontend/      Next.js application
|-- backend/       FastAPI application
|-- automation/    Playwright-based job connectors
|-- database/      Schema and migrations
|-- docs/          Product, architecture, API, and planning docs
|-- assets/        Supporting assets
|-- diagrams/      Architecture and flow diagrams
`-- README.md
```

At the moment, the implementation directories are mostly placeholders while the system is being defined through the docs.

## Documentation Map

If you are new to the project, these are the most useful documents to read in order:

1. [docs/Vision.md](docs/Vision.md)
2. [docs/ProblemStatement.md](docs/ProblemStatement.md)
3. [docs/FounderContext.md](docs/FounderContext.md)
4. [docs/PRD.md](docs/PRD.md)
5. [docs/ProductLoop.md](docs/ProductLoop.md)
6. [docs/Features.md](docs/Features.md)
7. [docs/Architecture.md](docs/Architecture.md)
8. [docs/TechSpec.md](docs/TechSpec.md)
9. [docs/API_Spec.md](docs/API_Spec.md)
10. [docs/DatabaseDesign.md](docs/DatabaseDesign.md)
11. [docs/Roadmap.md](docs/Roadmap.md)
12. [docs/Decision.md](docs/Decision.md)
13. [docs/FAQ.md](docs/FAQ.md)

Additional supporting docs:

- [docs/ProductPrinciples.md](docs/ProductPrinciples.md)
- [docs/ProductPersonality.md](docs/ProductPersonality.md)
- [docs/InformationArchitecture.md](docs/InformationArchitecture.md)
- [docs/UserPersonas.md](docs/UserPersonas.md)
- [docs/UserJourney.md](docs/UserJourney.md)
- [docs/DesignPrinciples.md](docs/DesignPrinciples.md)
- [docs/SuccessCriteria.md](docs/SuccessCriteria.md)

## Development Process

Because the codebase is still being formed, the project currently follows a docs-first development process.

### 1. Define the problem

Start with the product intent and constraints:

- Vision
- Problem statement
- Founder context
- Product principles

### 2. Lock the product scope

Before building a feature, confirm it is defined in:

- [docs/PRD.md](docs/PRD.md)
- [docs/Features.md](docs/Features.md)
- [docs/ProductLoop.md](docs/ProductLoop.md)

If a requirement is unclear, the expected move is to clarify the docs first instead of guessing in code.

### 3. Design the implementation

Use the engineering docs to decide how the feature should be built:

- [docs/Architecture.md](docs/Architecture.md)
- [docs/TechSpec.md](docs/TechSpec.md)
- [docs/API_Spec.md](docs/API_Spec.md)
- [docs/DatabaseDesign.md](docs/DatabaseDesign.md)

### 4. Record important decisions

If a feature requires a meaningful product or engineering tradeoff, capture it in:

- [docs/Decision.md](docs/Decision.md)

This helps future contributors understand why a path was chosen.

### 5. Implement in small slices

When code work begins, contributors should prefer:

- One module or concern per change
- Small, reviewable pull requests
- Clear references back to the relevant product or technical doc

Suggested build order:

1. Project setup and local environment
2. Database and core backend models
3. Authentication and resume upload flow
4. Career Profile generation and editing
5. Job discovery connectors
6. Match engine and explanations
7. Dashboard experience
8. Application tracker

### 6. Keep docs and code aligned

If implementation changes behavior, assumptions, naming, or scope, update the relevant document in the same change whenever possible.

In this repo, docs are part of the product, not project decoration.

## Contributing

Useful ways to contribute right now:

- Fix naming, clarity, and consistency issues across docs
- Tighten API, architecture, or database definitions
- Add implementation scaffolding for planned modules
- Build one clearly scoped MVP slice from the documented plan

Before making a large change:

1. Read the relevant docs first
2. Confirm the feature belongs in MVP scope
3. Document any major new decision
4. Keep the change focused

## Roadmap Direction

The high-level roadmap currently moves through these stages:

1. Foundation
2. Career Intelligence
3. Application Intelligence
4. Interview Intelligence
5. Career Intelligence Platform
6. Professional Growth
7. Productivity and Automation
8. AI Career Operating System

See [docs/Roadmap.md](docs/Roadmap.md) for the full milestone breakdown.

## License

This project is licensed under the MIT License.

## Contact

- GitHub: https://github.com/shru089
- Repository: https://github.com/shru089/JobPilot
- LinkedIn: https://www.linkedin.com/in/shrishti-singh-455566348/
- Email: shrishtis089@gmail.com
