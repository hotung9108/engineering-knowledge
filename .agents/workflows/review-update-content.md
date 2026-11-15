# Workflow: Review and Update Content

## Trigger

Initiate this workflow when there is a need to review or update existing content within the knowledge base.

## Process Flow

```mermaid
graph TD
    A[Select File for Review] --> B[Check Template Compliance]
    B --> C{Contains 6 Layers?}
    C -->|No| D[Add Missing Layers]
    C -->|Yes| E[Assess Content Quality]
    D --> E
    E --> F{Code Examples Runnable?}
    F -->|No| G[Fix Code Examples]
    F -->|Yes| H[Verify Cross-references]
    G --> H
    H --> I{Links Functional?}
    I -->|No| J[Fix Broken Links]
    I -->|Yes| K[Check Technology Versions]
    J --> K
    K --> L{Outdated?}
    L -->|Yes| M[Update to Latest Version]
    L -->|No| N[Done]
    M --> N
```

### Review Checklist

#### Structure
- [ ] Strictly adheres to the 6-layer template.
- [ ] Contains all required sections.
- [ ] Headers are consistent (Standard Markdown headers without emojis).
- [ ] Includes a "Related Topics" section at the end.

#### Content
- [ ] Layer 1 (What): Provides a clear definition and architectural diagram.
- [ ] Layer 2 (Why): Explains the specific problem being solved.
- [ ] Layer 3 (Compare): Includes before/after code examples and a comparison table.
- [ ] Layer 4 (Use Cases): Lists at least 5 practical use cases and identifies anti-patterns.
- [ ] Layer 5 (Deep Practice): Lists at least 5 best practices and 5 common pitfalls.
- [ ] Layer 6 (Code Templates): Provides runnable boilerplate code and integration patterns.

#### Code
- [ ] All code blocks possess the correct language tag.
- [ ] Code is compilable and runnable (pseudo-code is not permitted).
- [ ] Technology versions correspond to the current standards.
- [ ] Necessary import statements are included.
- [ ] Comprehensive error handling is implemented.
- [ ] Complex logic is clearly commented.

#### Format
- [ ] Content is written entirely in formal English.
- [ ] All relative links function correctly.
- [ ] Mermaid diagrams render correctly.
- [ ] Markdown tables are formatted correctly.
- [ ] No emojis or informal icons are used.

## Outputs

- An updated file that successfully passes the review checklist.
- All broken links are resolved.
- Any outdated content is brought up to current standards.
