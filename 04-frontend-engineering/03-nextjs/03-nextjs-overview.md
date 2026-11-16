---
title: "03 — Next.js"
date: 2026-11-16
tags:
  - module/04-frontend-engineering
  - 03-nextjs/03-nextjs-overview
aliases:
  - 03-nextjs-overview
difficulty: Intermediate
status: Evergreen
module: "04-frontend-engineering"
---

# 03 — Next.js

> Advanced coverage of the Next.js App Router, React Server Components, the multi-layered caching architecture, and streaming with Suspense. Next.js is the recommended full-stack React framework for production applications.

> [!NOTE]- Vietnamese Translation
> Kiến thức chuyên sâu về Next.js App Router, React Server Components (RSC), kiến trúc caching đa tầng và kỹ thuật streaming với Suspense. Next.js hiện là framework full-stack React được khuyên dùng nhất cho các ứng dụng production.

---

## Prerequisites

- [02 — ReactJS](../02-reactjs/) — Fiber, Component Patterns, State Management, Performance.

---

## Content

| # | File | Description |
|---|---|---|
| 1 | [[app-router-rsc|App Router & React Server Components]] | RSC vs Client Components, Network Boundary rules, Server Actions. |
| 2 | [[caching-and-data-fetching|Caching & Data Fetching]] | 4-layer cache system, Revalidation (path/tag), Streaming with Suspense. |

---

## Learning Objectives

After completing this section, you should be able to:

- Architect a Next.js application maximizing Server Component usage.
- Apply correct serialization rules when crossing the Server/Client boundary.
- Configure and invalidate each of the 4 caching layers.
- Implement Streaming with Suspense for progressive page loading.

---

## Related Sections

- [02 — ReactJS](../02-reactjs/) — React fundamentals that Next.js builds upon.
- [05 — Frontend Architecture](../05-frontend-architecture/) — API layer and security patterns for Next.js applications.