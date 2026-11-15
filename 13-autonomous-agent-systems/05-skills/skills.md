# Module 05: Skill Engineering

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Bài này tập trung vào kỹ thuật xây dựng và quản lý các Skills (công cụ) giúp Agent tương tác hiệu quả với thế giới thực.
</details>

> **Summary**: This module focuses on the technique of building and managing Skills (tools) that help the Agent interact effectively with the real world.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Nếu Agent là một bộ não, thì Skills là đôi tay và đôi chân. Một bộ não thông minh mà không có tay chân thì không thể làm gì cả. Kỹ thuật Skill chính là cách bạn gắn thêm "tay chân" cho bộ não AI để nó làm được việc.
</details>

If an Agent is a brain, Skills are the hands and feet. A smart brain without hands and feet can't do anything. Skill Engineering is how you attach "hands and feet" to the AI brain so it can get work done.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Skill là các hàm hoặc API mà Agent có thể gọi để thực hiện các hành động cụ thể như tìm kiếm dữ liệu, ghi file, gửi email hoặc tính toán phức tạp.
</details>

Skills are functions or APIs that an Agent can call to perform specific actions such as searching data, writing files, sending emails, or performing complex calculations.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Các LLM có hạn chế về khả năng truy cập thông tin thực tế và tương tác với hệ thống bên ngoài. Skills giúp vượt qua rào cản này bằng cách mở rộng "khả năng" của Agent.
</details>

LLMs have limitations in accessing real-time information and interacting with external systems. Skills overcome this by expanding the Agent's "capabilities."

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | Agent không có Skills | Agent có Skills Engineering |
| :--- | :--- | :--- |
| **Khả năng** | Chỉ suy luận thuần túy | Có thể tác động vào hệ thống |
| **Giá trị** | Chỉ là chat-bot thông minh | Trợ lý làm việc thực tế |
</details>

| Feature | Agent without Skills | Agent with Skill Engineering |
| :--- | :--- | :--- |
| **Capability** | Pure reasoning only | Can impact systems |
| **Value** | Just a smart chat-bot | Functional assistant |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Database Querying (truy vấn SQL).
- File System Management (đọc/ghi file).
- External API Interaction (gọi dịch vụ bên thứ 3).
</details>

- Database Querying (SQL).
- File System Management (Read/Write).
- External API Interaction (Third-party services).

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Sử dụng "Atomic Design": Mỗi Skill chỉ nên thực hiện duy nhất một chức năng.
- Luôn cung cấp Docstring rõ ràng (LLM dựa vào mô tả này để chọn Skill).
- Kiểm tra đầu vào (Input Validation) để tránh lỗi hệ thống.
</details>

- Use "Atomic Design": Each Skill should perform only one function.
- Provide clear Docstrings (the LLM relies on this description to choose a Skill).
- Implement Input Validation to avoid system errors.

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Ví dụ định nghĩa Skill bằng Python.
</details>

Example of a Skill definition in Python.

```python
def query_database(sql_query: str) -> str:
    """
    Executes a SQL query against the production database.
    Input: A valid SQL query string.
    Returns: The result set as a string.
    """
    # Skill implementation
    pass
```
