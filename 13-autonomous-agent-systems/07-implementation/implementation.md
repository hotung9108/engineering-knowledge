# Module 07: Implementation (Zero-to-One)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Bài này hướng dẫn cách xây dựng khung Agent đơn giản nhất (Orchestrator) để bắt đầu triển khai hệ thống tự chủ.
</details>

> **Summary**: This module guides how to build the simplest Agent framework (Orchestrator) to start deploying an autonomous system.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Bạn muốn xây một ngôi nhà? Bạn cần một cái khung. Để xây một AI Agent, bạn cũng cần một cái "khung" để chứa Goal, Skills và Rules, và một "người quản lý" (Orchestrator) để điều hành mọi thứ chạy nhịp nhàng.
</details>

Want to build a house? You need a frame. To build an AI Agent, you also need a "frame" to hold the Goals, Skills, and Rules, and a "manager" (Orchestrator) to keep everything running smoothly.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Implementation (Zero-to-One) là việc lắp ghép các thành phần logic thành một chương trình chạy được (Orchestrator).
</details>

Implementation (Zero-to-One) is the process of assembling logical components into a runnable program (the Orchestrator).

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Nếu không có bản triển khai, mọi lý thuyết đều vô nghĩa. Triển khai giúp ta thấy thực tế Agent tương tác với môi trường như thế nào.
</details>

Without an implementation, all theories are meaningless. Implementation helps us see how an Agent actually interacts with the environment in reality.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | Chỉ trên giấy | Đã triển khai |
| :--- | :--- | :--- |
| **Kiểm chứng** | Không thể | Chạy được |
| **Học hỏi** | Hạn chế | Rất nhanh thông qua thử nghiệm |
</details>

| Feature | On paper | Implemented |
| :--- | :--- | :--- |
| **Verification** | Impossible | Executable |
| **Learning** | Limited | Fast via experimentation |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Xây dựng Prototype (PoC) cho ý tưởng Agent mới.
- Tạo nền tảng để thử nghiệm các Prompt khác nhau.
</details>

- Building a Prototype (PoC) for new Agent ideas.
- Creating a foundation to test different Prompts.

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Luôn tách biệt phần Orchestrator và phần LLM (Reasoning Engine). Điều này giúp bạn đổi model (ví dụ từ Gemini-Latest sang Claude-3) mà không cần viết lại cả hệ thống.
</details>

- Decouple the Orchestrator from the LLM (Reasoning Engine). This allows you to swap models (e.g., Gemini-Latest to Claude-3) without rewriting the entire system.

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Cấu trúc khung Agent.
</details>

Agent structure.

```python
# Minimal Orchestrator
class AgentOrchestrator:
    def __init__(self, model, tools):
        self.model = model
        self.tools = tools
    
    def process(self, prompt):
        # 1. Ask model for thought/action
        # 2. Call tool if needed
        # 3. Return final answer
        pass
```
