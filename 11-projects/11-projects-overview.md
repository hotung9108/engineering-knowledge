---
title: "11 - Projects (Real-world Implementations)"
date: 2026-11-16
tags:
  - module/11-projects
  - overview/11-projects-overview
aliases:
  - 11-projects-overview
difficulty: Intermediate
status: Evergreen
module: "11-projects"
---

# 11 - Projects (Real-world Implementations)

> [!NOTE]- Vietnamese Translation
> **Tóm tắt**: Lý thuyết sẽ mãi là lý thuyết nếu không được áp dụng vào thực tế. Thư mục này (và repo tương ứng) chứa mã nguồn của các dự án thực tế, nơi kết hợp toàn bộ các kiến thức từ `01-fundamentals` đến `10-soft-skills` để xây dựng nên các sản phẩm hoàn chỉnh.

> **Summary**: Theory remains theory until it is applied in practice. This directory (and its corresponding repository) contains the source code for real-world projects, synthesizing all the knowledge from `01-fundamentals` through `10-soft-skills` to build complete, production-ready applications.

---

## Purpose of this Directory

This directory serves as the **Implementation Layer** of the engineering-knowledge repository. While previous directories focus on concepts, architectures, and deep-dive theories, this section is dedicated to pure, hands-on coding. 

These projects are designed to demonstrate how to properly structure a codebase, implement clean architecture, integrate databases, secure APIs, and deploy a system using CI/CD pipelines.

---

## Active Projects & Case Studies

| Dự án | Ngăn xếp công nghệ | Mô tả |
|---|---|---|
| [ai-restaurant-recommender](./ai-restaurant-recommender/) | Python + FastAPI + React + Data Pipeline | Hệ thống gợi ý nhà hàng thông minh ứng dụng Machine Learning/NLP. |
| [owl-movie-website](./owl-movie-website/) | Airflow + Docker + Python Crawler + Warehouse | Nền tảng dữ liệu phim: Data ingestion, data pipeline, ETL và data warehousing. |
| [aws-hands-on](./aws-hands-on/) | AWS + Terraform + Docker | Bài thực hành triển khai và tối ưu hóa hạ tầng đám mây AWS. |

---

## Related Sections

- [[05-backend-engineering-overview|05 — Backend Engineering]] — Backend architecture applied in these projects.
- [[12-code-templates-overview|12 — Code Templates]] — Reusable boilerplates.
- [[11-projects-overview|Trang chủ]] — Engineering Knowledge Base.

---

## How to Use

Each project inside this directory will have its own dedicated `README.md` detailing:
- The system architecture and technology stack.
- Setup instructions (`docker-compose up`, local dev environment).
- API Documentation and testing guidelines.
- Explanations of how specific theoretical concepts (e.g., Caching, Circuit Breakers, CQRS) were implemented in the code.

> **Note**: To keep the main knowledge repository clean, large codebases may be hosted in separate GitHub repositories and linked here as **Git Submodules**.