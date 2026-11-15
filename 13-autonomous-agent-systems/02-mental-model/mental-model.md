# Module 02: Mental Model for AI Engineering

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Bài này khám phá sự chuyển đổi tư duy từ lập trình truyền thống sang thiết kế Agentic, nhấn mạnh vào chu trình suy luận tự chủ.
</details>

> **Summary**: This module explores the shift from traditional programming to Agentic design, emphasizing the autonomous reasoning loop.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Nếu lập trình truyền thống giống như hướng dẫn nấu ăn từng bước một (nếu x thì làm y), thì lập trình Agent giống như thuê một đầu bếp. Bạn chỉ cần nói món ăn cần làm, đầu bếp sẽ tự quyết định nguyên liệu, quy trình và tự sửa lỗi nếu lỡ tay làm mặn.
</details>

If traditional programming is like a step-by-step recipe (if X, do Y), Agent programming is like hiring a chef. You just state the dish, and the chef decides the ingredients, the process, and fixes mistakes if they over-salt the dish.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Mental Model (Mô hình tư duy) là tập hợp các giả định, niềm tin và cách hiểu về cách thức Agent vận hành. Nó định nghĩa cách Agent tương tác với thế giới dựa trên chu trình: Quan sát (Observation) -> Suy luận (Thought) -> Hành động (Action) -> Phản hồi (Reflection).
</details>

The Mental Model is a set of assumptions, beliefs, and understandings of how an Agent operates. It defines the Agent's interaction loop: Observation -> Thought -> Action -> Reflection.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Để tránh rơi vào bẫy "Prompt Bloat" (nhồi nhét quá nhiều câu lệnh vào prompt). Thay vì ép AI làm mọi thứ bằng prompt, chúng ta xây dựng một hệ thống có kiến trúc logic rõ ràng giữa suy luận và thực thi.
</details>

To avoid the "Prompt Bloat" trap. Instead of forcing the AI to do everything through prompts, we build a system with a clear logical architecture between reasoning and execution.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | Lập trình truyền thống | Tư duy Agentic |
| :--- | :--- | :--- |
| **Logic** | Xác định trước (Deterministic) | Xác suất (Stochastic) |
| **Luồng điều khiển** | Cố định | Linh hoạt theo suy luận |
| **Sự cố** | Dừng hoạt động | Tự sửa lỗi (Self-correction) |
</details>

| Feature | Traditional Programming | Agentic Thinking |
| :--- | :--- | :--- |
| **Logic** | Deterministic | Stochastic |
| **Flow Control** | Fixed | Dynamic (Reasoning-based) |
| **Failure** | Crashes | Self-correction |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Hệ thống phân tích dữ liệu tự động yêu cầu truy vấn lặp lại.
- Các bot quản lý quy trình làm việc (workflow orchestration) phức tạp.
</details>

- Automated data analysis systems requiring iterative querying.
- Complex workflow orchestration bots.

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Tách biệt logic suy luận (LLM) và logic thực thi (Code/Tools).
- Thiết kế Agent theo cơ chế "Fail-Fast" (dừng lại khi không giải quyết được thay vì lặp vô hạn).
- Luôn đảm bảo Agent duy trì trạng thái (Statefulness) qua từng lượt tương tác.
</details>

- Decouple reasoning logic (LLM) from execution logic (Code/Tools).
- Design for "Fail-Fast" to avoid infinite loops on unsolvable tasks.
- Ensure the Agent maintains state across interactions.

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Mẫu thiết kế Agent Loop cơ bản.
</details>

Basic Agent Loop pattern.

```python
# Python 3.11+
def agent_loop(agent, initial_context):
    state = initial_context
    while True:
        observation = observe(state)
        thought = agent.reason(observation)
        if thought.is_done():
            break
        action = agent.select_skill(thought)
        state = execute(action)
    return state
```
