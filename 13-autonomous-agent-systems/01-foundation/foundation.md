# 13-autonomous-agent-systems (Agentic Design)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Mục này tập trung vào tư duy thiết kế hệ thống AI tự chủ, bao gồm cơ chế Goal-driven (định hướng mục tiêu), Skill orchestration (điều phối kỹ năng) và Rule enforcement (thực thi quy tắc).
</details>

> **Summary**: This section focuses on the design thinking of autonomous AI systems, covering Goal-driven mechanisms, Skill orchestration, and Rule enforcement.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Hãy tưởng tượng bạn thuê một người trợ lý thông minh. Bạn không cần nói từng bước nhỏ cho họ. Bạn chỉ cần đưa cho họ **Mục tiêu** (Goal), cung cấp cho họ **Bộ công cụ** (Skills) để họ làm việc, và nhắc nhở họ những **Quy tắc** (Rules) không được phép vi phạm. Một Agent tự chủ cũng hoạt động như vậy.
</details>

Imagine hiring a smart assistant. You don't need to tell them every small step. You just give them a **Goal**, provide them with a **Toolbox** (Skills) to work, and remind them of the **Rules** they must not break. An autonomous Agent operates exactly like that.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Autonomous Agent Systems là các hệ thống AI có khả năng tự lập luận, lập kế hoạch và thực thi các hành động để đạt được một mục tiêu cụ thể mà không cần sự can thiệp liên tục từ con người.
</details>

Autonomous Agent Systems are AI systems capable of reasoning, planning, and executing actions to achieve a specific goal without continuous human intervention.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Các Agent tồn tại để giải quyết sự hạn chế của các hệ thống AI truyền thống (vốn chỉ phản hồi). Chúng cho phép tự động hóa các quy trình phức tạp, đa bước và yêu cầu khả năng thích nghi cao với môi trường thay đổi.
</details>

Agents exist to overcome the limitations of traditional AI systems (which are only reactive). They enable the automation of complex, multi-step processes that require high adaptability to changing environments.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | AI truyền thống (Prompt-based) | AI Agentic (Autonomous) |
| :--- | :--- | :--- |
| **Quy trình** | Phản hồi một lần (Request-Response) | Vòng lặp tự chủ (Observe-Think-Act) |
| **Tác động** | Chỉ trả về nội dung/dữ liệu | Thực thi hành động trên thế giới thực |
| **Tính chủ động** | Thấp (chờ lệnh) | Cao (tự lập kế hoạch) |
</details>

| Feature | Traditional AI (Prompt-based) | Agentic AI (Autonomous) |
| :--- | :--- | :--- |
| **Workflow** | Request-Response | Observe-Think-Act Loop |
| **Action** | Returns text/data only | Executes real-world actions |
| **Proactivity** | Low (waits for prompt) | High (self-planning) |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Tự động hóa nghiên cứu thị trường (tự tìm kiếm, phân tích và tổng hợp).
- Hệ thống hỗ trợ lập trình (tự sửa lỗi, tạo test, cập nhật tài liệu).
- Quản lý hạ tầng (tự phát hiện và vá lỗi hệ thống).
</details>

- Automated market research (search, analyze, and synthesize).
- AI Software Engineering (self-debugging, test generation, documentation).
- Infrastructure management (auto-detection and self-healing).

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Luôn thiết kế Goal ở dạng "Terminal" (có điểm kết thúc rõ ràng).
- Đừng để Agent có quá nhiều kỹ năng dư thừa, hãy tập trung vào các kỹ năng cốt lõi (Atomic Skills).
- Luôn kiểm soát Agent bằng Rules nghiêm ngặt để tránh các hành vi ngoài ý muốn (Safety alignment).
</details>

- Always design Goals to be "Terminal" (have a clear completion state).
- Avoid excessive, redundant skills; focus on highly refined "Atomic Skills."
- Always constrain Agents with strict Rules to prevent unintended behavior (Safety alignment).

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Dưới đây là khung mẫu (boilerplate) cho một Agent đơn giản sử dụng Python.
</details>

Here is a boilerplate for a basic Agent using Python.

```python
class AutonomousAgent:
    def __init__(self, goal, rules, skills):
        self.goal = goal
        self.rules = rules
        self.skills = skills

    def run(self, context):
        """The main autonomous loop."""
        while not self.is_goal_achieved(context):
            thought = self.reason(context)
            action = self.select_skill(thought)
            observation = self.execute(action)
            context.update(observation)
        return "Goal Achieved"
```
