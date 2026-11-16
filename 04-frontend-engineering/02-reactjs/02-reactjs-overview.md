---
title: "02 — ReactJS"
date: 2026-11-16
tags:
  - module/04-frontend-engineering
  - 02-reactjs/02-reactjs-overview
aliases:
  - 02-reactjs-overview
difficulty: Intermediate
status: Evergreen
module: "04-frontend-engineering"
---

# 02 — ReactJS

> Mastery of React beyond the basics. Focuses on rendering internals (Fiber), advanced component architecture, complex state management, and performance tuning for large-scale applications.

> [!NOTE]- Vietnamese Translation
> Làm chủ React vượt ra khỏi các khái niệm cơ bản. Tập trung vào cơ chế render bên dưới (Fiber), kiến trúc component nâng cao, quản lý state phức tạp và tối ưu hóa hiệu năng cho các ứng dụng quy mô lớn.

---

## Prerequisites

- [01 — Web Fundamentals](../01-web-fundamentals/) — JS Engine, Browser Rendering, TypeScript, Performance.

---

## Content

| # | File | Description |
|---|---|---|
| 1 | [[react-fiber-reconciliation|React Fiber & Reconciliation]] | Fiber architecture, 2-Phase Render, Time Slicing, Concurrent Rendering. |
| 2 | [[advanced-component-patterns]] | Compound Components, Render Props, Headless UI, Polymorphic Components. |
| 3 | [[state-management-patterns]] | Server vs Client State, Zustand, Jotai, Signals, React Query. |
| 4 | [[performance-tuning]] | Re-render mechanics, `React.memo`, Composition, Code Splitting, React Compiler. |

---

## Learning Objectives

After completing this section, you should be able to:

- Explain React's two-phase render model and how Fiber enables concurrent rendering.
- Design reusable component APIs using Compound, Headless, and Polymorphic patterns.
- Select the appropriate state management tool based on state category (server vs. client).
- Profile and optimize React re-render performance using DevTools and composition techniques.

---

## Related Sections

- [01 — Web Fundamentals](../01-web-fundamentals/) — Platform knowledge underpinning React's behavior.
- [03 — Next.js](../03-nextjs/) — Full-stack React framework built on these React fundamentals.
- [04 — Styling](../04-styling/) — Component styling approaches (Tailwind, CVA).