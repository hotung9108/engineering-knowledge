# Module 03: Agent Architecture Patterns

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Bài này trình bày các mô hình kiến trúc Agent phổ biến như ReAct, Chain-of-Thought, và Multi-Agent Collaboration.
</details>

> **Summary**: This module presents common Agent architecture patterns such as ReAct, Chain-of-Thought, and Multi-Agent Collaboration.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Hãy nghĩ về kiến trúc của Agent như việc tổ chức một nhóm làm việc. Một số cách làm việc đơn giản (một mình tự làm), một số cách cần lập kế hoạch (chia việc), và một số cách cần cả một đội ngũ (nhiều người chuyên gia hỗ trợ nhau).
</details>

Think of Agent architecture as organizing a team. Some ways of working are simple (solo), some require planning (task breakdown), and others require an entire team (specialized experts supporting each other).

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Agent Architecture là khung xương logic cho cách thức một Agent tiếp nhận thông tin, suy luận và thực thi tác vụ.
</details>

Agent Architecture is the logical framework for how an Agent receives information, reasons, and executes tasks.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Mỗi tác vụ có độ phức tạp khác nhau. Không có một khung xương duy nhất nào phù hợp cho mọi việc. Lựa chọn kiến trúc đúng giúp tối ưu hiệu năng và độ chính xác.
</details>

Each task has different levels of complexity. There is no single skeleton suitable for everything. Choosing the right architecture optimizes performance and accuracy.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Kiến trúc | Phù hợp cho | Độ phức tạp |
| :--- | :--- | :--- |
| **ReAct** | Tác vụ đơn giản, tức thời | Thấp |
| **Plan-and-Solve** | Dự án đa bước, cần kế hoạch | Trung bình |
| **Multi-Agent** | Quy trình cực kỳ phức tạp | Cao |
</details>

| Architecture | Suitable for | Complexity |
| :--- | :--- | :--- |
| **ReAct** | Simple, immediate tasks | Low |
| **Plan-and-Solve** | Multi-step, planning tasks | Medium |
| **Multi-Agent** | Extremely complex processes | High |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- ReAct cho trợ lý ảo trả lời câu hỏi thực tế.
- Multi-Agent cho phát triển phần mềm tự động (coder + reviewer + tester).
</details>

- ReAct for AI assistants answering factual questions.
- Multi-Agent for autonomous software development (coder + reviewer + tester).

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Bắt đầu với ReAct. Chỉ chuyển sang kiến trúc phức tạp hơn nếu ReAct không đạt được kết quả mong muốn.
- Đối với Multi-Agent, thiết kế các Agent có "Scope" (phạm vi) cực kỳ cụ thể để tránh xung đột thông tin.
</details>

- Start with ReAct. Only upgrade to more complex architectures if ReAct fails.
- For Multi-Agent, define highly specific "Scopes" for each agent to avoid information conflict.

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Cấu trúc khung của một Agent sử dụng Multi-Agent Pattern.
</details>

Framework structure for an Agent using Multi-Agent Pattern.

```python
# Multi-Agent Orchestrator
class TeamOrchestrator:
    def __init__(self, agents):
        self.agents = agents

    def coordinate(self, task):
        # 1. Decomposition (Planner)
        # 2. Execution (Specialized Agents)
        # 3. Consolidation (Reviewer)
        pass
```
