---
title: "Engineering Knowledge Base: Master Vault & Curriculum"
date: 2026-11-16
tags:
  - module/root
  - knowledge-vault/index
aliases:
  - home
  - index
  - Engineering-Knowledge-Base
difficulty: Beginner
status: Evergreen
module: "root"
---

# Engineering Knowledge Base

> A comprehensive knowledge base covering Software Engineering — from foundational theory to advanced best practices, catering to Backend, Frontend, Data, DevOps, Cloud, and AI Engineering.

---

## Objectives

This knowledge base is designed to address **6 core questions** for every technology or concept:

| Layer | Question | Purpose |
|---|---|---|
| What | What is it? | To understand the nature and high-level architecture. |
| Why | Why does it exist? | To understand the specific problems it solves. |
| Compare | Without vs. With? | To clearly observe its practical value and improvements. |
| Use Cases | When is it used? | To identify appropriate application scenarios. |
| Deep Practice | What are the real-world experiences? | To attain proficiency through best practices and pitfalls. |
| Templates | What are the code templates? | To immediately apply the technology into a project. |

---

## Learning Paths

```mermaid
graph LR
    A["01 Fundamentals<br/>CS Foundations"] --> B["02 Concepts<br/>Architecture Patterns"]
    B --> C["03 Technologies<br/>Deep Dive"]
    C --> D1["04 Frontend Eng."]
    C --> D2["05 Backend Eng."]
    C --> D3["06 Data Eng."]
    C --> D4["07 DevOps Eng."]
    C --> D5["08 Cloud Eng."]
    C --> D6["09 AI Eng."]
    D1 --> E["10 System Design"]
    D2 --> E
    D3 --> E
    D4 --> E
    D5 --> E
    D6 --> E
    E --> F["11 Projects<br/>Hands-on"]
    F --> G["12 Code Templates<br/>Production-ready"]
    G --> H["13 Agent Systems<br/>Agentic AI"]
    H --> I["14 Daily Learning<br/>Study Logs"]
```

---

## Structure

### Foundations

| # | Section[Fundamentals](01-fundamentals-overview.md)|
| 01 | [Fundamentals](./01-fundamentals/01-fundamentals-overview.md) | Computer Science foundations: OOP, SOLID, Data Structures, Networking, OS, Git, Security. | In Progress |
| 02 | [Concepts](./02-concepts/02-concepts-overview.md) | Architecture patterns: Caching, Messaging, Resilience, Event-driven, Scalability. | In Progress |
| 03 | [Technologies](./03-technologies/03-technologies-overview.md) | Deep dives: Spring Boot, Redis, Kafka, PostgreSQL, Docker, AWS, etc. | In Progress |

### Learning Paths

| # | Section | Description | Status |
|---|---|---|---|
| 04 | [Frontend Engineering](./04-frontend-engineering/04-frontend-engineering-overview.md) | ReactJS, Next.js, TypeScript, State Management, Styling. | In Progress |
| 05 | [Backend Engineering](./05-backend-engineering/05-backend-engineering-overview.md) | API Design, Architecture, Testing, Production Readiness. | In Progress |
| 06 | [Data Engineering](./06-data-engineering/06-data-engineering-overview.md) | ETL/ELT, Data Pipelines, Spark, Airflow, Data Governance. | In Progress |
| 07 | [DevOps Engineering](./07-devops-engineering/07-devops-engineering-overview.md) | CI/CD, Kubernetes, Terraform, Monitoring, Site Reliability Engineering. | In Progress |
| 08 | [Cloud Engineering](./08-cloud-engineering/08-cloud-engineering-overview.md) | AWS Deep Dive, Serverless architecture, Multi-region strategies, Cost Optimization. | In Progress |
| 09 | [AI Engineering](./09-ai-engineering/09-ai-engineering-overview.md) | Machine Learning, Deep Learning, LLM, RAG, MLOps. | Planned |

### Practical Application & Agent Systems

| # | Section | Description | Status |
|---|---|---|---|
| 10 | [System Design](./10-system-design/10-system-design-overview.md) | Case studies: Chat systems, Payment gateways, E-commerce platforms. | In Progress |
| 11 | [Projects](./11-projects/11-projects-overview.md) | Hands-on integration projects combining multiple technologies. | In Progress |
| 12 | [Code Templates](./12-code-templates/12-code-templates-overview.md) | Production-ready boilerplate code accompanied by usage guides. | In Progress |
| 13 | [Autonomous Agent Systems](./13-autonomous-agent-systems/13-autonomous-agent-systems-overview.md) | Agentic AI architectures, MCP Protocol, Evals, OpenRouter, and Multi-Agent workflows. | Active |
| 14 | [Daily Learning](./14-daily-learning/14-daily-learning-overview.md) | Daily study logs, practice notes, and personal learning progress. | Active |

---

## Primary Technology Stack

| Category | Technologies |
|---|---|
| **Backend** | Java 17+, Spring Boot 3.x, Spring Cloud |
| **Frontend** | React 18+, Next.js, TypeScript 5.x |
| **Database** | PostgreSQL, MongoDB, Redis |
| **Messaging** | Apache Kafka, RabbitMQ |
| **Data** | Apache Spark, Apache Airflow, dbt |
| **DevOps** | Docker, Kubernetes, Terraform, GitHub Actions |
| **Cloud** | AWS (Primary), GCP, Azure (For comparison) |
| **AI/ML** | Python, PyTorch, LangChain, OpenAI API |
| **Monitoring** | Prometheus, Grafana, ELK Stack, OpenTelemetry |

---

## Writing Rules

- **Language**: Formal English.
- **Format**: The 6-layer template must be utilized for each topic.
- **Code**: Must be production-grade, compilable/runnable, and include error handling.
- **Templates**: Provide actual runnable code alongside markdown instruction guides.

<!-- Detailed rules can be found in the [.agents/](./.agents/) directory. -->
