---
title: "Cross-Workspace Antigravity Historical Synthesis & Project Knowledge"
date: 2026-11-15
tags:
  - daily-learning/synthesis
  - antigravity/ecosystem
  - architecture/monorepo
difficulty: Intermediate
status: Evergreen
module: "14-daily-learning"
---

# Cross-Workspace Antigravity Historical Synthesis & Project Knowledge

> **Comprehensive Audit & Architectural Catalog of Antigravity Sessions across Machine Workspaces**

---

<details>
<summary>Vietnamese Translation</summary>
<br>

Tài liệu này tổng hợp toàn bộ lịch sử các phiên làm việc của AI Agent (Antigravity CLI / AGY) được trích xuất trực tiếp từ kho lưu trữ `~/.gemini/antigravity-cli/brain/` (hơn 126 phiên làm việc). Báo cáo phân loại chi tiết theo từng dự án (Workspace), kiến trúc kỹ thuật, luồng nghiệp vụ (Business logic), giải pháp kỹ thuật cốt lõi và các bài học kinh nghiệm (Lessons learned).

</details>

---

## I. Workspace Ecosystem Overview

```mermaid
graph TD
    AGY["Antigravity Central Hub<br/>(~/.gemini/antigravity-cli/brain)"]
    
    W1["1. EnglishHub LMS<br/>(D:/Codin/utc-code/.../EnglishHub)"]
    W2["2. Enterprise Logistics & DTNN<br/>(D:/Codin/work/project)"]
    W3["3. SAR Satellite Oil Spill Detection<br/>(NASA Crawler & Image Processing)"]
    W4["4. Adaptive Dev Mentor<br/>(D:/Codin/projects/Adaptive-mentor)"]
    W5["5. CV Automation Engine<br/>(D:/Codin/projects/CV-project)"]
    W6["6. Engineering Knowledge Base<br/>(D:/Codin/projects/engineering-knowledge)"]

    AGY --> W1
    AGY --> W2
    AGY --> W3
    AGY --> W4
    AGY --> W5
    AGY --> W6
```

---

## II. EnglishHub LMS & Automated Assessment Platform

### A. Context & Scope
- **Workspaces**: `D:\Codin\utc-code\HK4_1\Project1\EnglishHub` & `BTL_TEST\EnglishHub-KiemThuPhanMem-20261027`
- **Key Sessions**: `83317a4e`, `9a62d9b5`, `1aebcb35`, `8ae5b39a`, `98f9d994`, `a82f97ea`, `ceff8fac`, `c73a797d`, `e0cfa33f`, `e613ef1d`, `f1d50e0d`, `dabb2aad` (~35 sessions).
- **Domain**: Comprehensive Learning Management System (LMS) for English learning and automated IELTS band scoring (Listening, Reading, Writing, Speaking).

<details>
<summary>Vietnamese Translation</summary>
<br>

Hệ thống quản lý trung tâm Anh ngữ toàn diện tích hợp AI chấm điểm 4 kỹ năng IELTS, gồm 35 Use Case, 5 nhóm Actor (Admin, Teacher, Student, Guest, AI Service), hệ thống báo cáo khóa luận/tốt nghiệp LaTeX đồng bộ thời gian thực với Overleaf, và quy trình quản trị Sprint chuẩn Agile qua Trello MCP.

</details>

### B. Core Technical Achievements & Patterns
1. **Full-Spectrum IELTS Grading Engine**:
   - **Writing**: Automated rubric-based scoring evaluating Coherence & Cohesion, Lexical Resource, Grammatical Range & Accuracy, and Task Achievement.
   - **Speaking**: S3 presigned URL flow for direct audio recording upload, integrated with FFmpeg audio processing guards and speech-to-text scoring microservices.
   - **Reading & Listening**: Timed exam simulators with instant evaluation and detailed answer explanation keys.
2. **MCP-Driven Workflow Automation**:
   - **Trello MCP**: Managed Sprint backlogs (`BE-75`, `FE-77`, `FE-78`, `OPS-41`, `OPS-42`, `OPS-45`), standardized task naming, renumbered chronological user stories, and mapped cards with GitHub issues.
   - **Overleaf MCP**: Live bi-directional sync with LaTeX coursework reports (`final_2`), automated compilation, visual alignment of PlantUML Activity Diagrams with system SRS, and table layout audits.
3. **Rigorous Quality & DevOps Infrastructure**:
   - Automated testing suite with 100 verified end-to-end test cases (Selenium & Postman).
   - Docker CI/CD pipelines featuring multi-stage builds, cache-optimized layer pulling, SPA routing fallback guards (`OPS-41`), and audio worker health checks (`OPS-42`).

---

## III. Enterprise Logistics & DTNN Warehouse Platform

### A. Context & Scope
- **Workspaces**: `D:\Codin\work\project` (`dtnn-be`, `dtnn-fe`, `mock-project`)
- **Key Sessions**: `0f296c59`, `109375ff`, `388ad299`, `8c8528c3`, `921b6450`, `b4f62ec1`, `c2a9d3b6`, `8806d017`, `9c1cfb13`, `d9338842`, `0c14cbe8`, `c090cbf2` (~25 sessions).
- **Domain**: High-scale national reserve, logistics, and inventory management platform (Dự Trữ Nhà Nước - DTNN).

<details>
<summary>Vietnamese Translation</summary>
<br>

Hệ thống quản lý kho, logistics và kế toán vật tư dự trữ quốc gia quy mô lớn. Đặc trưng bởi xử lý giao dịch dữ liệu phân cấp sâu (Parent-Child hierarchy), tính toán tổng hợp tự động (Rollup sum), đồng bộ dữ liệu giao dịch bất đồng bộ qua JobRunr, và thiết lập hàng rào bảo mật nghiêm ngặt ngăn ngừa rò rỉ mã nguồn khi làm việc với AI Agent.

</details>

### B. Core Technical Achievements & Patterns
1. **High-Throughput Asynchronous Processing**:
   - Migrated transactional sync pipelines to **JobRunr** worker architecture with explicit transactional boundaries, decoupling heavy ETL from HTTP request cycles.
   - Built robust handling for nested tabular models: `INT_TRANSACTION_HEADER` and `INT_TRANSACTION_LINE` with dynamic null-envelope mapping.
2. **Metadata-Driven Hierarchical Architecture**:
   - Implemented dynamic recursive parent-child tree structures with automatic rollup summations across deep nested categories.
   - Built custom Apache POI Excel export/import utilities with memory-efficient streaming, security filters, and 403 role-bypass configurations.
3. **Enterprise AI Security & Data Leak Prevention (`c090cbf2`)**:
   - Engineered strict network egress guards, environment variable isolation, and context minimization rules (`blind coding`) to guarantee that sensitive enterprise schemas, tokens, and proprietary logic never leave the local boundary.

---

## IV. SAR Satellite Oil Spill Detection & Visual Studio

### A. Context & Scope
- **Key Sessions**: `c6d4edf6`, `92dbaeba`, `24a1eb50`, `84fd6ac3`
- **Domain**: Computer Vision, Satellite Remote Sensing, and Automated Oil Spill Detection from SAR (Synthetic Aperture Radar) imagery (Đề tài 18 BTL Xử Lý Ảnh).

<details>
<summary>Vietnamese Translation</summary>
<br>

Dự án nghiên cứu và phát triển hệ thống phát hiện vết tràn dầu trên biển từ ảnh vệ tinh radar khẩu độ tổng hợp (SAR). Tích hợp pipeline tiền xử lý ảnh nâng cao, thuật toán phân đoạn hình thái học, mô hình Deep Learning (MLConvTrans), hệ thống tự động cào ảnh NASA, và Web Studio trực quan hóa bản đồ không gian địa lý.

</details>

### B. Core Technical Achievements & Patterns
1. **Multi-Agent Research & Verification Team (`.agents/agents/`)**:
   - `tv2_theory_verifier`: Validated mathematical formulas for radar backscatter coefficient and speckle noise models.
   - `tv3_algo_segmentation`: Implemented and benchmarked Lee/Frost speckle filtering and adaptive Otsu thresholding.
   - `tv4_algo_morph_features`: Extracted geometrical features (elongation, complexity, area ratio) to filter out look-alikes.
   - `tv5_data_experiments`: Ran benchmark comparisons between custom NumPy implementations and standard library baselines.
2. **End-to-End Processing & Visualization Pipeline**:
   - Automated crawler pipeline fetching Sentinel-1 / NASA SAR dataset products.
   - Interactive GIS Web Studio rendering detected spill clusters over high-resolution satellite map tiles.

---

## V. Adaptive Dev Mentor & Workspace via MCP

### A. Context & Scope
- **Workspace**: `D:\Codin\projects\Adaptive-mentor`
- **Key Session**: `e5257a64`
- **Domain**: AI-Powered Adaptive Developer Mentoring & Spaced Repetition System.

<details>
<summary>Vietnamese Translation</summary>
<br>

Nền tảng cố vấn phát triển phần mềm thông minh ứng dụng thuật toán lặp lại ngắt quãng (FSRS) và phương pháp đối thoại Socratic. Kiến trúc Polyglot Monorepo hiện đại phân tách rõ ràng giữa backend xử lý DAG và frontend trực quan hóa React Flow.

</details>

### B. Core Technical Achievements & Patterns
- **Backend**: Python 3.11+ using `uv`, FastAPI, SQLAlchemy 2.0 Async, PostgreSQL 16 (pgvector), Redis 7, and ARQ background job worker.
- **Frontend**: Next.js 14 App Router, TypeScript strict mode, Shadcn UI, Zustand, and React Flow (`@xyflow/react`) for DAG skill tree navigation.
- **Security & Governance**: Hardware-grade AES-256-GCM token encryption, NFR-3.1 Secret Redactor, and pure Python FSRS domain engines.

---

## VI. CV Automation & Talent Extraction Engine

### A. Context & Scope
- **Workspace**: `D:\Codin\projects\CV-project`
- **Key Session**: `20737251`
- **Domain**: Automated CV Parsing, Candidate Qualification Matching, and Profile Synchronization.

<details>
<summary>Vietnamese Translation</summary>
<br>

Hệ sinh thái phân tích hồ sơ ứng viên tự động, trích xuất kỹ năng bằng NLP/LLM, đối soát yêu cầu tuyển dụng và đồng bộ dữ liệu đa kênh thông qua giao thức MCP.

</details>

---

## VII. Cross-Workspace Engineering Synergies

| Capability / Technique | Originated In | Standardized & Integrated Into |
| :--- | :--- | :--- |
| **Bilingual Dual-Language `<details>`** | `engineering-knowledge` | Project-wide standard across all modules |
| **Official MCP Protocol (HTTP/Streamable)** | `Adaptive-mentor` & `EnglishHub` | Global config (`~/.gemini/config/mcp_config.json`) & Obsidian MCP |
| **Strict AI Security & Blind Coding** | `work/project` (`c090cbf2`) | AGY Guardrails & `.gitignore` hygiene |
| **Multi-Agent Specialist Swarm** | `SAR Oil Spill` (`24a1eb50`) | Standard `.agents/` team patterns |
| **Agile Sprint & Overleaf TeX Pipelines** | `EnglishHub` | Automated academic and project management workflows |

---

## Related Knowledge Hubs & Concept Graph

- [[01-fundamentals/01-fundamentals-overview|01 — Fundamentals Overview]]
- [[02-concepts/02-concepts-overview|02 — Architecture Concepts Overview]]
- [[13-autonomous-agent-systems/13-autonomous-agent-systems-overview|13 — Autonomous Agent Systems Overview]]
- [[14-daily-learning/14-daily-learning-overview|14 — Daily Learning Hub]]
