---
title: "Multi-MCP Integration Architecture: Overleaf, Trello, GitHub"
date: 2026-11-15
tags:
  - mcp/overleaf
  - mcp/trello
  - agile/scrum
  - architecture/s3-upload
difficulty: Intermediate
status: Evergreen
module: "14-daily-learning"
---

# Multi-MCP Integration Architecture: Overleaf, Trello, GitHub

> **Executive Overview**: Automated academic document reconciliation via Overleaf MCP, disciplined Agile backlog governance via Trello MCP, and high-throughput S3 Presigned URL direct upload architecture.

---

<details>
<summary>Vietnamese Translation — Metadata & Summary</summary>
<br>

- **Ngày ghi chép**: 2026-11-15
- **Chủ đề chính**: Tự động hóa tài liệu học thuật (Overleaf), Quản trị đồ án Agile/Scrum (Trello), Đồng bộ GitHub
- **Trạng thái**: Hoàn tất (#status/completed)

</details>

---

## I. Overleaf MCP Integration (@aloth/olcli)

During morning operations, Antigravity integrated with Overleaf to automate scientific documentation auditing:
- **Authentication Mechanism**: Session cookie injection (`OVERLEAF_SESSION`) allowing authenticated bi-directional sync without persisting raw account credentials.
- **Operational Deployments**:
  - Reconciled Software Requirements Specifications (SRS) against live website implementations.
  - Automatically flagged discrepancies between formal system architecture and real-world backend/frontend behaviors.
  - Re-rendered and validated PlantUML activity diagrams (`.puml`) directly into compilation pipelines.

---

## II. Agile Backlog Governance via Trello MCP

During midday sprints, the project established bidirectional task orchestration via Trello MCP:

### A. Strict Task Naming Conventions
Every card in Trello was standardized under formal taxonomy:
```text
[MODULE_CODE-NUMBER] [TASK_TYPE]: Concise Action Description
Examples:
- [BE-75] [FEAT]: Generate S3 Presigned URL API for submission assets
- [FE-77] [INTEG]: Direct-to-S3 audio file uploader in student portal
- [OPS-46] [CONFIG]: CORS and Lifecycle policy enforcement on S3 bucket
```

### B. Bidirectional GitHub Issues and Trello Synchronization
- Cross-linked GitHub PRs to Trello Card IDs: Merging a PR automatically triggers status transitions on Trello boards.
- Enforced chronological renumbering to eliminate ID collisions across parallel developers.

---

## III. High-Throughput S3 Presigned URL Upload Architecture

Designed and integrated into the sprint backlog was the **Direct-to-S3 Presigned URL Upload Flow**:

```mermaid
sequenceDiagram
    autonumber
    actor Client as Web / Mobile Client
    participant API as Backend API (Spring / Node)
    participant S3 as AWS S3 Object Storage

    Client->>API: 1. POST /api/v1/uploads/presign (filename, size, mimeType)
    Note over API: Validate JWT, check MIME whitelist, verify user quota
    API->>S3: 2. Generate Presigned PUT URL (Expires in 15 mins)
    S3-->>API: 3. Return signed URL + required headers
    API-->>Client: 4. { uploadUrl, key, expiresAt }
    
    Client->>S3: 5. PUT /key with raw binary payload
    Note over Client,S3: Direct upload bypasses backend RAM completely
    S3-->>Client: 6. 200 OK (ETag header)
    
    Client->>API: 7. POST /api/v1/submissions (key, metadata)
    Note over API: Confirm object existence via S3 HeadObject API
    API-->>Client: 8. Submission Confirmed
```

> [!TIP]
> **Core Architectural Benefit**: Bypassing backend application servers during multi-gigabyte file transfers eliminates socket pool exhaustion and preserves application worker threads for transactional API traffic.

---

## Related Knowledge Hubs & Concept Graph

- [[01-fundamentals/01-fundamentals-overview|01 — Fundamentals Overview]]
- [[08-cloud-engineering/08-cloud-engineering-overview|08 — Cloud Engineering Overview]]
- [[13-autonomous-agent-systems/13-autonomous-agent-systems-overview|13 — Autonomous Agent Systems Overview]]
- [[14-daily-learning/14-daily-learning-overview|14 — Daily Learning Hub]]
