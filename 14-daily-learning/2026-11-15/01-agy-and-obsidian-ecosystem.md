---
title: "Antigravity (AGY) & Obsidian MCP Ecosystem"
date: 2026-11-15
tags:
  - antigravity
  - obsidian/mcp
  - git/mobile-sync
difficulty: Intermediate
status: Evergreen
module: "14-daily-learning"
---

# Antigravity (AGY) & Obsidian MCP Ecosystem

> **Executive Overview**: Standardization of modern Antigravity workspace primitives, analysis of Streamable HTTP MCP vs. Local REST API, and zero-conflict mobile Git synchronization mechanics.

---

<details>
<summary>Vietnamese Translation — Metadata & Summary</summary>
<br>

- **Ngày ghi chép**: 2026-11-15
- **Chủ đề chính**: Chuẩn Antigravity, Streamable HTTP MCP, Đồng bộ Git Mobile
- **Trạng thái**: Hoàn tất (#status/completed)

</details>

---

## I. Antigravity (AGY) vs. Legacy OpenCode Architecture

Prior to refactoring, the project suffered from fragmented configurations between `.opencode/` and `.agents/`:
- **Legacy OpenCode**: Depended on rigid JSON manifests (`opencode.json`), flat markdown files lacking frontmatter schemas, and a heavy node_modules footprint via `@opencode-ai/plugin`.
- **Modern Antigravity (AGY) Standard**:
  - **Root `AGENTS.md`**: The sovereign constitution for the workspace, automatically injected into context upon session initialization.
  - **Directory-Based Skills**: Each skill resides within its own folder (`skills/<name>/SKILL.md`) featuring YAML frontmatter (`name:`, `description:`).
  - **Progressive Disclosure Principle**: Agents only consume metadata until a task demands activation, reducing token consumption while sharpening execution accuracy.

---

## II. MCP Protocol Comparison: Streamable HTTP vs. Local REST API

In evaluating AI-to-Obsidian connectivity architectures:

| Evaluation Metric | Streamable HTTP (MCP Connector) | Local REST API + Bridge |
| :--- | :--- | :--- |
| **Port & Endpoint** | `27200` (or `27201`) via `/mcp` | `27124` (HTTPS) / `27123` (HTTP) |
| **Protocol** | Native Streamable HTTP MCP (JSON-RPC over HTTP/SSE) | REST API requiring secondary translation bridge |
| **Installation** | Zero runtime dependencies; embedded inside Obsidian | Requires external `npx @oleksandrkucherenko/mcp-obsidian` process |
| **Connection Stability** | Exceptional; bypasses self-signed TLS handshakes | Prone to TLS validation errors on Windows PowerShell/.NET |
| **Tool Capabilities** | 25+ tools (Dataview DQL query, patch heading, tab inspector) | Basic read/write; lacks native DQL execution |

> [!TIP]
> **Production Recommendation**: Standardize on **MCP Connector** running locally on `http://127.0.0.1:27200/mcp`.

---

## III. Mobile Git Synchronization & RAM Protection

Obsidian is fundamentally a **Local-First** knowledge environment:
- **Android**: Synchronized via community `Obsidian Git` plugin over HTTPS with a Personal Access Token (PAT).
- **iOS**: Synchronized via `Working Copy` acting as local bridge, accessed by Obsidian via iOS Files provider.
- **Hardware RAM Protection Rules**:
  - Technical engineering repositories contain multi-gigabyte virtual environments (`.venv/`, `node_modules/`).
  - Without strict `.gitignore` rules, mobile devices attempt to sync tens of thousands of binary files, exhausting mobile RAM and crashing the app.
  - Exclude `.obsidian/workspace*.json` to prevent desktop pane configurations from clobbering mobile layouts.

---

## Related Knowledge Hubs & Concept Graph

- [[01-fundamentals/01-fundamentals-overview|01 — Fundamentals Overview]]
- [[13-autonomous-agent-systems/13-autonomous-agent-systems-overview|13 — Autonomous Agent Systems Overview]]
- [[14-daily-learning/14-daily-learning-overview|14 — Daily Learning Hub]]
