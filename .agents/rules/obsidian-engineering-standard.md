# Obsidian Engineering & Content Quality Standard

> Rules and specifications for authoring human-grade, production-deep technical documentation optimized for Obsidian PKM and Knowledge Graphs.

---

## 1. Frontmatter YAML Metadata (Mandatory)

Every technical document MUST begin with a standardized YAML frontmatter block:

```yaml
---
title: "Microservices Architecture & Distributed Systems"
date: 2026-11-16
tags:
  - architecture/microservices
  - distributed-systems
  - resilience
  - domain/backend
aliases:
  - Microservices
  - Kiến trúc Vi dịch vụ
difficulty: Advanced
status: Evergreen
module: "01-fundamentals"
---
```

### Frontmatter Schema
- `title`: Formal, clear, descriptive title.
- `date`: Creation or major revision date (`YYYY-MM-DD`).
- `tags`: Hierarchical Obsidian tags (e.g., `domain/backend`, `architecture/saga`, `performance/p99`).
- `aliases`: Synonyms and Vietnamese equivalents for quick search and graph linking.
- `difficulty`: `Beginner` | `Intermediate` | `Advanced` | `Principal`.
- `status`: `Draft` | `In-Progress` | `Evergreen`.
- `module`: Target module directory (e.g., `01-fundamentals`, `05-backend-engineering`).

---

## 2. Voice & Technical Depth (Staff Engineer Standard)

### A. Eliminate Generic AI Fluff
- **FORBIDDEN Phrases**: 
  - *"In today's fast-paced digital landscape..."*
  - *"As we all know..."*
  - *"In conclusion, microservices are powerful..."*
  - *"It is important to remember..."*
- **Tone**: Authentic Senior Staff / Principal Systems Architect. Direct, pragmatic, trade-off oriented, and battle-hardened.
- **Quantitative Rigor**: Always provide concrete metrics (e.g., *"Reduces P99 latency from 450ms to 28ms"*, *"Consumes 128MB resident memory vs. 1.2GB JVM heap"*).

### B. Obligatory Production Realities
Every core technical document must include:
1. **Concrete Architecture Constraints**: Why textbook solutions fail at scale.
2. **Failure Modes & Post-Mortems**: Cascading failures, connection pool starvations, race conditions, split-brain partitions.
3. **Real Production Gotchas**: Non-obvious traps, default configuration landmines (e.g., default HTTP client timeouts, unbounded thread pools).
4. **Mechanical Sympathy**: Hardware-level and OS-level awareness (CPU cache invalidation, context switches, disk I/O, network syscalls).

---

## 3. Obsidian Presentation & Callout System

Utilize native Obsidian Callouts to structure reading visually:

| Callout Syntax | Semantic Usage |
| :--- | :--- |
| `> [!ARCHITECTURE]` | System topologies, data flows, Bounded Contexts, protocol boundaries |
| `> [!FAILURE]` | Production incident post-mortems, outages, catastrophic cascade analysis |
| `> [!WARNING]` | Gotchas, silent bugs, dangerous default settings, memory leak vectors |
| `> [!TIP]` | Optimization techniques, rule-of-thumb heuristics, sizing formulas |
| `> [!EXAMPLE]` | Battle-tested code implementations with telemetry and error handling |
| `> [!NOTE]` | Essential theoretical foundation or historical context |

---

## 4. Bilingual Architecture Standard (Luxury Editorial Style)

- Primary language: **Formal, high-precision technical English**.
- **No Emojis or Cartoonish Icons**: Strictly avoid all emojis (`🇻🇳`, `🧭`, `🏛️`, `🚀`, `💡`, `📅`, `🎯`, `⚡`, etc.) in titles, headings, summaries, and callouts to maintain an understated, executive-level editorial aesthetic.
- Vietnamese translation: Must be natural, professional, and placed immediately below the section heading inside a native Obsidian collapsible callout:
  ```markdown
  > [!NOTE]- Vietnamese Translation
  > [Bản dịch tiếng Việt văn phong kỹ sư chuyên nghiệp, mỗi dòng bắt đầu bằng '> ']
  ```
  *(Using `> [!NOTE]-` guarantees native collapsible behavior in Obsidian Live Preview and Reading views without HTML layout breakage or unformatted Markdown).*
- **Rule for Terms**: Keep standard industry terminology intact (e.g., *Thread Pool*, *Connection Pool*, *Saga Orchestrator*, *Deadlock*, *Cache Stampede*, *P99 Latency*).

---

## 5. Bidirectional Knowledge Graph Links

- Whenever a document references another computer science, architectural, or tooling concept, use Obsidian wikilinks:
  `[[01-fundamentals/network/tcp-ip|TCP/IP]]`, `[[02-concepts/caching/caching-strategies|Caching Strategies]]`.
- This ensures the **Obsidian Graph View** forms strong clusters around foundational engineering hubs.
