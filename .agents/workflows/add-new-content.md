# Workflow: Add New Content

## Trigger

Initiate this workflow when there is a need to add documentation for a new technology or concept to the knowledge base.

## Process Flow

```mermaid
graph TD
    A[Identify Topic] --> B[Determine Directory Location]
    B --> C{File Exists?}
    C -->|Yes| D[Review & Update Content]
    C -->|No| E[Create File Using 6-Layer Template]
    E --> F[Write Layer 1 & 2: What & Why]
    F --> G[Write Layer 3: Compare with Code Examples]
    G --> H[Write Layer 4: Use Cases]
    H --> I[Write Layer 5: Deep Practice]
    I --> J[Write Layer 6: Code Templates]
    J --> K[Add Cross-references]
    K --> L[Update Section README.md]
    D --> L
    L --> M[Review Checklist]
    M --> N[Done]
```

### Step 1: Identify Topic and Location

| Content Type | Target Directory |
|---|---|
| CS Fundamentals (OOP, SOLID, Data Structures...) | `01-fundamentals/` |
| Architectural Concepts (Caching, Messaging...) | `02-concepts/` |
| Specific Technologies (Redis, Kafka, Spring Boot...) | `03-technologies/` |
| Role-specific Knowledge | `04` through `09` learning paths |
| System Design Case Studies | `10-system-design/` |
| Full Project Guides | `11-projects/` |
| Runnable Code Boilerplates | `12-code-templates/` |

### Step 2: Create the File

- Utilize the `create-knowledge-document.md` skill.
- Strictly adhere to the rules outlined in `rules/content-standards.md`.

### Step 3: Author Content Using the 6-Layer Template

Author the document sequentially, ensuring each layer is complete before proceeding to the next:
1. **What** - Clear definition and architectural diagram.
2. **Why** - Core problems solved and historical context.
3. **Compare** - Code demonstrations before and after adoption.
4. **Use Cases** - Practical scenarios and identified anti-patterns.
5. **Deep Practice** - Best practices, pitfalls, and mitigation strategies.
6. **Code Templates** - Boilerplate code and integration methods.

### Step 4: Cross-Referencing

- Identify all related files currently in the knowledge base.
- Append a "Related Topics" section at the end of the new file.
- Update the related files to include back-links to the new content.

### Step 5: Update Section README

- Add the newly created file to the content table of the section's `README.md`.
- Update the roadmap diagram within the `README.md` if necessary.

### Step 6: Final Review

- Execute the checklist provided in the `create-knowledge-document.md` skill.

## Outputs

- One newly created or updated `.md` file.
- An updated section `README.md`.
- Bi-directional cross-references with related files.
