# Module 06: Evaluation & Metrics

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Bài này tập trung vào cách đo lường hiệu quả hoạt động của Agent thông qua các chỉ số mục tiêu (Goals) và phương pháp đánh giá định lượng.
</details>

> **Summary**: This module focuses on measuring Agent performance through goal-oriented metrics and quantitative evaluation methods.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Làm sao biết Agent của bạn giỏi hay dở? Bạn cần một bài kiểm tra. Nếu Agent là học sinh, thì Evaluation chính là các bài thi, còn Metrics chính là điểm số.
</details>

How do you know if your Agent is good or bad? You need a test. If the Agent is a student, Evaluation is the exam, and Metrics are the scores.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Evaluation là quá trình kiểm chứng khả năng hoàn thành mục tiêu của Agent. Metrics là các con số cụ thể giúp định lượng quá trình này.
</details>

Evaluation is the process of verifying the Agent's goal completion capability. Metrics are concrete numbers that help quantify this process.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Vì chúng ta không thể cải thiện những gì chúng ta không thể đo lường. Nếu không có đánh giá, Agent sẽ bị "drift" (lệch hướng) theo thời gian.
</details>

Because we cannot improve what we cannot measure. Without evaluation, the Agent will "drift" over time.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | Hệ thống không đánh giá | Hệ thống có đánh giá |
| :--- | :--- | :--- |
| **Cải tiến** | Dựa trên cảm tính | Dựa trên dữ liệu (Data-driven) |
| **Hiệu năng** | Không biết rõ | Có thể tinh chỉnh (Tuned) |
</details>

| Feature | System without Evaluation | System with Evaluation |
| :--- | :--- | :--- |
| **Improvement** | Intuitive/Hunch-based | Data-driven |
| **Performance** | Unknown | Tunable |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Kiểm tra độ chính xác của SQL query do Agent tạo ra.
- Đo thời gian phản hồi trung bình (latency) để hoàn thành task.
</details>

- Verifying the accuracy of Agent-generated SQL queries.
- Measuring average latency to complete a task.

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Xây dựng một tập hợp bài kiểm tra (Benchmark) chuẩn cố định để đánh giá sau mỗi lần thay đổi code.
- Sử dụng chính LLM mạnh hơn để đánh giá kết quả của Agent yếu hơn (LLM-as-a-Judge).
</details>

- Build a fixed standard benchmark suite to evaluate after every code change.
- Use a stronger LLM to evaluate the performance of a weaker Agent (LLM-as-a-Judge).

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Cấu trúc kiểm tra đơn giản.
</details>

Simple evaluation structure.

```python
def evaluate_agent(agent, benchmark_tasks):
    scores = []
    for task in benchmark_tasks:
        result = agent.run(task)
        score = calculate_score(result, task.expected)
        scores.append(score)
    return sum(scores) / len(scores)
```
