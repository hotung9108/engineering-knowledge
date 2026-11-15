# Module 12: RAG for Agents

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Bài này hướng dẫn cách xây dựng hệ thống RAG (Retrieval-Augmented Generation) để cung cấp bộ nhớ dài hạn cho AI Agent, giúp Agent trả lời dựa trên dữ liệu riêng của bạn.
</details>

> **Summary**: This module guides how to build RAG (Retrieval-Augmented Generation) systems to provide long-term memory for AI Agents, allowing them to answer based on your private data.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Bạn có một cuốn sách giáo khoa, nhưng AI không biết cuốn sách đó. RAG giống như việc bạn đọc một đoạn văn từ cuốn sách rồi ghi vào giấy để AI đọc đoạn đó trước khi trả lời bạn.
</details>

You have a textbook, but the AI doesn't know it. RAG is like reading a passage from that textbook and writing it on a piece of paper for the AI to read before answering you.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

RAG là kỹ thuật cung cấp thông tin bên ngoài cho mô hình ngôn ngữ (LLM) để cải thiện độ chính xác và tính cập nhật của câu trả lời.
</details>

RAG is a technique to provide external information to language models (LLM) to improve accuracy and relevance of answers.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Vì LLM có giới hạn về tri thức tại thời điểm đào tạo (knowledge cutoff) và không có dữ liệu riêng của người dùng.
</details>

Because LLMs have knowledge cutoffs and do not have access to private user data.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | AI không có RAG | AI có RAG |
| :--- | :--- | :--- |
| **Dữ liệu** | Chỉ dựa trên data đào tạo | Có thể đọc tài liệu mới |
| **Độ chính xác** | Dễ ảo giác | Thấp hơn nhiều |
</details>

| Feature | AI without RAG | AI with RAG |
| :--- | :--- | :--- |
| **Data** | Training data only | Accesses new docs |
| **Accuracy** | Prone to hallucinations | Much lower |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Tra cứu tài liệu nội bộ công ty.
- Hỗ trợ giải đáp câu hỏi về kiến thức chuyên ngành.
</details>

- Internal company documentation lookup.
- Domain-specific expertise assistance.

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Chú trọng vào việc tiền xử lý dữ liệu (Chunking, Cleaning).
- Sử dụng Vector Database phù hợp (Chroma, Pinecone).
</details>

- Focus on data preprocessing (Chunking, Cleaning).
- Use appropriate Vector Databases (Chroma, Pinecone).

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Ví dụ cơ bản sử dụng RAG.
</details>

Basic RAG example.

```python
# RAG Flow
docs = vector_db.query("search query")
context = "\n".join([d.content for d in docs])
response = llm.generate(f"Context: {context}\nQuestion: {question}")
```
