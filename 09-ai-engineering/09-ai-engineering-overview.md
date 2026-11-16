---
title: "09 — AI Engineering"
date: 2026-11-16
tags:
  - module/09-ai-engineering
  - overview/09-ai-engineering-overview
aliases:
  - 09-ai-engineering-overview
difficulty: Intermediate
status: Evergreen
module: "09-ai-engineering"
---

# 09 — AI Engineering

> Learning path cho **AI Engineer** — từ ML fundamentals đến LLM, RAG, và MLOps.

---

## Roadmap

```mermaid
graph TD
    ML["01 ML Fundamentals<br/>Concepts, Preprocessing, Evaluation"] --> DL["02 Deep Learning<br/>Neural Networks, NLP, CV"]
    DL --> LLM["03 LLM Engineering<br/>Fundamentals, Prompting, RAG, Fine-tuning, Agents"]
    LLM --> MLOPS["04 MLOps<br/>Pipeline, Serving, Monitoring"]
    MLOPS --> INT["05 AI Integration<br/>API Design, Vector DB, Production"]

    style ML fill:#4CAF50,color:#fff
    style DL fill:#2196F3,color:#fff
    style LLM fill:#FF9800,color:#fff
    style MLOPS fill:#9C27B0,color:#fff
    style INT fill:#F44336,color:#fff
```

---

## Prerequisites

- [[README|01 — Fundamentals]] — Python, Math basics.
- [[03-technologies-overview|03 — Technologies]] — Python data libraries and Docker.

---

## Nội dung

| Subsection | Files | Mô tả |
|---|---|---|
| [01 ML Fundamentals](./01-ml-fundamentals/) | Concepts, Preprocessing, Evaluation | Supervised/Unsupervised/RL, Feature engineering |
| [02 Deep Learning & Computer Vision](./02-deep-learning/) | [[speckle-filtering|SAR Speckle Filtering]], CNNs, ViT | Architectures, Remote Sensing, Image Despeckling |
| [03 LLM Engineering](./03-llm-engineering/) | Fundamentals, Prompting, RAG, Fine-tuning, Agents | Large Language Model mastery |
| [04 MLOps](./04-mlops/) | Pipeline, Serving, Monitoring, Experiment tracking | ML operations & deployment |
| [05 AI Integration](./05-ai-integration/) | API design, Vector databases, Production | AI in production systems |

### Chuyên đề Computer Vision & Viễn thám (Remote Sensing)
- **[[speckle-filtering|SAR Speckle Noise & Despeckling Filter Taxonomy]]**: Khảo cứu toàn diện 10 bộ lọc nhiễu đốm hạt radar SAR (Mean, Median, Lee, Refined Lee, Frost, Kuan, Gamma-MAP, SRAD, Wavelet, SAR-BM3D).

---

## Related Sections

- [[06-data-engineering-overview|06 — Data Engineering]] — Data pipelines for ML.
- [[13-autonomous-agent-systems-overview|13 — Autonomous Agent Systems]] — Advanced agentic architectures & MCP.
- [[09-ai-engineering-overview|Trang chủ]] — Engineering Knowledge Base.