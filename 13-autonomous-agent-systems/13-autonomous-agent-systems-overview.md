# 13 — Autonomous Agent Systems (Agentic Design)

> Chuyên đề thiết kế, kiến trúc và vận hành hệ thống AI Agent tự chủ — từ mô hình tư duy, giao thức MCP, kỹ năng điều phối, đến triển khai Production.

---

## 🗺️ Lộ Trình Học Tập (Roadmap)

```mermaid
graph TD
    F["01 Foundation<br/>Core Concepts & Goals"] --> M["02 Mental Model<br/>Agent Reasoning"]
    M --> A["03 Architecture<br/>ReAct, Planning & Memory"]
    A --> R["04 Rules<br/>Hard & Soft Constraints"]
    A --> S["05 Skills<br/>Tool Orchestration"]
    R --> E["06 Evaluation<br/>Evals & Rubrics"]
    S --> E
    E --> IMP["07 Implementation<br/>Practical Coding"]
    IMP --> WF["08 Advanced Workflows<br/>Swarms & Multi-Agents"]
    WF --> PROD["09 Production<br/>Reliability & Latency"]
    
    subgraph "Integrations & Protocols"
        MCP["11 MCP Protocol<br/>Tool Standardization"]
        OR["10 OpenRouter<br/>Model Gateways"]
        RAG["12 RAG for Agents<br/>Vector & Long-term Memory"]
        FW["13 Frameworks<br/>LangGraph, AutoGen"]
        INT["14 Runtime Internals<br/>CLI Engines"]
    end

    A -.-> MCP
    A -.-> RAG
    IMP -.-> FW
    PROD -.-> OR
```

---

## 📑 Danh Mục Nội Dung

### Giai Đoạn 1: Nền Tảng & Kiến Trúc Cốt Lõi
| # | Chủ đề | Tệp tài liệu | Tóm tắt |
|---|---|---|---|
| 01 | Foundation | [foundation.md](./01-foundation/foundation.md) | Bản chất hệ thống Agent: Mục tiêu (Goal), Công cụ (Skill), và Luật (Rule). |
| 02 | Mental Model | [mental-model.md](./02-mental-model/mental-model.md) | Mô hình tư duy: So sánh giữa Prompting truyền thống và Chu trình Agentic. |
| 03 | Architecture | [architecture.md](./03-architecture/architecture.md) | Kiến trúc tổng quan: Loop tư duy (ReAct, Plan-and-Solve), Memory và State. |
| 04 | Rules & Guardrails | [rules.md](./04-rules/rules.md) | Cơ chế thực thi quy tắc: Phân lớp Guardrail cứng và Guardrail mềm. |
| 05 | Skills Orchestration | [skills.md](./05-skills/skills.md) | Đóng gói kỹ năng, nguyên lý tiết kiệm Context và Progressive Disclosure. |

### Giai Đoạn 2: Kiểm Thử & Triển Khai Thực Tế
| # | Chủ đề | Tệp tài liệu | Tóm tắt |
|---|---|---|---|
| 06 | Evaluation (Eval) | [evaluation.md](./06-evaluation/evaluation.md) | Unit test cho AI: Xây dựng Rubric, Benchmark và Hill-climbing. |
| 07 | Implementation | [implementation.md](./07-implementation/implementation.md) | Hướng dẫn lập trình Agent thực tế với TypeScript / Python. |
| 08 | Advanced Workflows | [advanced-workflows.md](./08-advanced-workflows/advanced-workflows.md) | Điều phối đa agent (Multi-agent), chia việc song song và Native Swarm. |
| 09 | Production Engineering | [09-production.md](./09-production/09-production.md) | Vận hành thực tế: Quản trị chi phí token, chống trễ (latency), và observability. |

### Giai Đoạn 3: Giao Thức & Hệ Sinh Thái Mở Rộng
| # | Chủ đề | Tệp tài liệu | Tóm tắt |
|---|---|---|---|
| 10 | OpenRouter Integration | [openrouter.md](./10-openrouter-integration/openrouter.md) | Định tuyến đa mô hình (Multi-model fallback & cost optimization). |
| 11 | Model Context Protocol | [mcp.md](./11-mcp-protocol/mcp.md) | Chuẩn giao thức MCP: Kiến trúc Server-Client, Streamable HTTP & Stdio. |
| 12 | RAG for Agents | [rag.md](./12-rag-for-agents/rag.md) | Bộ nhớ dài hạn, Vector embeddings và chiến lược tìm kiếm ngữ cảnh. |
| 13 | Framework Integration | [frameworks.md](./13-framework-integration/frameworks.md) | So sánh LangGraph, CrewAI, AutoGen và khi nào nên tự viết runtime. |
| 14 | Runtime Internals | [internals.md](./14-opencode-internals/internals.md) | Khám phá bên trong cấu trúc CLI Agent và máy ảo thực thi. |

---

## 🔗 Liên Kết Nhanh
- Trở về trang chủ: [Engineering Knowledge Base](../13-autonomous-agent-systems-overview.md)
- Xem chỉ dẫn Agent Guidelines: [AGENTS.md](../AGENTS.md)
- Xem kỹ năng thực tế: [.agents/skills/](../.agents/skills/)
