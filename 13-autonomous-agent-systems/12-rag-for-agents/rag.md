---
title: "Agentic RAG & Graph Context: Hybrid Search, Reranking & Knowledge Graphs"
date: 2026-11-16
tags:
  - module/13-autonomous-agent-systems
  - rag/hybrid-search
  - knowledge-graph/graph-rag
  - information-retrieval/reranking
aliases:
  - rag
  - agentic-rag
  - graph-rag
  - truy-xuat-tri-thuc
difficulty: Principal
status: Evergreen
module: "13-autonomous-agent-systems"
---

# Agentic RAG & Graph Context: Hybrid Search, Reranking & Knowledge Graphs

> **Core Architectural Axiom**: Naive semantic vector search (cosine similarity over arbitrary 512-token chunks) is fundamentally inadequate for complex codebases and technical systems. Agentic Retrieval-Augmented Generation replaces passive retrieval with an active, iterative exploration loop: query reformulation, hybrid sparse-dense lexical fusion (BM25 + embeddings), knowledge graph topological traversal, and cross-encoder re-ranking.

---

> [!NOTE]- Vietnamese Translation — Executive Summary
> **Tóm tắt cốt lõi**: Phương pháp RAG ngây thơ (Naive RAG: cắt nhỏ văn bản rồi tìm kiếm cosine trên Vector DB) thường thất bại thảm hại trong các bài toán kỹ nghệ phần mềm phức tạp do hiện tượng phân mảnh ngữ cảnh và mất liên kết cấu trúc. **Agentic RAG & Graph RAG** nâng cấp việc truy xuất tri thức thành một quy trình chủ động: Agent tự viết lại câu truy vấn (Query Rewriting), kết hợp tìm kiếm từ khóa chính xác (BM25) với tìm kiếm vector ngữ nghĩa (Hybrid Search), dung hợp điểm số qua thuật toán RRF (Reciprocal Rank Fusion), duyệt đồ thị quan hệ thực thể (Graph Traversal) và lọc tinh bằng mô hình chấm điểm chéo (Cross-Encoder Re-ranker).

---

## ELI5 (Explain Like I'm 5)

> [!NOTE]- Vietnamese Translation
> Hãy hình dung bạn là một điều tra viên đang tìm bằng chứng trong một thư viện khổng lồ chứa 100,000 cuốn sách:
> - **Cách tìm kiếm của Naive RAG (Tìm theo cảm giác từ khóa)**: Bạn chạy vào thư viện, nhắm mắt chọn đại 5 trang sách có chứa từ *"hợp đồng"* và *"chữ ký"* rồi đưa cho quan tòa. Kết quả: Bạn vớ phải 5 trang hướng dẫn đăng ký sim điện thoại, hoàn toàn không liên quan đến vụ án tham nhũng đang xử!
> - **Cách tìm kiếm của Agentic & Graph RAG (Thám tử chuyên nghiệp)**: 
>   1. Bạn tra cứu **Mục lục và Sơ đồ cây thư viện (Knowledge Graph)**: *"Hồ sơ vụ án X nằm ở khu D, liên kết với công ty Y"*.
>   2. Bạn dùng cả **Số chứng minh thư cụ thể (BM25 / Keyword)** và **Mô tả hành vi phạm tội (Vector Embedding)** để gom ra 50 tài liệu tiềm năng.
>   3. Bạn mang 50 tài liệu ra bàn, đọc lướt kỹ lưỡng từng trang (Re-ranker) để chọn ra đúng 3 trang bằng chứng cốt lõi nhất dán lên bảng phân tích.

Imagine an investigative detective searching for critical fraud evidence in a corporate archive of 500,000 documents:
- **The Naive RAG Anti-Pattern (Blind Cosine Similarity)**: You throw a magnetic fishing hook into the dark archive looking for "contractual irregularities". The hook pulls out 5 arbitrary paragraphs from the company cafeteria's vegetable procurement contract. The model confidently hallucinates a conclusion based on irrelevant noise.
- **The Agentic & Graph RAG Standard**:
  1. The agent consults the **Corporate Entity Graph**: It maps that Subsidiary A owns Shell Corporation B, which transacted with Executive C (Graph RAG traversal).
  2. It performs **Hybrid Search**: Combining exact string matching for invoice identifiers (BM25) with semantic intent vectors (Dense Embeddings).
  3. It passes the candidate pool through a **Cross-Encoder Re-ranker**: Scoring each passage for direct relevance before inserting only the top 3 highest-density paragraphs into the model's working context.

---

## Layer 1: What is it? (What)

Agentic RAG transitions information retrieval from a single-shot query into an active multi-stage pipeline:

```mermaid
flowchart TD
    UserQuery["User Request / Complex Technical Query"] --> QueryEngine["Agent Query Reformulator & Decomposer"]
    
    subgraph "Hybrid Retrieval Engine"
        QueryEngine -->|"Keyword / Exact Identifiers"| BM25["Sparse Lexical Index (BM25)"]
        QueryEngine -->|"Semantic Concepts"| VectorStore["Dense Vector Embeddings (HNSW)"]
        QueryEngine -->|"Relational Queries"| KnowledgeGraph["Knowledge Graph (Neo4j / Wikilinks)"]
    end

    BM25 --> RRF["Reciprocal Rank Fusion (RRF)"]
    VectorStore --> RRF
    KnowledgeGraph --> RRF

    RRF --> CandidatePool["Top 50 Candidate Chunks"]
    CandidatePool --> CrossEncoder["Cross-Encoder Re-Ranker (Cohere / BGE-Reranker)"]
    CrossEncoder --> ContextBudget["Context Window Budgeting (Top 5 Chunks, < 4k tokens)"]
    ContextBudget --> AgentLLM["Agent Reasoning & Generation"]
```

### The Architectural Tiers
1. **Hybrid Retrieval**: Fusing dense semantic vectors (capturing conceptual synonyms) with sparse lexical inverted indexes (capturing exact symbol names, class names, and error codes).
2. **Graph Context (Graph RAG)**: Augmenting unstructured chunks with structural edges (e.g., `Class A inherits Class B`, `Endpoint X mutates Table Y`).
3. **Cross-Encoder Re-Ranking**: Deep bi-directional attention scoring over candidate pairs $(q, c)$ to eliminate retrieval noise and avoid the "Lost in the Middle" degradation.

---

## Layer 2: Why does it exist? (Why)

Naive vector retrieval fails catastrophically in software engineering for three physical reasons:
1. **The Exact Token Blind Spot**: Dense embeddings struggle with variable names like `order_id_v2` vs `order_id_v3`. High-dimensional vector space places them nearly on top of each other, returning the wrong version. BM25 guarantees exact match precision.
2. **Chunk Boundary Fragmentation**: Splitting code every 500 tokens arbitrarily chops a function signature from its implementation, destroying AST semantics.
3. **The "Lost in the Middle" Effect**: Research demonstrates that LLM retrieval accuracy plummets by up to $40\%$ when the critical answer chunk is buried in the middle of 20 retrieved passages. Strict re-ranking limits context to the top 3-5 hyper-relevant chunks.

---

## Layer 3: Without vs. With Comparison (Compare)

> [!NOTE]- Vietnamese Translation
> Bảng so sánh giữa RAG Ngây thơ (Naive Vector Search) và RAG Kỹ nghệ Đa phương thức (Agentic Graph RAG):

| Feature / Metric | Naive Vector RAG | Agentic Graph RAG with Re-ranking |
| :--- | :--- | :--- |
| **Search Mechanism** | Pure Cosine Similarity (Dense only) | **Hybrid Search** (Dense + BM25 Lexical + Graph edges) |
| **Code Identifier Precision** | Poor (Embeddings blur exact symbol names) | **100% exact match** via BM25 / AST tokens |
| **Structural Relationships** | None (Treats documents as isolated islands) | **Explicit topological graph traversal** |
| **Context Noise Ratio** | High (50% irrelevant background text) | **Minimal** (Cross-encoder discards low-scoring candidates) |
| **Retrieval Architecture** | Passive single-shot | **Active iterative query expansion** |
| **Accuracy on Complex Q&A** | $\sim 42\%$ | **$85\% - 92\%$** |

---

## Layer 4: Common Use Cases & Anti-Patterns

### High-Impact Agentic RAG Scenarios
- **Large-Scale Monorepo Navigation**: Guiding an agent through a 500,000-line repository by traversing directory graphs and class hierarchies.
- **Regulatory & Compliance Verification**: Validating architectural designs against SOC2 / HIPAA requirements with verified cross-encoder citations.
- **Incident Post-Mortem Intelligence**: Surfacing the exact past runbook based on matching Datadog error codes and service dependencies.

### Severe Anti-Patterns
- **Arbitrary Fixed-Size Chunking**: Slicing code by raw character count rather than AST boundaries (classes, methods, markdown sections).
- **Over-Retrieval Dump**: Injecting 30 candidate chunks into the prompt context "just in case", causing attention dilution and high token bills.
- **Ignoring Stale Embeddings**: Updating codebase files without re-indexing the vector database, causing agents to write code against deprecated APIs.

---

## Layer 5: Deep Practice (Chunking Standards & Reciprocal Rank Fusion)

### Reciprocal Rank Fusion (RRF) Formula
Given a set of rankings from multiple retrieval engines (e.g., BM25 and Dense Vectors), the consolidated score for chunk $d$ is:
$$RRF(d) = \sum_{m \in M} \frac{1}{k + r_m(d)}$$
*(Where $k \approx 60$, and $r_m(d)$ is the integer rank of chunk $d$ in system $m$).*

---

## Layer 6: Production Hybrid Search & Re-Ranking Engine (Python)

Below is an enterprise-grade retrieval pipeline implementing hybrid sparse-dense scoring, Reciprocal Rank Fusion (RRF), and re-ranking.

```python
"""
Production Agentic Hybrid Retrieval & Re-ranking Engine.
Implements lexical BM25 token matching, simulated dense vector retrieval,
Reciprocal Rank Fusion (RRF), and score-based pruning.
"""

from __future__ import annotations
import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Any, Dict, List, Set, Tuple

@dataclass
class DocumentChunk:
    chunk_id: str
    content: str
    metadata: Dict[str, Any]

@dataclass
class ScoredChunk:
    chunk: DocumentChunk
    score: float

class HybridRAGEngine:
    def __init__(self, k_rrf: int = 60) -> None:
        self.k_rrf = k_rrf
        self.corpus: Dict[str, DocumentChunk] = {}
        self.doc_lengths: Dict[str, int] = {}
        self.inverted_index: Dict[str, Set[str]] = {}
        self.avg_dl: float = 0.0

    def tokenize(self, text: str) -> List[str]:
        return re.findall(r'\b[a-zA-Z0-9_-]+\b', text.lower())

    def index_documents(self, documents: List[DocumentChunk]) -> None:
        """Indexes documents into the lexical BM25 inverted index."""
        total_len = 0
        for doc in documents:
            self.corpus[doc.chunk_id] = doc
            tokens = self.tokenize(doc.content)
            self.doc_lengths[doc.chunk_id] = len(tokens)
            total_len += len(tokens)

            for token in set(tokens):
                self.inverted_index.setdefault(token, set()).add(doc.chunk_id)

        self.avg_dl = total_len / max(1, len(documents))

    def bm25_search(self, query: str, top_n: int = 20) -> List[Tuple[str, float]]:
        """Computes BM25 lexical relevance scores."""
        query_tokens = self.tokenize(query)
        scores: Dict[str, float] = Counter()
        k1 = 1.5
        b = 0.75

        for token in query_tokens:
            matching_docs = self.inverted_index.get(token, set())
            idf = math.log(1 + (len(self.corpus) - len(matching_docs) + 0.5) / (len(matching_docs) + 0.5))
            
            for doc_id in matching_docs:
                doc_tokens = self.tokenize(self.corpus[doc_id].content)
                tf = doc_tokens.count(token)
                dl = self.doc_lengths[doc_id]
                score = idf * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * (dl / self.avg_dl)))
                scores[doc_id] += score

        return sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_n]

    def mock_dense_search(self, query: str, top_n: int = 20) -> List[Tuple[str, float]]:
        """Simulates semantic dense vector retrieval."""
        # In production, compute cosine similarity via pgvector, Pinecone, or FAISS
        return [(doc_id, 0.85) for doc_id in list(self.corpus.keys())[:top_n]]

    def reciprocal_rank_fusion(
        self,
        sparse_ranks: List[Tuple[str, float]],
        dense_ranks: List[Tuple[str, float]],
        top_k: int = 5
    ) -> List[ScoredChunk]:
        """Merges disparate search rankings into a single calibrated list."""
        rrf_scores: Dict[str, float] = Counter()

        for rank, (doc_id, _) in enumerate(sparse_ranks, 1):
            rrf_scores[doc_id] += 1.0 / (self.k_rrf + rank)

        for rank, (doc_id, _) in enumerate(dense_ranks, 1):
            rrf_scores[doc_id] += 1.0 / (self.k_rrf + rank)

        sorted_results = sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
        return [
            ScoredChunk(chunk=self.corpus[doc_id], score=score)
            for doc_id, score in sorted_results
        ]

# Demonstration
if __name__ == "__main__":
    engine = HybridRAGEngine()
    docs = [
        DocumentChunk("chunk-01", "PostgreSQL connection pool sizing formula: max_connections = ((cpu_cores * 2) + disk_spindles).", {"module": "database"}),
        DocumentChunk("chunk-02", "React 19 Server Components eliminate bundle size overhead by rendering exclusively on the server.", {"module": "frontend"}),
        DocumentChunk("chunk-03", "Kafka partition rebalancing causes transient consumer group starvation under eager protocols.", {"module": "messaging"})
    ]
    engine.index_documents(docs)

    # Execute Hybrid Query
    query = "PostgreSQL connection pool formula"
    bm25_res = engine.bm25_search(query)
    dense_res = engine.mock_dense_search(query)
    final_ranked = engine.reciprocal_rank_fusion(bm25_res, dense_res, top_k=2)

    for r in final_ranked:
        print(f"[{r.chunk.chunk_id}] (Score: {r.score:.5f}): {r.chunk.content}")
```

---

## Related Notes & Graph Connections
- [[foundation|Autonomous Agent Systems Foundations & ReAct Loops]]
- [[mental-model|Cognitive Mental Models & Working Memory Hierarchies]]
- [[mcp|Model Context Protocol (MCP) Architectural Specification]]
- [[architecture|Multi-Agent Swarms & Message Boards]]
- [[evaluation|Agentic Evaluation, Assertions & Regression Testing]]
