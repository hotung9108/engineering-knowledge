# Module 10: OpenRouter Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: OpenRouter cung cấp khả năng truy cập vào nhiều mô hình ngôn ngữ (LLM) thông qua một API duy nhất. Mục này hướng dẫn cách cấu hình OpenRouter cho các AI Agent để tối ưu hóa chi phí và hiệu năng.
</details>

> **Summary**: OpenRouter provides access to multiple LLMs via a single API. This module guides how to configure OpenRouter for AI Agents to optimize cost and performance.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Hãy tưởng tượng OpenRouter là một "siêu thị" bán đủ loại mô hình AI khác nhau. Thay vì phải làm thẻ thành viên cho từng hãng (nhà cung cấp dịch vụ AI, nhà cung cấp dịch vụ AI, Google), bạn chỉ cần một thẻ duy nhất của OpenRouter để mua mọi mô hình bạn thích.
</details>

Imagine OpenRouter as a "supermarket" selling all kinds of AI models. Instead of needing memberships for each company (nhà cung cấp dịch vụ AI, nhà cung cấp dịch vụ AI, Google), you just need one OpenRouter card to "buy" whatever model you need.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

OpenRouter là một Model Router API cho phép truy cập thống nhất vào các mô hình AI từ nhiều nhà cung cấp khác nhau mà không cần tích hợp riêng lẻ.
</details>

OpenRouter is a Model Router API that provides unified access to AI models from various providers without individual integrations.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Giúp nhà phát triển tránh bị lệ thuộc vào một nhà cung cấp duy nhất (Vendor Lock-in) và dễ dàng chuyển đổi model để tối ưu hóa chi phí hoặc tốc độ.
</details>

It helps developers avoid vendor lock-in and easily swap models for cost or performance optimization.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | Tích hợp riêng lẻ | Sử dụng OpenRouter |
| :--- | :--- | :--- |
| **Bảo trì** | Phức tạp (nhiều API) | Đơn giản (1 API) |
| **Chuyển đổi model** | Cần code lại | Chỉ cần đổi tên model |
</details>

| Feature | Individual Integrations | Using OpenRouter |
| :--- | :--- | :--- |
| **Maintenance** | Complex (multiple APIs) | Simple (1 API) |
| **Switching Models** | Requires code changes | Config-based change |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Thiết lập hệ thống Failover: Nếu mô hình chính bị lỗi, tự động chuyển sang mô hình dự phòng.
- So sánh hiệu năng các model khác nhau cho cùng một task.
</details>

- Set up failover systems: Automatically switch to a backup model if the primary fails.
- Compare performance of different models for the same task.

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Luôn sử dụng biến môi trường (Environment Variables) để quản lý API Key.
- Thiết lập "Model Fallback" để tăng độ ổn định cho Agent.
</details>

- Always use environment variables to manage API keys.
- Set up "Model Fallback" to increase Agent stability.

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Mẫu kết nối OpenRouter đơn giản.
</details>

Simple OpenRouter connection example.

```python
import os
from nhà cung cấp dịch vụ AI import nhà cung cấp dịch vụ AI

client = nhà cung cấp dịch vụ AI(
  base_url="https://openrouter.ai/api/v1",
  api_key=os.environ.get("OPENROUTER_API_KEY"),
)

completion = client.chat.completions.create(
  model="nhà cung cấp dịch vụ AI/claude-3-5-sonnet",
  messages=[{"role": "user", "content": "Hello"}]
)
```
