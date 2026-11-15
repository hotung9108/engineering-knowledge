---
name: create-section-overview
description: >-
  Use this skill when creating or updating README.md overview files for sections,
  providing roadmaps, prerequisites, and progressive learning paths.
---

# Skill: Create Section Overview

## Purpose

To create a `README.md` overview file for each section or directory, providing a clear roadmap and structured learning order.

## When to Use

- When creating or updating a section within the knowledge base.
- When adding new files to an existing section.

## Execution Steps

### Step 1: Analyze the Section
- Inventory all existing files within the section.
- Determine the logical learning order (which files should be read first).
- Identify prerequisites from other sections.

### Step 2: Write README.md

```markdown
# [Section Name]

> [Brief description of what this section covers and the target audience]

## Roadmap

[Insert a Mermaid diagram depicting the progressive learning path]

## Prerequisites

Before beginning this section, you should have a solid understanding of:
- [Prerequisite 1](link) - [Importance level]
- [Prerequisite 2](link) - [Importance level]

## Content Directory

### Level 1: Beginner / Fundamentals
| # | Topic | File | Description |
|---|---|---|---|
| 1 | [Topic Name] | [file.md](./file.md) | [Brief description] |

### Level 2: Intermediate / Core
| # | Topic | File | Description |
|---|---|---|---|

### Level 3: Advanced / Deep Practice
| # | Topic | File | Description |
|---|---|---|---|

## Learning Objectives

Upon completing this section, you will be able to:
- [ ] Understand [Core Concept]
- [ ] Implement [Production Architecture]
- [ ] Troubleshoot [Common Pitfalls]

## Related Sections
- [Next Section](../next-section/)
- [Supplementary Section](../related-section/)
```

### Step 3: Review Checklist
- [ ] All files within the section are indexed.
- [ ] The learning order is logical and progressive.
- [ ] Prerequisites are accurate and linked.
- [ ] All relative links function correctly.
- [ ] A roadmap diagram is included.
- [ ] Formal presentation with no informal emojis.
