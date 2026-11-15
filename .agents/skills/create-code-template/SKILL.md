---
name: create-code-template
description: >-
  Use this skill when generating production-ready code boilerplates, starter projects,
  and integration templates in the 12-code-templates directory.
---

# Skill: Create Code Template

## Purpose

To create a reusable, immediately runnable code template along with a guiding markdown document in the `12-code-templates/` directory.

## When to Use

- When boilerplate code is required for a specific technology or technology stack.
- When creating a starter project template for immediate use.

## Execution Steps

### Step 1: Define Scope
- Identify the core technologies/stack: Spring Boot, React, Docker, Python, etc.
- Determine the objective: CRUD operations, Authentication, Caching, Integration, etc.
- Review existing templates to avoid duplication.

### Step 2: Create Directory Structure

```text
12-code-templates/[category]/[template-name]/
├── README.md                 <- Detailed instructions
├── src/                      <- Source code
├── pom.xml / package.json    <- Build configuration
├── Dockerfile                <- Docker build instructions
├── docker-compose.yml        <- Docker Compose setup
├── .env.example              <- Environment variables template
└── Makefile                  <- Common command shortcuts
```

### Step 3: Write README.md

```markdown
# [Template Name]

> [Brief description - what problem this template solves]

## Technology Stack
- [Technology 1] - [Role/Purpose]
- [Technology 2] - [Role/Purpose]

## Prerequisites
- Runtime & build tools required (e.g. Java 17+, Node 20+, Docker)

## Quick Start

### Using Docker
```bash
cp .env.example .env
docker-compose up -d
```

### Local Execution
```bash
[Command to run locally]
```

## Project Structure
```text
[Directory tree with explanations]
```

## Customization Guide
- [Step 1: Configuration updates]
- [Step 2: Adding entities/endpoints]

## Production Notes
> [!WARNING]
> Ensure the following configurations are updated before deploying to production:
- Security, rate limits, connection pools.

## Related Topics
- [Knowledge Document](../../03-technologies/...)
```

### Step 4: Implement Code
- The code must be **immediately runnable** after cloning and initial setup.
- Adhere strictly to the conventions outlined in `rules/code-quality.md`.
- Include comments to explain complex logic.
- Implement comprehensive error handling and logging.
- Provide sample or seed data if applicable.

### Step 5: Testing
- Execute build or docker commands (`docker-compose up -d` or build script).
- Verify initialization without errors.
- Document the test results in the README.
