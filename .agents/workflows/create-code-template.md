# Workflow: Create Code Template

## Trigger

Initiate this workflow when there is a need to create a runnable code template for a specific technology or an integrated technology stack.

## Process Flow

```mermaid
graph TD
    A[Identify Stack & Objectives] --> B[Review Existing Templates]
    B --> C{Duplicate?}
    C -->|Yes| D[Expand Current Template]
    C -->|No| E[Create Directory Structure]
    E --> F[Write Core Code]
    F --> G[Write Dockerfile & docker-compose.yml]
    G --> H[Create .env.example]
    H --> I[Write Instructional README.md]
    I --> J[Test: docker-compose up]
    J --> K{Pass?}
    K -->|No| F
    K -->|Yes| L[Test: Run Application]
    L --> M{Pass?}
    M -->|No| F
    M -->|Yes| N[Update 12-code-templates/12-code-templates-overview.md]
    D --> N
    N --> O[Done]
```

### Step 1: Define the Scope

Answer the following questions:
- What components comprise the stack? (e.g., Spring Boot, Redis, Kafka).
- What is the primary objective? (e.g., CRUD API, Event-driven architecture, Caching layer).
- Who is the target audience? (e.g., Junior, Mid-level, Senior engineers).

### Step 2: Create the Structure

- Utilize the `create-code-template.md` skill.
- Place the new template in `12-code-templates/[category]/[template-name]/`.

Standard Categories:
- `spring-boot/` - Java backend templates.
- `react/` - Frontend templates.
- `data-pipeline/` - Data engineering templates.
- `devops/` - CI/CD, Docker, and Kubernetes templates.
- `monitoring/` - Observability templates.
- `full-stack/` - Multi-technology integration templates.

### Step 3: Implement Code

- Strictly adhere to the rules in `rules/code-quality.md`.
- Code must be immediately runnable - placeholder code is strictly prohibited.
- Implement comprehensive error handling.
- Ensure thorough logging practices.
- Add explanatory comments for complex or non-standard logic.

### Step 4: Write Documentation

- Structure the `README.md` according to the template provided in the `create-code-template.md` skill.
- Include informative inline comments within the source code.
- Provide a detailed `.env.example` file with descriptions for each variable.

### Step 5: Test and Verify

Execute the following commands to ensure stability:
```bash
# Test 1: Docker build
docker-compose build

# Test 2: Docker run
docker-compose up -d

# Test 3: Health check (Example)
curl http://localhost:8080/actuator/health

# Test 4: Basic operation (Example)
curl http://localhost:8080/api/v1/...

# Cleanup
docker-compose down -v
```

### Step 6: Update Indices

- Add an entry for the new template in `12-code-templates/12-code-templates-overview.md`.
- Establish cross-references from the corresponding knowledge documents in the `03-technologies/` directory.

## Outputs

- A complete template directory containing source code and documentation.
- An updated `12-code-templates/12-code-templates-overview.md` index file.
- Appropriate cross-references linking from knowledge documents.
