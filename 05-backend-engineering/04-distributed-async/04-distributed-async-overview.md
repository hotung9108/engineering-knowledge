---
title: "04 — Distributed Async"
date: 2026-11-16
tags:
  - module/05-backend-engineering
  - 04-distributed-async/04-distributed-async-overview
aliases:
  - 04-distributed-async-overview
difficulty: Advanced
status: Evergreen
module: "05-backend-engineering"
---

# 04 — Distributed Async

> Strategies for asynchronous communication, event-driven architectures, and guaranteed message delivery between microservices.

---

## Content

| # | File | Description |
|---|---|---|
| 1 | [[transactional-outbox-pattern]] | Guaranteeing message delivery without distributed transactions using the Outbox pattern and Debezium (CDC). |
| 2 | [[kafka-vs-rabbitmq-at-scale]] | Deep comparison of messaging semantics, consumer group scaling, and dead-letter queue strategies. |

---

## Related Sections

- [[distributed-transactions|02 — Software Architecture / Distributed Transactions]] — How the Outbox pattern supports the Saga pattern.
- [05 — Resilience & Testing](../05-resilience-and-testing/) — Testing asynchronous messaging with Testcontainers.