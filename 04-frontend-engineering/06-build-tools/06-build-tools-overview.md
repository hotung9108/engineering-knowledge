---
title: "06 — Build Tools"
date: 2026-11-16
tags:
  - module/04-frontend-engineering
  - 06-build-tools/06-build-tools-overview
aliases:
  - 06-build-tools-overview
difficulty: Intermediate
status: Evergreen
module: "04-frontend-engineering"
---

# 06 — Build Tools

> Deep dive into frontend build tooling and deployment infrastructure. Covers Vite vs Webpack internal architectures, bundle optimization, CI pipeline design, containerized deployment, and safe release strategies.

> [!NOTE]- Vietnamese Translation
> Đi sâu vào các công cụ build (build tooling) và hạ tầng triển khai (deployment infrastructure) của frontend. Bao gồm kiến trúc bên trong của Vite và Webpack, tối ưu hóa bundle, thiết kế pipeline CI, triển khai bằng container (Docker), và các chiến lược phát hành (release) an toàn.

---

## Prerequisites

- [05 — Frontend Architecture](../05-frontend-architecture/) — Monorepo and MFE patterns that influence build configuration.

---

## Content

| # | File | Description |
|---|---|---|
| 1 | [[vite-vs-webpack-internals]] | Bundle-based vs Native ESM, esbuild, Rollup, Tree Shaking, Code Splitting. |
| 2 | [[frontend-ci-cd|Frontend CI/CD & Deployment]] | CI pipeline stages, CDN vs Docker hosting, Blue/Green, Canary, Feature Flags. |

---

## Learning Objectives

After completing this section, you should be able to:

- Explain the architectural difference between Webpack's bundle-first and Vite's on-demand approach.
- Configure production bundle optimization (Tree Shaking, Code Splitting, manual chunks).
- Design a complete CI pipeline with lint, type check, test, E2E, and bundle size gates.
- Implement safe deployment strategies (Blue/Green, Canary, Feature Flags).

---

## Related Sections

- [[microfrontends-monorepos|05 — Frontend Architecture / Micro-frontends]] — Module Federation with Webpack.
- [[web-performance-vitals|01 — Web Fundamentals / Performance]] — Performance budgets enforced in CI.