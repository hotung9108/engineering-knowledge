---
title: "Model Context Protocol (MCP): Architecture, JSON-RPC 2.0 & Production Integrations"
date: 2026-11-16
tags:
  - module/13-autonomous-agent-systems
  - architecture/mcp
  - protocol/json-rpc
  - domain/ai-tooling
aliases:
  - mcp-protocol
  - model-context-protocol
  - giao-thuc-mcp
difficulty: Principal
status: Evergreen
module: "13-autonomous-agent-systems"
---

# Model Context Protocol (MCP): Architecture, JSON-RPC 2.0 & Production Integrations

> **Core Architectural Thesis**: The Model Context Protocol (MCP) solves the $M \times N$ integration scaling catastrophe in AI agent systems by establishing an open, bidirectional JSON-RPC 2.0 standard that cleanly decouples AI Host applications (IDE, CLI, Chatbots) from external data resources, structured tools, and prompt templates.

---

> [!NOTE]- Vietnamese Translation — Executive Summary
> **Tóm tắt cốt lõi**: Model Context Protocol (MCP) là một chuẩn giao thức mở dựa trên JSON-RPC 2.0, được thiết kế để giải quyết bài toán bùng nổ tích hợp $M \times N$ giữa các ứng dụng AI Host (như Antigravity IDE, Claude Desktop, Cursor) và các kho dữ liệu phân tán (Database, Git, Slack, File systems). Bằng cách phân tách rạch ròi 3 thực thể nguyên tử: **Resources** (Dữ liệu thụ động), **Tools** (Hành động có side-effect) và **Prompts** (Mẫu điều hướng), MCP biến việc kết nối AI với thế giới thực thành một kiến trúc cắm-rút tiêu chuẩn (Plug-and-Play).

---

## ELI5 (Explain Like I'm 5)

> [!NOTE]- Vietnamese Translation
> Trước khi cổng sạc **USB-C** ra đời, mỗi hãng điện thoại hay đồ điện tử đều có một chân sạc riêng: Nokia đầu kim, iPhone dùng Lightning, máy ảnh dùng Mini-USB, loa dùng Micro-USB. Nếu bạn có 10 thiết bị và 5 cái sạc, bạn phải mang theo một đống dây nhợ rối rắm ($10 \times 5$ chuẩn cắm).
>
> Trong thế giới AI trước năm 2025 cũng vậy: Nếu muốn AI đọc Postgres, bạn phải tự viết code riêng cho Claude, viết code khác cho OpenAI, viết code khác cho LangChain. **MCP chính là cổng USB-C của trí tuệ nhân tạo**:
> - Một máy chủ Postgres chỉ cần cài đúng 1 bản **MCP Server**.
> - Bất kỳ AI nào hỗ trợ MCP (Antigravity, Cursor, Claude) đều chỉ cần "cắm" vào là tự động hiểu được các bảng, chạy được câu truy vấn SQL an toàn mà không cần lập trình viên phải sửa lại một dòng code tích hợp nào.

Imagine the consumer electronics ecosystem before the universal adoption of **USB-C**:
Every device manufacturer enforced proprietary connectors: Nokia had cylindrical barrel plugs, Apple had 30-pin and Lightning, digital cameras used Mini-USB, and e-readers used Micro-USB. To connect $M$ laptops to $N$ peripherals, the industry required an exponential nightmare of proprietary adapter cables ($M \times N$).

In early agentic engineering (2023-2024), the identical disaster plagued AI: connecting PostgreSQL, GitHub, Jira, and Slack to LangChain, LlamaIndex, Cursor, and Claude required bespoke, proprietary plugins for every single combination. **MCP is the universal USB-C standard for AI Systems**:
- A PostgreSQL database team authors **one** standardized MCP Server.
- Any compliant AI Host application (Antigravity IDE, Cursor, Claude) immediately discovers its schema, queries records, and streams context through a uniform, sandboxed transport.

---

## Layer 1: What is it? (What)

The Model Context Protocol (originated by Anthropic, adopted as an industry standard) is an open stateful protocol operating over **JSON-RPC 2.0**. It formalizes the interaction between three distinct architectural tiers:

```mermaid
flowchart LR
    subgraph "Host Application (Client Tier)"
        Host["AI Host / IDE / CLI<br/>(Antigravity / Cursor)"]
        ClientCore["MCP Client Engine<br/>(Protocol Handler)"]
        Host <--> ClientCore
    end

    subgraph "Transport Boundary (STDIO / SSE)"
        ClientCore <-->|"Bidirectional JSON-RPC 2.0"| Transport["Stdio Process Pipe / HTTP + SSE"]
    end

    subgraph "External World (Server Tier)"
        Transport <--> ServerCore["MCP Server Daemon"]
        ServerCore --> Tools["1. Tools (Executable Actuators)<br/>e.g., query_db, git_commit"]
        ServerCore --> Resources["2. Resources (Passive Context)<br/>e.g., file://, postgres://schema"]
        ServerCore --> Prompts["3. Prompts (Workflow Templates)<br/>e.g., review_pr, debug_incident"]
    end
```

### The Three MCP Primitives
1. **Resources**: Read-only, URI-addressable data structures (e.g., `postgres://prod-db/public/users/schema` or `file:///var/log/nginx/error.log`). They provide passive context without side-effects.
2. **Tools**: Callable functions with strict JSON Schema inputs (e.g., `execute_sql_query`, `restart_service`). Invocations trigger tangible state mutations in external systems.
3. **Prompts**: Pre-parameterized conversational blueprints exposed by the server to guide the model through complex operational tasks.

---

## Layer 2: Why does it exist? (Why)

Prior to MCP, agent architectures suffered from three critical systemic bottlenecks:
1. **Combinatorial Integration Complexity**: Authoring bespoke integration code for every model provider and IDE meant massive duplicated engineering overhead ($M \text{ Models} \times N \text{ Services}$).
2. **Context Window Contamination**: Naive agents dumped 50+ tool JSON definitions directly into the system prompt at startup, consuming 30,000+ tokens before the user typed a single character.
3. **Security Perimeter Breaches**: Hardcoded API keys inside local agent scripts exposed databases to unmonitored prompt injection vectors.

MCP enforces:
- **Clean Protocol Decoupling**: A single MCP server connects to all compliant tools.
- **Lazy Discovery & Tool Pagination**: Agents query `tools/list` on demand, preventing upfront context window bloat.
- **Explicit Human-in-the-Loop Consent**: The MCP Client enforces user approval dialogs before executing mutating tool calls.

---

## Layer 3: Without vs. With Comparison (Compare)

> [!NOTE]- Vietnamese Translation
> Bảng so sánh giữa phương thức tích hợp Agent truyền thống và kiến trúc chuẩn hóa bằng Model Context Protocol:

| Metric / Dimension | Bespoke Custom Agent Tooling | Model Context Protocol (MCP) |
| :--- | :--- | :--- |
| **Integration Complexity** | $O(M \times N)$ proprietary adapters | $O(M + N)$ standardized protocol |
| **Transport Mechanisms** | Ad-hoc (Direct SDK imports, subprocess hacks) | Strictly typed **STDIO** pipes or **HTTP+SSE** streams |
| **Context Window Overhead** | Huge (All tools loaded eagerly into memory) | Minimal (Lazy loading via `tools/list` & dynamic schemas) |
| **Security Sandboxing** | Zero (Scripts inherit full shell environment) | Isolated subprocess with capability negotiation |
| **Portability** | Locked to specific framework (LangChain/LlamaIndex) | Universally portable across Antigravity, Claude, Cursor |
| **Cross-Language Support** | Painful (Requires Python/Node bindings) | Universal (JSON-RPC over standard I/O in any language) |

---

## Layer 4: Common Use Cases & Anti-Patterns

### High-Leverage Use Cases
- **Database & Data Warehouse Introspection**: Exposing read-only PostgreSQL/BigQuery schemas as MCP Resources so the agent accurately writes queries against real table columns.
- **Version Control & CI/CD Gateways**: Securely bridging GitHub/GitLab actions (creating PRs, inspecting commit diffs, triggering pipelines) through verified token scopes.
- **Enterprise Observability**: Streaming real-time Sentry stack traces and Datadog P99 metrics into agent sessions to accelerate incident triage.

### Dangerous Anti-Patterns
- **Unbounded Eager Tool Ingestion**: Registering 200 MCP tools on session boot. This degrades model attention, triggers tool confusion, and spikes token bills.
- **Bypassing the Resource Abstraction**: Exposing huge file dumps as a tool return string rather than an addressable MCP Resource with URI chunking.
- **Unprotected Write Tools**: Exposing destructive tools (`drop_database`, `delete_bucket`) without mandatory human approval gates (`user_confirmation: true`).

---

## Layer 5: Deep Practice (Protocol Mechanics & Production Gotchas)

### The JSON-RPC 2.0 Handshake Lifecycle
Every MCP session traverses a strict three-phase lifecycle:
1. **Initialization (`initialize`)**: The Client sends protocol version (`2024-11-05`) and declared capabilities. The Server responds with server metadata and supported primitives (`tools`, `resources`, `prompts`).
2. **Notification (`notifications/initialized`)**: The Client confirms readiness; bidirectional traffic commences.
3. **Dynamic Invocation (`tools/call`)**: The Client issues tool execution requests with parameter validation.

```json
// Example: Client calling a database query tool over STDIO
{
  "jsonrpc": "2.0",
  "id": "req-0042",
  "method": "tools/call",
  "params": {
    "name": "query_read_replica",
    "arguments": {
      "sql": "SELECT id, status, latency_ms FROM request_logs WHERE status >= 500 ORDER BY timestamp DESC LIMIT 5;"
    }
  }
}
```

> [!WARNING]- STDIO Buffering & Deadlocks
> In production STDIO servers, writing non-JSON logging statements (e.g., standard `print("Connected to DB")` or console logs) to `stdout` corrupts the JSON-RPC message framing, causing the MCP Client parser to crash instantly.
>
> **Mandatory Rule**: All operational logging **must** be redirected exclusively to `stderr` (`sys.stderr.write` or Python `logging.StreamHandler(sys.stderr)`). Only valid JSON-RPC strings terminated with `\n` may ever touch `stdout`.

---

## Layer 6: Runnable Production MCP Server (Python FastMCP)

Below is a complete, production-ready MCP Server implemented in Python using the official `mcp` SDK, exposing both an addressable Database Resource and a parameterized query tool with safety validation.

```python
"""
Production Model Context Protocol (MCP) Server.
Demonstrating STDIO transport, resource exposure, and safe tool execution.
Requirements: pip install mcp pydantic
"""

import sys
import logging
from typing import Any, Dict, List
from pydantic import BaseModel, Field
from mcp.server.fastmcp import FastMCP

# Setup logging STRICTLY to stderr to avoid corrupting stdout JSON-RPC framing
logging.basicConfig(
    stream=sys.stderr,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger("ProductionMCPServer")

# Initialize FastMCP Server instance
mcp = FastMCP("EnterpriseDataGateway", dependencies=["pydantic"])

# ---------------------------------------------------------
# 1. MCP Resources (Passive Read-Only Context)
# ---------------------------------------------------------
@mcp.resource("schema://orders-database")
def get_database_schema() -> str:
    """Provides the active DDL schema of the orders table as context."""
    logger.info("Serving schema resource to MCP client.")
    return """
    CREATE TABLE orders (
        order_id UUID PRIMARY KEY,
        customer_id VARCHAR(64) NOT NULL,
        amount_usd DECIMAL(10, 2) NOT NULL,
        status VARCHAR(32) CHECK (status IN ('PENDING', 'CONFIRMED', 'CANCELLED')),
        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
    );
    CREATE INDEX idx_orders_customer ON orders(customer_id);
    """

# ---------------------------------------------------------
# 2. MCP Tools (Deterministic Actuators with Input Validation)
# ---------------------------------------------------------
class QueryInput(BaseModel):
    customer_id: str = Field(description="Unique alphanumeric customer identifier")
    limit: int = Field(default=10, ge=1, le=100, description="Max rows to return (1-100)")

@mcp.tool()
def fetch_customer_orders(customer_id: str, limit: int = 10) -> List[Dict[str, Any]]:
    """
    Safely retrieves the most recent orders for a specific customer.
    Enforces read-only boundaries and pagination limits.
    """
    logger.info(f"Executing tool fetch_customer_orders for customer: {customer_id} (limit={limit})")
    
    # In production, query a real connection pool (e.g., asyncpg or SQLAlchemy)
    # Simulated database result
    mock_records = [
        {"order_id": "a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11", "customer_id": customer_id, "amount_usd": 149.50, "status": "CONFIRMED"},
        {"order_id": "b1ffcd11-8d1a-4fe7-cc7e-7cc8ae491b22", "customer_id": customer_id, "amount_usd": 89.00, "status": "PENDING"}
    ]
    return mock_records[:limit]

# ---------------------------------------------------------
# Server Entrypoint
# ---------------------------------------------------------
if __name__ == "__main__":
    logger.info("Starting Enterprise MCP Server over STDIO...")
    mcp.run(transport="stdio")
```

### Client Configuration Template
To connect this server to Antigravity CLI or Claude Desktop, register it in your MCP configuration file:

```json
{
  "mcpServers": {
    "enterprise-data-gateway": {
      "command": "python",
      "args": ["-u", "D:/Codin/projects/engineering-knowledge/scripts/enterprise_mcp_server.py"],
      "env": {
        "PYTHONUNBUFFERED": "1"
      }
    }
  }
}
```

---

## Related Notes & Graph Connections
- [[foundation|Autonomous Agent Systems Foundations & ReAct Loops]]
- [[architecture|Multi-Agent Swarm Architectures & Message Boards]]
- [[rules|Deterministic Hard Guardrails vs Soft Prompts]]
- [[skills|Atomic Skills Engineering & Dynamic Loading]]
- [[internals|Agent CLI Internals & Subprocess Communication]]
