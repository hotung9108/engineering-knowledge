# Workflow: Create Section Overview (Learning Path)

## Trigger

Initiate this workflow when creating a new section/learning path or updating an existing overview.

## Process Flow

```mermaid
graph TD
    A[Select Section] --> B[Inventory All Existing Files]
    B --> C[Determine Learning Order]
    C --> D[Identify Prerequisites from Other Sections]
    D --> E[Write README.md with Roadmap]
    E --> F[Create Mermaid Diagram for Learning Path]
    F --> G[Categorize Files by Level: Beginner -> Advanced]
    G --> H[Define Learning Objectives]
    H --> I[Add Cross-references to Related Sections]
    I --> J[Done]
```

### Step 1: Inventory the Section

```bash
# List all files within the section (excluding README.md)
find ./[section-dir] -name "*.md" -not -name "README.md" | sort
```

### Step 2: Categorize by Level

| Level | Description | Criteria |
|---|---|---|
| Beginner | Foundational knowledge | Requires no prerequisites from this section |
| Intermediate | Applied knowledge | Requires comprehension of beginner files |
| Advanced | Deep dive | Requires comprehension of beginner and intermediate files |

### Step 3: Write README.md

- Utilize the `create-section-overview.md` skill.
- Ensure a Mermaid roadmap diagram is included.
- Ensure a detailed table of contents with functional links is included.

### Step 4: Cross-Referencing

- Provide links to prerequisite sections.
- Provide links to recommended next sections.
- Provide links to related code templates located in `12-code-templates/`.

## Outputs

- A comprehensive `README.md` for the section.
- A visual roadmap diagram.
- Accurate cross-references.
