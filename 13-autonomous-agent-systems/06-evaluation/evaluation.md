---
title: "Agentic Evaluation & Benchmarking: Trajectory Evals, SWE-bench & Deterministic Invariants"
date: 2026-11-16
tags:
  - module/13-autonomous-agent-systems
  - evaluation/benchmarks
  - testing/trajectory-evals
  - quality/deterministic-invariants
aliases:
  - evaluation
  - agent-evals
  - danh-gia-agent
difficulty: Principal
status: Evergreen
module: "13-autonomous-agent-systems"
---

# Agentic Evaluation & Benchmarking: Trajectory Evals, SWE-bench & Deterministic Invariants

> **Core Architectural Axiom**: Evaluating an autonomous agent is fundamentally distinct from evaluating a static classifier or completion model. Because agents execute multi-step stateful loops over unpredictable environments, evaluation must assess not merely the final conversational answer, but the **entire execution trajectory**: tool selection validity, recovery efficiency after runtime errors, token consumption economics, and verifiable workspace state invariants.

---

> [!NOTE]- Vietnamese Translation — Executive Summary
> **Tóm tắt cốt lõi**: Đánh giá hệ thống Agent tự chủ (Agentic Evals) không thể dựa vào cảm tính hoặc phương pháp "nhìn thử vài câu trả lời" (Vibe-based testing). Khi mô hình nền tảng (Foundation Model) cập nhật trọng số hoặc một kỹ sư tinh chỉnh System Prompt, nếu không có bộ kiểm thử hồi quy tự động (Automated Regression Suite), hệ thống sẽ gặp hiện tượng suy thoái ngầm (Silent Performance Drift). Một khung đánh giá chuẩn Staff Engineer phải bao gồm 3 tầng: **Kiểm tra bất biến trạng thái xác định (Deterministic State Invariants)**, **Đánh giá quỹ đạo hành động (Trajectory Evals)** và **Chấm điểm theo tiêu chí có cấu trúc (Rubric LLM-as-a-Judge)**.

---

## ELI5 (Explain Like I'm 5)

> [!NOTE]- Vietnamese Translation
> Hãy hình dung việc chấm điểm trong một kỳ thi sát hạch lái xe ô tô:
> - **Cách chấm điểm Chatbot thông thường (Output-only Eval)**: Giám khảo chỉ đứng ở vạch đích nhìn xem xe có đến nơi hay không. Nếu xe đến đích nhưng trên đường đi đã đâm đổ 3 cột đèn, chạy ngược chiều trên cao tốc và tiêu tốn gấp 10 lần tiền xăng, giám khảo vẫn cho đỗ!
> - **Cách chấm điểm Agent tự chủ (Trajectory & Invariant Eval)**: Giám khảo ngồi cạnh tài xế, gắn camera hành trình và cảm biến trên xe:
>   1. *Bất biến cứng (Deterministic Invariant)*: Không bao giờ được vượt đèn đỏ (Vi phạm = Đánh trượt ngay lập tức).
>   2. *Đánh giá quỹ đạo (Trajectory Evaluation)*: Khi gặp chướng ngại vật bất ngờ, tài xế có biết bật xi-nhan, quan sát gương chiếu hậu và đánh lái an toàn không? (Khả năng tự sửa sai).
>   3. *Hiệu quả chi phí (Efficiency)*: Đến đích trong bao lâu và tốn bao nhiêu lít xăng? (Token economics & Latency).

Imagine evaluating a driver's license road examination:
- **The Chatbot Evaluation Anti-Pattern (Output-Only "Vibe Check")**: The examiner stands at the final parking spot. As long as the vehicle is parked inside the lines, the student passes—completely oblivious to the fact that during the journey, the student ran three red lights, drove on the sidewalk, and burned an entire tank of fuel.
- **The Agentic Trajectory Evaluation Standard**: The examiner inspects the entire telemetry log and video trajectory:
  - **Deterministic Invariants**: Did the driver violate hard constraints? (Speed limits, lane boundaries $\rightarrow$ 100% automated pass/fail).
  - **Trajectory Quality**: When the engine stalled at an intersection, did the driver diagnose the issue, restart the ignition, and resume smoothly? (Self-healing error recovery).
  - **Resource Economics**: Was the route optimal in terms of transit time and fuel consumption? (Wall-clock latency and token budget).

---

## Layer 1: What is it? (What)

Agent Evaluation formalizes the testing of autonomous systems across a three-tiered hierarchy:

```mermaid
flowchart TD
    Task["Benchmark Task Input<br/>(e.g., Reproduce GitHub Issue #402)"] --> Agent["Autonomous Agent Under Test"]
    Agent -->|"Generates Multi-Step Trajectory"| RunLog["Execution Trace & Workspace State"]

    subgraph "Tier 1: Deterministic State Invariants (Hard Checks)"
        RunLog --> T1["1. Deterministic Checks (Zero LLM)<br/>- Did unit tests pass? (pytest exit code == 0)<br/>- Does AST parse cleanly?<br/>- Did git diff touch only permitted files?"]
    end

    subgraph "Tier 2: Trajectory Efficiency & Mechanics"
        RunLog --> T2["2. Trajectory Telemetry Analysis<br/>- Total tool calls & loop count<br/>- Number of repeated failed actions<br/>- Total token consumption & cost in USD"]
    end

    subgraph "Tier 3: Rubric-Based LLM-as-a-Judge"
        RunLog --> T3["3. Semantic Grading (Strong Evaluator Model)<br/>- Code clarity & architectural taste<br/>- Elegance of edge case handling<br/>- Vietnamese translation accuracy"]
    end

    T1 --> ScoreCard["Unified Benchmark Scorecard<br/>Pass@1 | Cost-per-Solve | Trajectory Regressions"]
    T2 --> ScoreCard
    T3 --> ScoreCard
```

### The Three Invariant Layers
1. **Deterministic State Assertions**: Binary assertions against physical workspace state. Did the code compile? Did unit tests exit with code `0`? Were there any leaked secrets? (Cost: $0, 100% reproducible).
2. **Trajectory Telemetry**: Quantitative measurements of the agent's problem-solving path. Measures looping ratios, error recovery latency, and token waste.
3. **Rubric LLM-as-a-Judge**: Utilizing an advanced reasoning model (e.g., Claude 3.5 Sonnet / GPT-4o) with a rigid multi-point scoring rubric to grade qualitative dimensions like architectural elegance.

---

## Layer 2: Why does it exist? (Why)

AI models are non-deterministic, stochastic functions. In production engineering:
1. **The Fragile Prompt Dilemma**: Changing a single sentence in `AGENTS.md` to fix a formatting bug in Module 1 can silently degrade the agent's ability to run Docker commands in Module 11 by $15\%$.
2. **Model Provider Upgrades**: When OpenAI or Anthropic release a "point update" (e.g., `gpt-4o-2024-08-06` to `gpt-4o-2024-11-20`), subtle shifts in fine-tuning can cause an agent's tool-calling parser to break on edge cases.
3. **The SWE-bench Reality**: Standard academic benchmarks like MMLU or GSM8K measure memorization and trivia. Real autonomous engineering demands measuring **multi-file patch resolution under real Git environments** (SWE-bench Verified).

Without automated, repeatable eval pipelines, continuous improvement of agentic systems is statistically impossible.

---

## Layer 3: Without vs. With Comparison (Compare)

> [!NOTE]- Vietnamese Translation
> Bảng so sánh giữa phương pháp kiểm thử Agent thủ công bằng mắt và Khung kiểm thử tự động (Agentic Eval Harness):

| Dimension | "Vibe-Check" Manual Testing | Rigorous Agentic Eval Harness |
| :--- | :--- | :--- |
| **Reproducibility** | Zero (Subjective human impressions) | **100% deterministic & version-controlled** |
| **Regression Detection** | Discovered by users in production | **Caught immediately in CI before merge** |
| **Metrics Tracked** | Qualitative ("Looks good to me") | **Pass@1, Pass@k, Mean Token Cost, Trajectory Length** |
| **Adversarial Resilience** | Unchecked | Automated fuzzing against prompt injections |
| **Evaluation Speed** | Hours of human engineer time | Minutes via parallel headless runner |
| **Cost Visibility** | Unknown until end-of-month invoice | Exact dollar cost logged per test case |

---

## Layer 4: Common Use Cases & Anti-Patterns

### Standard Benchmark Suites
- **SWE-bench Verified**: The gold standard benchmark of 500 real-world GitHub issues across popular Python repositories (Django, SymPy, Flask) requiring multi-file patch generation and automated pytest validation.
- **Internal Domain Regression Evals**: A curated suite of 20 historical bugs encountered in your proprietary repositories, verified by automated end-to-end test runners.
- **Tool Selection Evals**: Evaluating whether the agent invokes the optimal tool given an ambiguous user request.

### Catastrophic Anti-Patterns
- **Evaluating with Temperature > 0 Without Multi-Sampling**: Running stochastic tests once and claiming a prompt "fixed" a bug. (Mandates Pass@k with $k \ge 5$ or greedy decoding at $\text{temp} = 0$).
- **Contaminated Test Sets**: Testing an agent on code repositories that were included in the model's pre-training corpus (yielding artificially inflated $95\%$ scores that collapse in production).
- **Evaluating Only the Final Markdown**: Ignoring that the agent ran `rm -rf` or burned $15 in tokens during its hidden execution trajectory.

---

## Layer 5: Deep Practice (Building an Enterprise Eval Suite)

### Key Metrics Formulations
- **Pass@1**: The probability that the agent solves the task correctly on its first autonomous attempt without human intervention.
- **Cost-per-Resolved-Task**: $\frac{\sum \text{Token Input Cost} + \sum \text{Token Output Cost}}{\text{Total Resolved Tasks}}$.
- **Looping Factor**: $\frac{\text{Total Tool Invocations}}{\text{Unique Tool Types}}$. A looping factor $> 5$ on simple tasks indicates cognitive thrashing.

---

## Layer 6: Production Agent Evaluation Harness (Python)

Below is an enterprise-grade evaluation framework that runs an agent against sandboxed tasks, verifies deterministic state invariants, computes trajectory telemetry, and outputs a structured scorecard.

```python
"""
Production Agent Evaluation Harness.
Demonstrating deterministic state verification, trajectory telemetry,
and automated Pass@1 scorecard generation.
"""

from __future__ import annotations
import asyncio
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Coroutine, Dict, List, Optional
from pydantic import BaseModel

@dataclass
class EvalTask:
    task_id: str
    prompt: str
    expected_file: str
    expected_content_pattern: str
    max_token_budget: int = 50_000
    max_duration_seconds: float = 30.0

@dataclass
class EvalResult:
    task_id: str
    passed_invariants: bool
    duration_seconds: float
    total_tokens: int
    tool_call_count: int
    error_message: Optional[str] = None

class AgentEvalHarness:
    def __init__(self, agent_runner: Callable[[str], Coroutine[Any, Any, Dict[str, Any]]]) -> None:
        self.agent_runner = agent_runner

    async def evaluate_task(self, task: EvalTask, workspace_checker: Callable[[str, str], bool]) -> EvalResult:
        start_time = time.perf_counter()
        error_msg = None
        passed = False
        tokens_used = 0
        tool_calls = 0

        try:
            # 1. Execute agent under timeout bound
            agent_output = await asyncio.wait_for(
                self.agent_runner(task.prompt),
                timeout=task.max_duration_seconds
            )
            tokens_used = agent_output.get("tokens_used", 0)
            tool_calls = agent_output.get("tool_calls_count", 0)

            # 2. Verify Deterministic Invariants on Host/Workspace
            passed = workspace_checker(task.expected_file, task.expected_content_pattern)
            if not passed:
                error_msg = f"Invariant Failed: Pattern '{task.expected_content_pattern}' not found in '{task.expected_file}'"

        except asyncio.TimeoutError:
            error_msg = f"Task timed out after {task.max_duration_seconds}s"
        except Exception as exc:
            error_msg = f"Agent Execution Error: {type(exc).__name__} - {str(exc)}"

        elapsed = time.perf_counter() - start_time
        return EvalResult(
            task_id=task.task_id,
            passed_invariants=passed,
            duration_seconds=round(elapsed, 2),
            total_tokens=tokens_used,
            tool_call_count=tool_calls,
            error_message=error_msg
        )

    async def run_benchmark(self, tasks: List[EvalTask], checker: Callable[[str, str], bool]) -> Dict[str, Any]:
        results: List[EvalResult] = []
        for task in tasks:
            res = await self.evaluate_task(task, checker)
            results.append(res)

        total = len(results)
        passed = sum(1 for r in results if r.passed_invariants)
        pass_rate = (passed / total) * 100 if total > 0 else 0.0
        avg_latency = sum(r.duration_seconds for r in results) / total if total > 0 else 0.0

        return {
            "total_tasks": total,
            "passed_tasks": passed,
            "pass_at_1_rate": f"{pass_rate:.1f}%",
            "average_latency_sec": round(avg_latency, 2),
            "results": results
        }

# Simulated test demonstration
if __name__ == "__main__":
    async def mock_agent(prompt: str) -> Dict[str, Any]:
        await asyncio.sleep(0.5)
        return {"tokens_used": 3420, "tool_calls_count": 4}

    def mock_checker(path: str, pattern: str) -> bool:
        return True  # Simulating invariant passed

    tasks = [
        EvalTask("TASK-001", "Refactor user authentication to JWT", "auth.py", "jwt.decode"),
        EvalTask("TASK-002", "Add Redis caching to query endpoint", "cache.py", "redis.get")
    ]

    harness = AgentEvalHarness(mock_agent)
    summary = asyncio.run(harness.run_benchmark(tasks, mock_checker))
    print(f"Benchmark Complete: Pass@1 = {summary['pass_at_1_rate']} across {summary['total_tasks']} tasks.")
```

---

## Related Notes & Graph Connections
- [[foundation|Autonomous Agent Systems Foundations & ReAct Loops]]
- [[rules|Deterministic Hard Guardrails vs Soft Prompts]]
- [[architecture|Multi-Agent Swarms & Message Boards]]
- [[09-production|Production Hardening, Failure Modes & Cost Governance]]
- [[internals|Agent CLI Internals & Subprocess Communication]]
