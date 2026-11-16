---
title: "04 — Frontend Engineering"
date: 2026-11-16
tags:
  - module/04-frontend-engineering
  - overview/04-frontend-engineering-overview
aliases:
  - 04-frontend-engineering-overview
difficulty: Intermediate
status: Evergreen
module: "04-frontend-engineering"
---

# 04 — Frontend Engineering

> A comprehensive learning path for **Frontend Engineers**, progressing from core web platform knowledge through React mastery to production-grade deployment strategies.

> [!NOTE]- Vietnamese Translation
> Lộ trình học tập toàn diện dành cho Kỹ sư Frontend, phát triển từ kiến thức nền tảng về web, làm chủ React, cho đến các chiến lược triển khai (deployment) đạt chuẩn production.

---

## Roadmap

```mermaid
graph TD
    WEB["01 Web Fundamentals<br/>JS Engine, Browser Rendering,<br/>TypeScript, Performance"] --> REACT["02 ReactJS<br/>Fiber, Patterns, State,<br/>Performance Tuning"]
    REACT --> NEXT["03 Next.js<br/>App Router, RSC,<br/>Caching, Streaming"]
    REACT --> STYLE["04 Styling<br/>CSS Architecture,<br/>Tailwind, Zero-Runtime"]
    REACT --> ARCH["05 Frontend Architecture<br/>API Layer, Security,<br/>Micro-frontends"]
    NEXT --> BUILD["06 Build Tools<br/>Vite vs Webpack,<br/>CI/CD, Deployment"]
    STYLE --> BUILD

    style WEB fill:#4CAF50,color:#fff
    style REACT fill:#61DAFB,color:#000
    style NEXT fill:#000,color:#fff
    style STYLE fill:#FF9800,color:#fff
    style ARCH fill:#9C27B0,color:#fff
    style BUILD fill:#F44336,color:#fff
```

---

## Prerequisites

- [01 — Fundamentals](../01-fundamentals/) — Programming basics, Git, HTTP/HTTPS, and networking protocols.

---

## Content

### 01 Web Fundamentals

| File | Description |
|---|---|
| [[js-engine-internals]] | V8 architecture, JIT compilation, Event Loop, Memory Management and GC |
| [[browser-rendering-pipeline]] | Critical Rendering Path, Reflow/Repaint, GPU Compositing |
| [[advanced-typescript]] | Type Narrowing, Utility Types, Conditional Types, `infer`, Branded Types |
| [[web-performance-vitals|Web Performance & Core Web Vitals]] | LCP, INP, CLS optimization, Resource Hints, Caching strategies |

### 02 ReactJS

| File | Description |
|---|---|
| [[react-fiber-reconciliation|React Fiber & Reconciliation]] | Fiber architecture, 2-Phase Render, Time Slicing, Concurrent Rendering |
| [[advanced-component-patterns]] | Compound Components, Render Props, Headless UI, Polymorphic Components |
| [[state-management-patterns]] | Server vs Client State, Zustand, Jotai, Signals pattern |
| [[performance-tuning]] | Re-render mechanics, Memoization, Composition, Code Splitting |

### 03 Next.js

| File | Description |
|---|---|
| [[app-router-rsc|App Router & React Server Components]] | RSC vs Client Components, Network Boundary, Server Actions |
| [[caching-and-data-fetching|Caching & Data Fetching]] | 4-layer cache system, Revalidation, Streaming with Suspense |

### 04 Styling

| File | Description |
|---|---|
| [[css-architecture-performance|CSS Architecture & Performance]] | Runtime vs Zero-Runtime CSS-in-JS, CSS Modules, architecture trade-offs |
| [[tailwind-mastery]] | Deep config, `tailwind-merge`, CVA variants, custom plugins |

### 05 Frontend Architecture

| File | Description |
|---|---|
| [[api-layer-design]] | Axios Interceptors, Token Refresh Queue, OpenAPI codegen, React Query |
| [[frontend-security]] | XSS, CSRF, Token Storage (HttpOnly Cookies), CSP |
| [[microfrontends-monorepos|Micro-frontends & Monorepos]] | Turborepo, Nx, Module Federation, MFE integration patterns |

### 06 Build Tools

| File | Description |
|---|---|
| [[vite-vs-webpack-internals]] | Bundle-based vs Native ESM, esbuild, Rollup, Tree Shaking |
| [[frontend-ci-cd|Frontend CI/CD & Deployment]] | CI Pipeline stages, CDN vs Docker hosting, Blue/Green, Canary, Feature Flags |

---

## Learning Objectives

After completing this section, you should be able to:

- Explain V8 internals, the Event Loop, and browser rendering optimizations.
- Design advanced React component architectures using Compound, Headless, and Polymorphic patterns.
- Architect a Next.js application leveraging Server Components and the 4-layer caching model.
- Select and justify a CSS strategy (Tailwind, Zero-Runtime, CSS Modules) for an enterprise project.
- Build a production-grade API layer with automatic token refresh and OpenAPI code generation.
- Implement a complete CI/CD pipeline with automated testing, bundle analysis, and safe deployment strategies.

---

## Related Sections

- [[05-backend-engineering-overview|05 — Backend Engineering]] — Backend APIs for frontend integration.
- [[02-concepts-overview|02 — Concepts]] — WebSocket and real-time communication concepts.
- [[11-projects-overview|11 — Projects]] — Full-stack integration projects.
- [[04-frontend-engineering-overview|Trang chủ]] — Engineering Knowledge Base.