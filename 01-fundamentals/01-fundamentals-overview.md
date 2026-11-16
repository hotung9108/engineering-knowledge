---
title: "01 — Fundamentals (Computer Science Foundations)"
date: 2026-11-16
tags:
  - module/01-fundamentals
  - overview/01-fundamentals-overview
aliases:
  - 01-fundamentals-overview
difficulty: Beginner
status: Evergreen
module: "01-fundamentals"
---

# 01 — Fundamentals (Computer Science Foundations)

> Foundational knowledge mandatory for **every software engineer**, independent of specific technologies or roles. This section serves as a prerequisite for all other learning paths.

---

## Roadmap

```mermaid
graph TD
    subgraph "Level 1: Core Foundations"
        HW["Hardware Architecture<br/>CPU, RAM, Storage"] --> OS["Operating System<br/>Process, Memory, I/O"]
        HW --> CS["Computer Science<br/>Data Structures, Algorithms"]
        CS --> PROG["Programming<br/>OOP, SOLID, Clean Code"]
    end

    subgraph "Level 2: Software Lifecycle & Web"
        PROG --> TEST["Software Testing<br/>TDD, Mocking"]
        TEST --> SDLC["SDLC<br/>Agile, CI/CD"]
        PROG --> WEB["Web Fundamentals<br/>DNS, JSON, Storage"]
    end

    subgraph "Level 3: Systems & Data"
        WEB --> DB["Database<br/>SQL, NoSQL, Design"]
        DB --> NET["Network<br/>TCP/IP, HTTP, REST"]
        NET --> CLOUD["Cloud Computing<br/>IaaS, Docker, Scaling"]
        OS --> CLOUD
    end

    subgraph "Level 4: Tools & Security"
        OS --> LINUX["Linux<br/>Commands, Scripting"]
        SDLC --> GIT["Git<br/>Workflows, Hooks"]
        NET --> SEC["Security<br/>Web, Encryption, API"]
        CLOUD --> SEC
    end
```

---

## Prerequisites

None — this is the foundational introductory section.

---

## Content Directory

### Hardware Architecture
| # | Topic | File | Description |
|---|---|---|---|
| 1 | CPU, Cache & RAM | [[cpu-cache-ram|cpu-cache-ram.md]] | CPU architecture, L1/L2/L3 Caching, Cache hits/misses. |
| 2 | Storage Systems | [[storage-systems|storage-systems.md]] | HDD vs SSD vs NVMe, Disk I/O impact on databases. |
| 3 | CPU vs GPU | [[cpu-vs-gpu|cpu-vs-gpu.md]] | Multithreading architectures, why GPUs accelerate AI. |

### Computer Science
| # | Topic | File | Description |
|---|---|---|---|
| 1 | Data Structures | [[data-structures|data-structures.md]] | Arrays, LinkedLists, Stacks, Queues, Trees, Graphs, HashMaps. |
| 2 | Algorithms | [[algorithms|algorithms.md]] | Sorting, Searching, Dynamic Programming, Greedy Algorithms, Backtracking. |
| 3 | Complexity Analysis | [[complexity-analysis|complexity-analysis.md]] | Big-O notation, Space and Time complexity analysis. |
| 4 | Concurrency | [[concurrency|concurrency.md]] | Threads, Locks, Deadlocks, Race conditions. |

### Operating System
| # | Topic | File | Description |
|---|---|---|---|
| 1 | Process & Thread | [[process-thread|process-thread.md]] | Process vs. Thread differences, context switching overhead. |
| 2 | Memory Management | [[memory-management|memory-management.md]] | Stack vs. Heap allocation, Garbage Collection, mitigating memory leaks. |
| 3 | I/O Models | [[io-models|io-models.md]] | Blocking, Non-blocking, Asynchronous, and Multiplexing I/O. |

### Programming
| # | Topic | File | Description |
|---|---|---|---|
| 1 | OOP Principles | [[oop-principles|oop-principles.md]] | Encapsulation, Inheritance, Polymorphism, Abstraction. |
| 2 | SOLID Principles | [[solid-principles|solid-principles.md]] | The 5 OOP design principles. |
| 3 | Design Patterns | [[design-patterns|design-patterns.md]] | Gang of Four patterns: Singleton, Factory, Observer, Strategy, etc. |
| 4 | Clean Code | [[clean-code|clean-code.md]] | Naming conventions, function structures, comments, and formatting. |
| 5 | Functional Programming | [[functional-programming|functional-programming.md]] | Pure functions, immutability, and higher-order functions. |

### Software Testing
| # | Topic | File | Description |
|---|---|---|---|
| 1 | Testing Pyramid | [[testing-pyramid|testing-pyramid.md]] | Unit Tests, Integration Tests, E2E Tests. |
| 2 | TDD & BDD | [[tdd-bdd|tdd-bdd.md]] | Test-Driven Development and Behavior-Driven Development. |
| 3 | Mocking & Stubbing | [[mocking-stubbing|mocking-stubbing.md]] | Mocks, Stubs, Spies in Unit Testing. |

### SDLC (Software Development Life Cycle)
| # | Topic | File | Description |
|---|---|---|---|
| 1 | Agile & Scrum | [[agile-scrum|agile-scrum.md]] | Agile philosophy, Scrum, Kanban, Sprint lifecycle. |
| 2 | CI/CD Concepts | [[ci-cd-concepts|ci-cd-concepts.md]] | Continuous Integration and Continuous Deployment fundamentals. |
| 3 | Versioning & Changelogs | [[versioning|versioning.md]] | Semantic Versioning (SemVer) and maintaining Changelogs. |

### Web Fundamentals
| # | Topic | File | Description |
|---|---|---|---|
| 1 | How the Web Works | [[how-the-web-works|how-the-web-works.md]] | DNS lookups, Browser rendering engines. |
| 2 | Data Formats | [[data-formats|data-formats.md]] | JSON, XML, YAML, CSV differences. |
| 3 | Web Storage | [[web-storage|web-storage.md]] | Cookies, LocalStorage, SessionStorage. |

### Database
| # | Topic | File | Description |
|---|---|---|---|
| 1 | SQL Fundamentals | [[sql-fundamentals|sql-fundamentals.md]] | Joins, Indexes, Transactions, Normalization. |
| 2 | NoSQL Fundamentals | [[nosql-fundamentals|nosql-fundamentals.md]] | Document, Key-Value, Column-family, and Graph databases. |
| 3 | Database Design | [[database-design|database-design.md]] | Schema design, Entity-Relationship Diagrams (ERD), migrations. |
| 4 | Query Optimization | [[query-optimization|query-optimization.md]] | EXPLAIN plans, indexing strategies. |

### Network
| # | Topic | File | Description |
|---|---|---|---|
| 1 | TCP/IP | [[tcp-ip|tcp-ip.md]] | TCP/IP stack, handshake mechanisms, core protocols. |
| 2 | HTTP/HTTPS | [[http-https|http-https.md]] | Methods, status codes, headers, TLS/SSL encryption. |
| 3 | REST API | [[rest-api|rest-api.md]] | REST constraints, API versioning, HATEOAS. |
| 4 | gRPC | [[grpc|grpc.md]] | Protocol Buffers, bidirectional streaming, comparison with REST. |
| 5 | WebSocket | [[websocket|websocket.md]] | Full-duplex communication, handshakes, frames, and real-time use cases. |

### Cloud Computing
| # | Topic | File | Description |
|---|---|---|---|
| 1 | Cloud Service Models | [[cloud-models|cloud-models.md]] | IaaS, PaaS, SaaS, and Serverless. |
| 2 | Virtualization vs Containers | [[virtualization-containers|virtualization-containers.md]] | Virtual Machines vs Docker Containers. |
| 3 | Scaling Strategies | [[scaling|scaling.md]] | Vertical scaling, Horizontal scaling, Load Balancing. |

### Linux
| # | Topic | File | Description |
|---|---|---|---|
| 1 | Essential Commands | [[essential-commands|essential-commands.md]] | File manipulation, process control, networking, and permission commands. |
| 2 | Shell Scripting | [[shell-scripting|shell-scripting.md]] | Bash scripting fundamentals and automation. |
| 3 | System Administration | [[system-administration|system-administration.md]] | Service management (systemd), scheduled tasks (cron), log management. |

### Git
| # | Topic | File | Description |
|---|---|---|---|
| 1 | Git Fundamentals | [[git-fundamentals|git-fundamentals.md]] | Branching, merging, rebasing, and cherry-picking operations. |
| 2 | Git Workflows | [[git-workflows|git-workflows.md]] | GitFlow, Trunk-based development, Feature flags. |
| 3 | Git Advanced | [[git-advanced|git-advanced.md]] | Binary search (bisect), reference logs (reflog), submodules, and Git hooks. |

### Security
| # | Topic | File | Description |
|---|---|---|---|
| 1 | Web Security | [[web-security|web-security.md]] | OWASP Top 10 vulnerabilities, XSS, CSRF, SQL Injection prevention. |
| 2 | Encryption | [[encryption|encryption.md]] | Symmetric and Asymmetric encryption, Hashing functions, JSON Web Tokens (JWT). |
| 3 | API Security | [[api-security|api-security.md]] | OAuth2 authorization, API Keys management, Rate limiting, CORS policies. |

---

## Learning Objectives

Upon completing this section, you will be able to:
- [ ] Understand the hardware constraints that dictate software architecture.
- [ ] Analyze the time and space complexity of algorithms.
- [ ] Design class hierarchies that strictly adhere to SOLID principles.
- [ ] Implement robust CI/CD pipelines and Testing methodologies.
- [ ] Correctly apply design patterns to appropriate architectural scenarios.
- [ ] Write optimized SQL queries utilizing effective indexing strategies.
- [ ] Demonstrate a deep understanding of TCP/IP, HTTP, REST, and WebSocket protocols.
- [ ] Manage processes and memory utilization effectively within Linux environments.
- [ ] Understand Cloud deployment models and Containerization mechanics.
- [ ] Utilize professional Git workflows for team collaboration.
- [ ] Identify and mitigate common security vulnerabilities.

---

## Related Sections

- [[02-concepts-overview|02 — Concepts]] — Architecture patterns built upon these fundamental principles.
- [[03-technologies-overview|03 — Technologies]] — Deep dives into specific technology stacks.
- [[README|Trang chủ]] — Engineering Knowledge Base.