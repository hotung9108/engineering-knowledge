# Module 13: Framework Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Bài này hướng dẫn tích hợp các Agent Framework mạnh mẽ như LangChain/LangGraph vào dự án OpenCode để tăng cường khả năng điều phối Agent.
</details>

> **Summary**: This module guides the integration of powerful Agent Frameworks like LangChain/LangGraph into OpenCode projects to enhance Agent orchestration capabilities.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Nếu bạn muốn chế tạo một con robot phức tạp, bạn cần những bộ kit lắp ráp. LangGraph hay LangChain chính là các bộ kit lắp ráp cao cấp để bạn xây dựng "bộ não" robot (Agent) mà không cần chế tạo từng con ốc vít.
</details>

If you want to build a complex robot, you need assembly kits. LangGraph or LangChain are high-end assembly kits that let you build the robot's "brain" (Agent) without having to manufacture every single screw yourself.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

LangChain/LangGraph là các bộ công cụ phát triển phần mềm (SDK/Framework) chuyên dụng để xây dựng các ứng dụng LLM có tính logic chuỗi và đồ thị.
</details>

LangChain/LangGraph are software development kits (SDKs/Frameworks) specialized for building LLM applications with chain and graph logic.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Giúp chuẩn hóa cách thức xây dựng các Agent có khả năng ghi nhớ trạng thái (stateful) và thực hiện các quy trình phức tạp.
</details>

Helps standardize the construction of agents capable of maintaining state and executing complex processes.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | Viết code thủ công | Dùng Framework (LangChain) |
| :--- | :--- | :--- |
| **Logic** | Cần code mọi thứ từ đầu | Tích hợp sẵn (Pre-built) |
| **Khả năng mở rộng** | Rất khó | Rất cao |
</details>

| Feature | Manual coding | Using Framework (LangChain) |
| :--- | :--- | :--- |
| **Logic** | From scratch | Pre-built |
| **Scalability** | Very hard | Very high |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Xây dựng hệ thống Agent phối hợp (Multi-agent swarm).
- Xây dựng các chatbot hỗ trợ xử lý tác vụ doanh nghiệp.
</details>

- Building collaborative Agent swarms.
- Building AI chatbots for enterprise task handling.

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Ưu tiên sử dụng LangGraph nếu workflow cần các vòng lặp (cycles).
- Luôn kiểm soát chặt chẽ trạng thái của Agent khi dùng LangGraph.
</details>

- Use LangGraph if your workflow requires cycles.
- Always closely manage the agent's state when using LangGraph.

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Ví dụ sơ đồ đơn giản của LangGraph.
</details>

Simplified LangGraph diagram.

```python
# Conceptual LangGraph
workflow = StateGraph(MessagesState)
workflow.add_node("agent", call_model)
workflow.add_edge(START, "agent")
workflow.add_conditional_edges("agent", should_continue)
```
