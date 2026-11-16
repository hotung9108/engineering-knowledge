---
title: "10 — System Design"
date: 2026-11-16
tags:
  - module/10-system-design
  - overview/10-system-design-overview
aliases:
  - 10-system-design-overview
difficulty: Advanced
status: Evergreen
module: "10-system-design"
---

# 10 — System Design

> Case studies thiết kế hệ thống lớn — luyện tập tư duy architecting systems at scale.

---

## Prerequisites

- [01-08](../) — Tất cả sections trước đó (ít nhất Fundamentals + Concepts + 1 learning path)

---

## System Design Framework

Mỗi case study tuân theo template:

1. **Clarify Requirements** — Functional + Non-functional requirements
2. **Estimate Scale** — QPS, storage, bandwidth
3. **High-Level Design** — Components, data flow
4. **Detailed Design** — Database schema, API design, algorithms
5. **Trade-offs & Bottlenecks** — Identify & resolve

---

## Case Studies

| # | Case | Công nghệ liên quan | Mô tả |
|---|---|---|---|
| 1 | [[url-shortener]] | Redis, PostgreSQL | Base62, distributed ID generation |
| 2 | [[chat-system]] | WebSocket, Kafka, Redis | Real-time messaging at scale |
| 3 | [[notification-system]] | Kafka, Redis, Push/Email/SMS | Multi-channel notifications |
| 4 | [[rate-limiter]] | Redis | Token bucket, sliding window |
| 5 | [[news-feed]] | Redis, Kafka, PostgreSQL | Fan-out, ranking algorithms |
| 6 | [[search-autocomplete]] | Trie, Redis, Elasticsearch | Type-ahead suggestions |
| 7 | [[payment-system]] | Kafka, PostgreSQL | Idempotency, reconciliation |
| 8 | [[e-commerce|E-Commerce]] | Spring Boot, Kafka, Redis, PostgreSQL | Order management, inventory |

---

## Related Sections

- [[02-concepts-overview|02 — Concepts]] — Architecture patterns dùng trong system design.
- [[11-projects-overview|11 — Projects]] — Hands-on implementation và case studies thực tế.
- [[10-system-design-overview|Trang chủ]] — Engineering Knowledge Base.