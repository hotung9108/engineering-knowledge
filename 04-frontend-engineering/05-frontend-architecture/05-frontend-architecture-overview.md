---
title: "05 — Frontend Architecture"
date: 2026-11-16
tags:
  - module/04-frontend-engineering
  - 05-frontend-architecture/05-frontend-architecture-overview
aliases:
  - 05-frontend-architecture-overview
difficulty: Intermediate
status: Evergreen
module: "04-frontend-engineering"
---

# 05 — Frontend Architecture

> Architectural patterns for production frontend applications. Covers API layer design with automatic token refresh, frontend security (XSS, CSRF, CSP), and scaling strategies with monorepos and micro-frontends.

> [!NOTE]- Vietnamese Translation
> Các pattern kiến trúc cho ứng dụng frontend cấp production. Bao gồm thiết kế tầng API (API layer) với tính năng tự động làm mới token, bảo mật frontend (XSS, CSRF, CSP), và các chiến lược mở rộng (scaling) với monorepo và micro-frontends.

---

## Prerequisites

- [02 — ReactJS](../02-reactjs/) — State Management Patterns (React Query integration).
- [03 — Next.js](../03-nextjs/) — Server Components and Server Actions.

---

## Content

| # | File | Description |
|---|---|---|
| 1 | [[api-layer-design]] | Axios Interceptors, Token Refresh Queue, OpenAPI codegen (Orval), React Query. |
| 2 | [[frontend-security]] | XSS, CSRF, Token Storage (HttpOnly Cookies), Content Security Policy (CSP). |
| 3 | [[microfrontends-monorepos|Micro-frontends & Monorepos]] | Turborepo, Nx, Module Federation, MFE integration patterns. |

---

## Learning Objectives

After completing this section, you should be able to:

- Build a production API layer with centralized authentication and error handling.
- Implement secure token storage and defend against XSS, CSRF, and clickjacking.
- Set up a Turborepo monorepo with shared packages.
- Evaluate whether micro-frontends are appropriate for a given team size and architecture.

---

## Related Sections

- [06 — Build Tools](../06-build-tools/) — CI/CD and deployment for the architectures defined here.
- [05 — Backend Engineering](../../05-backend-engineering/) — Backend APIs that the frontend API layer consumes.