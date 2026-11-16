---
title: "Antigravity CLI Internals: Reactive Wakeups, Background Tasks & Transcript Streaming"
date: 2026-11-16
tags:
  - module/13-autonomous-agent-systems
  - architecture/antigravity-cli
  - agent-runtime/internals
  - concurrency/reactive-wakeups
aliases:
  - internals
  - antigravity-internals
  - co-che-antigravity
difficulty: Principal
status: Evergreen
module: "13-autonomous-agent-systems"
---

# Antigravity CLI Internals: Reactive Wakeups, Background Tasks & Transcript Streaming

> **Core Architectural Axiom**: High-performance autonomous AI environments cannot afford naive synchronous polling loops. Antigravity operates on an event-driven, reactive asynchronous kernel: long-running bash jobs, subagent delegations, and timers run as detached OS processes, re-awakening the cognitive model strictly when structured state changes occur.

---

> [!NOTE]- Vietnamese Translation — Executive Summary
> **Tóm tắt cốt lõi**: Khác với các hệ thống CLI AI đơn sơ thường khoá cứng (blocking) giao diện dòng lệnh khi chạy các tác vụ tốn thời gian, Antigravity CLI (AGY) được thiết kế xoay quanh một nhân hướng sự kiện (Event-Driven Kernel). Kiến trúc này bao gồm 4 trụ cột cốt lõi: **Vòng lặp thức tỉnh phản ứng (Reactive Wakeup Loop)** loại bỏ hoàn toàn việc thăm dò thủ công (no polling loops), **Hệ thống lưu vết nhị phân kép (Dual-Transcript Streaming)** với `transcript.jsonl` và `transcript_full.jsonl`, **Hộp cát Artifacts độc lập** và **Cơ chế quản lý tiến trình nền (Detached Background Daemons)**.

---

## ELI5 (Explain Like I'm 5)

> [!NOTE]- Vietnamese Translation
> Hãy hình dung bạn đi ăn tại một nhà hàng cao cấp và gọi món bít tết tốn 30 phút để nướng:
> - **Cơ chế Thăm dò Ngây thơ (Synchronous Polling / Busy-Wait)**: Cứ mỗi 10 giây, bạn lại đứng dậy chạy vào bếp hỏi đầu bếp: *"Thịt chín chưa? Thịt chín chưa? Thịt chín chưa?"*. Bạn vừa tốn công sức, vừa làm phiền đầu bếp, vừa không thể làm được việc gì khác trong suốt 30 phút đó.
> - **Cơ chế Thức tỉnh Phản ứng của Antigravity (Reactive Wakeup)**: Nhân viên phục vụ đưa cho bạn một chiếc **Thẻ rung báo hiệu (Pager / Notification Token)** và mời bạn về bàn ngồi đọc sách hoặc làm việc khác. Trong bếp, đầu bếp cứ nướng thịt bình thường (Tiến trình chạy nền - Background Task). Đúng 30 phút sau khi thịt vừa chín tới, chiếc thẻ trên tay bạn rung lên. Bạn chỉ cần đứng dậy nhận đĩa bít tết nóng hổi.
>
> Đối với Agent: Khi bạn bảo chạy test toàn dự án mất 5 phút, Agent ném lệnh vào Background Task và "đi ngủ" (0 tokens tiêu tốn). Khi test chạy xong, hệ thống tự động đánh thức Agent dậy với toàn bộ kết quả log trên màn hình.

Imagine dining at a premier steakhouse where dry-aged wagyu requires 30 minutes of precise smoking:
- **The Naive Synchronous Polling Anti-Pattern (Busy-Waiting)**: Every 15 seconds, you march into the kitchen, grab the chef's shoulder, and demand: *"Is it ready yet? Is it ready yet?"*. You exhaust your energy, irritate the staff, and consume your entire evening doing zero productive work.
- **The Antigravity Reactive Wakeup Architecture**: The host hands you an **Event Pager**. You sit comfortably, sip wine, or review architectural blueprints. The kitchen smokes the steak as an isolated, asynchronous background process. The exact millisecond the steak reaches internal temperature, your pager buzzes with a high-priority event. You awaken, claim the finished plate, and take immediate action.

In Antigravity CLI: When an agent launches a Docker build or multi-suite integration test, it background-processes the job and suspends its cognitive turn ($0$ token consumption, zero CPU thrashing). The operating system signals completion via an event interrupt, instantly waking the agent with standard output and exit diagnostics.

---

## Layer 1: What is it? (What)

The internal architecture of Antigravity CLI couples an operating system PTY supervisor with a JSON Lines persistence vault:

```mermaid
flowchart TD
    UserCmd["User Request / CLI Slash Command"] --> Orchestrator["Antigravity Host Engine<br/>(Node.js / Rust Native Runtime)"]
    
    subgraph "Workspace State & Persistence (~/.gemini/antigravity-cli/brain/)"
        Orchestrator <--> CompLog["transcript.jsonl<br/>(Compact Token-Optimized Log)"]
        Orchestrator <--> FullLog["transcript_full.jsonl<br/>(Full Raw Payloads & Media)"]
        Orchestrator <--> Artifacts["Artifacts Store (<conv-id>/walkthrough.md)"]
    end

    subgraph "Reactive Execution Kernel"
        Orchestrator -->|"WaitMsBeforeAsync = 5000ms"| TaskSupervisor["Task & Subprocess Supervisor"]
        TaskSupervisor -->|"Sync: Finishes < 5s"| ImmediateReturn["Synchronous Return in Turn"]
        TaskSupervisor -->|"Async: Runs > 5s"| BgDaemon["Detached Task Daemon (task-XXX)<br/>Non-blocking PTY Shell"]
        
        BgDaemon -->|"SIGCHLD / Exit Code"| EventBus["Internal Event & Notification Bus"]
        EventBus -->|"High-Priority Wakeup Message"| Orchestrator
    end
```

### The Core Subsystems
1. **The Brain Vault**: Located at `~/.gemini/antigravity-cli/brain/<conversation-id>/`. Holds every conversation trajectory, media blobs, subagent transcripts, and persisted artifacts.
2. **Dual-Transcript Engine**: 
   - `transcript.jsonl`: Compact line-oriented JSON. Truncates massive log outputs to keep runtime inspection fast and token-lean.
   - `transcript_full.jsonl`: The immutable, byte-for-byte record containing complete tool payloads and reasoning traces.
3. **Task & PTY Supervisor**: Executes bash/powershell commands. If a command runs longer than `WaitMsBeforeAsync`, it cleanly backgrounds the process, logs output to `.system_generated/tasks/task-XXX.log`, and returns a task token immediately.

---

## Layer 2: Why does it exist? (Why)

Standard AI coding tools (e.g., naive LLM wrappers) crash or fail under enterprise workloads for three reasons:
1. **The Terminal Lockup**: Running `npm test` across a monorepo freezes the CLI interface for 4 minutes. If network packets drop, the entire session is corrupted.
2. **Context Window Explosions**: Dumping 10,000 lines of Webpack compiler logs directly into the chat prompt blows through model context limits and drains user wallets.
3. **Session Amnesia**: Traditional chat engines lose their intermediate artifacts if a developer closes the terminal window.

Antigravity’s dual-transcript architecture and reactive task kernel guarantee that background tasks continue executing reliably even during network hiccups, streaming concise summaries while preserving forensic logs.

---

## Layer 3: Without vs. With Comparison (Compare)

> [!NOTE]- Vietnamese Translation
> Bảng so sánh giữa Kiến trúc CLI thông thường và Nhân phản ứng bất đồng bộ của Antigravity:

| Metric / Dimension | Traditional AI CLI / Tool Loop | Antigravity CLI Reactive Kernel |
| :--- | :--- | :--- |
| **Long-Running Commands** | Blocks UI, freezes execution | **Asynchronous Task Daemon** with instant backgrounding |
| **Token Economy on Heavy Logs** | Dumps full 50,000 lines into LLM | **Compact Log Streaming** with on-demand truncation |
| **Agent Concurrency** | Single sequential thread | **Dynamic Subagents & Swarms** with isolated workspaces |
| **Session Persistence** | Memory-only or brittle flat files | **Dual-Transcript JSONL Engine** with atomic appends |
| **Waiting Mechanism** | Busy-wait `sleep` loops (Burns tokens) | **Reactive Event Wakeup** (Zero tokens while asleep) |
| **Artifact Lifecycle** | Lost on session termination | **Persisted Markdown Vault** with live Obsidian sync |

---

## Layer 4: Common Use Cases & Anti-Patterns

### High-Leverage Antigravity Patterns
- **Detached Test Suites**: Launching `pytest --benchmark` with `WaitMsBeforeAsync: 1000`. The agent proceeds with drafting documentation while the suite compiles, receiving a reactive wakeup upon exit code `0`.
- **Cross-Workspace Historical Synthesis**: Reading transcripts from all historical sessions across the user's hard drive to harvest architectural decisions into a daily Obsidian note.
- **Dynamic Swarm Delegation**: Spawning isolated subagents (`share` or `branch` modes) to write frontend tests while the coordinator manages API contracts.

### Critical Anti-Patterns
- **Polling Task Status in a Loop**: Writing a bash script that runs `manage_task status` inside a `while true` loop. (Violates Antigravity guidelines; the kernel wakes the agent automatically).
- **Invoking Shell Sleep**: Running `powershell Start-Sleep -Seconds 60`. (Blocks execution thread; always use the native `schedule` tool).
- **Direct Workspace Git Clashes**: Spawning multiple write-heavy subagents into the root directory without branch isolation.

---

## Layer 5: Deep Practice (Production Internals & Transcript Parsing)

### The Transcript JSONL Entry Schema
Every line in `transcript.jsonl` is a self-contained, typed JSON object:

```json
{
  "step_index": 42,
  "source": "MODEL",
  "type": "PLANNER_RESPONSE",
  "status": "DONE",
  "created_at": "2026-11-16T08:54:28Z",
  "content": "Executing compilation step across module 01.",
  "thinking": "User requested full syntax validation; dispatching refactor script.",
  "tool_calls": [
    {
      "name": "run_command",
      "arguments": {
        "CommandLine": "python scripts/refactor_obsidian_syntax.py",
        "WaitMsBeforeAsync": 5000,
        "toolSummary": "Run Obsidian syntax refactor"
      }
    }
  ],
  "truncated_fields": ["thinking"]
}
```

> [!TIP]- Forensic Recovery via `transcript_full.jsonl`
> If a transcript entry exhibits `"truncated_fields": ["content"]` due to huge log output, never dump the full file. Read *only* the specific matching line offset in `transcript_full.jsonl` to recover forensic details without blowing context limits.

---

## Layer 6: Production Asynchronous Event Bus (Python Prototype)

Below is an architectural prototype demonstrating Antigravity's reactive task execution kernel: managing background subprocesses, PTY streaming, and event-driven wakeup dispatches.

```python
"""
Production Asynchronous Reactive Task Supervisor.
Simulating Antigravity CLI's non-blocking background execution,
PTY log redirection, and event-driven wakeups.
"""

from __future__ import annotations
import asyncio
import os
import sys
import time
import uuid
from dataclasses import dataclass, field
from typing import Callable, Coroutine, Dict, Optional

@dataclass
class BackgroundTask:
    task_id: str
    command: str
    log_path: str
    process: asyncio.subprocess.Process
    start_time: float
    status: str = "RUNNING"
    exit_code: Optional[int] = None

class ReactiveKernel:
    def __init__(self, log_dir: str = ".tasks_log") -> None:
        self.log_dir = log_dir
        os.makedirs(self.log_dir, exist_ok=True)
        self.active_tasks: Dict[str, BackgroundTask] = {}

    async def execute_command(
        self,
        cmd: str,
        wait_ms_before_async: int = 2000,
        on_completion: Optional[Callable[[str, int, str], Coroutine[Any, Any, None]]] = None
    ) -> Dict[str, Any]:
        """
        Executes a command. If it finishes within wait_ms_before_async, returns synchronously.
        Otherwise, detaches as a background daemon and registers a reactive wakeup callback.
        """
        t_id = f"task-{uuid.uuid4().hex[:6]}"
        log_file = os.path.join(self.log_dir, f"{t_id}.log")

        # Spawn non-blocking OS subprocess redirecting streams to log file
        log_fp = open(log_file, "w", encoding="utf-8")
        proc = await asyncio.create_subprocess_shell(
            cmd,
            stdout=log_fp,
            stderr=log_fp
        )

        bg_task = BackgroundTask(
            task_id=t_id,
            command=cmd,
            log_path=log_file,
            process=proc,
            start_time=time.time()
        )
        self.active_tasks[t_id] = bg_task

        # Race process completion against the synchronous wait threshold
        wait_seconds = wait_ms_before_async / 1000.0
        try:
            exit_code = await asyncio.wait_for(proc.wait(), timeout=wait_seconds)
            log_fp.close()
            bg_task.status = "DONE"
            bg_task.exit_code = exit_code
            
            with open(log_file, "r", encoding="utf-8") as f:
                output = f.read()

            return {
                "execution_mode": "SYNCHRONOUS",
                "task_id": t_id,
                "exit_code": exit_code,
                "output": output
            }
        except asyncio.TimeoutError:
            # Process exceeded threshold; detach cleanly to background daemon
            asyncio.create_task(self._watch_background_task(bg_task, log_fp, on_completion))
            return {
                "execution_mode": "BACKGROUND_TASK_LAUNCHED",
                "task_id": t_id,
                "log_file": log_file,
                "message": f"Command exceeded {wait_ms_before_async}ms; running in background. You will receive an event upon exit."
            }

    async def _watch_background_task(
        self,
        task: BackgroundTask,
        log_fp: Any,
        callback: Optional[Callable[[str, int, str], Coroutine[Any, Any, None]]]
    ) -> None:
        """Background coroutine that monitors process exit and emits reactive wakeups."""
        exit_code = await task.process.wait()
        log_fp.close()
        task.status = "DONE"
        task.exit_code = exit_code

        with open(task.log_path, "r", encoding="utf-8") as f:
            final_output = f.read()

        # Emit reactive wakeup interrupt
        if callback:
            await callback(task.task_id, exit_code, final_output)

# Demonstration of the Reactive Execution
async def main() -> None:
    kernel = ReactiveKernel()

    async def handle_agent_wakeup(task_id: str, exit_code: int, logs: str) -> None:
        print(f"\n[REACTIVE WAKEUP RECEIVED] {task_id} exited with {exit_code}!")
        print(f"Captured Logs: {logs.strip()}")

    print("--- 1. Launching Quick Synchronous Command ---")
    res1 = await kernel.execute_command("echo Hello Immediate World", wait_ms_before_async=1000)
    print("Res1:", res1["execution_mode"], "| Output:", res1["output"].strip())

    print("\n--- 2. Launching Long Asynchronous Command ---")
    res2 = await kernel.execute_command("python -c \"import time; time.sleep(2); print('Long Job Done')\"", wait_ms_before_async=500, on_completion=handle_agent_wakeup)
    print("Res2:", res2["execution_mode"], "| TaskId:", res2["task_id"])

    # Wait for reactive wakeup to fire
    await asyncio.sleep(2.5)

if __name__ == "__main__":
    asyncio.run(main())
```

---

## Related Notes & Graph Connections
- [[foundation|Autonomous Agent Systems Foundations & ReAct Loops]]
- [[mcp|Model Context Protocol (MCP) Architectural Specification]]
- [[skills|Atomic Skills Engineering & Dynamic Loading]]
- [[architecture|Multi-Agent Swarms & Message Boards]]
- [[evaluation|Agentic Evaluation, Assertions & Regression Testing]]
