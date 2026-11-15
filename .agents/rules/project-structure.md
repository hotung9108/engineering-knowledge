# Project Structure Rules

## Main Directory Structure

```
engineering-knowledge/
├── .agents/                      <- Agent configuration
├── README.md                     <- Project overview
├── 01-fundamentals/              <- Computer Science fundamentals (prerequisites for all)
├── 02-concepts/                  <- Architectural concepts and patterns
├── 03-technologies/              <- Deep dives into specific technologies
├── 04-frontend-engineering/      <- Frontend Engineering learning path
├── 05-backend-engineering/       <- Backend Engineering learning path
├── 06-data-engineering/          <- Data Engineering learning path
├── 07-devops-engineering/        <- DevOps Engineering learning path
├── 08-cloud-engineering/         <- Cloud Engineering learning path
├── 09-ai-engineering/            <- AI Engineering learning path
├── 10-system-design/             <- System design case studies
├── 11-projects/                  <- Hands-on integration projects
└── 12-code-templates/            <- Runnable boilerplate code with markdown guides
```

## Naming Conventions

### Directories
- Use **kebab-case**: `spring-boot`, `message-queue`, `clean-architecture`.
- Prefix with sequential numbers when ordering is required: `01-fundamentals`, `02-concepts`.
- Avoid abbreviations unless they are universally accepted: `ci-cd` is acceptable, `msg-q` is unacceptable.

### Files
- Use **kebab-case** for markdown files: `solid-principles.md`, `cache-strategies.md`.
- Prefix with sequential numbers for files within the same directory if there is a specific learning order: `01-core-java.md`, `02-multithreading.md`.
- Every subdirectory must contain either a `README.md` or an `overview.md` file.

### Code Templates (12-code-templates/)
- Each template is a directory containing both the source code and a guiding `README.md`.
- Code files must adhere to the conventions of their respective languages.
- A `README.md` must be present to explain usage, prerequisites, and customization instructions.

## Content Categorization

### 01-fundamentals/ vs 02-concepts/ vs 03-technologies/
- `01-fundamentals/`: Foundational Computer Science knowledge that is agnostic to specific technologies.
  - Examples: Object-Oriented Programming (OOP), SOLID principles, Data Structures, Networking protocols.
- `02-concepts/`: Architectural patterns and concepts applicable across multiple systems.
  - Examples: Caching strategies, Messaging patterns, Resilience patterns.
- `03-technologies/`: Deep dive into ONE SPECIFIC technology.
  - Examples: Redis (technology) vs. Caching (concept).

### 04-09 (Learning Paths) vs 03-technologies/
- `03-technologies/`: Focuses deeply on a **single technology**.
- `04-09`: Focuses on a **role or engineering discipline**, combining multiple technologies, workflows, and best practices tailored for that specific role.

### 11-projects/ vs 12-code-templates/
- `11-projects/`: Comprehensive project specifications and implementation guides intended for learning purposes.
- `12-code-templates/`: Code snippets and boilerplate projects ready to be copied into real-world production projects.

## Cross-Referencing

- Always use relative links when referencing other files within the project.
- Link format: `[Display Name](../../path/to/file.md)`.
- Every file should include a "Related Topics" section at the bottom, providing links to interconnected subjects.
