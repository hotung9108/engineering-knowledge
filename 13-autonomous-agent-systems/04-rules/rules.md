# Module 04: Designing Effective Rules

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Bài này tập trung vào cách thiết kế các quy tắc (Rules) hay giới hạn hệ thống (System Constraints) để đảm bảo Agent hoạt động an toàn và nhất quán.
</details>

> **Summary**: This module focuses on designing rules or system constraints to ensure Agent safety and consistency.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Nếu Goal là đích đến, thì Rules là lề đường. Không có lề đường, xe có thể lao xuống vực. Quy tắc tốt không phải là cấm hết mọi thứ, mà là tạo ra không gian an toàn để Agent làm việc tốt nhất.
</details>

If the Goal is the destination, Rules are the guardrails. Without guardrails, a car might drive off a cliff. Good rules aren't about forbidding everything, but creating a safe space for the Agent to do its best work.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Rules là các chỉ dẫn (constraints) được cài đặt vào hệ thống để định hướng hành vi, giới hạn phạm vi tác động và đảm bảo tính tuân thủ.
</details>

Rules are system-level instructions (constraints) designed to guide behavior, limit impact, and ensure compliance.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Để giảm thiểu sai sót (hallucinations), ngăn chặn hành vi độc hại, và đảm bảo kết quả đầu ra luôn đồng nhất theo tiêu chuẩn của hệ thống.
</details>

To minimize hallucinations, prevent harmful behaviors, and ensure consistent output according to system standards.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | Hệ thống không có Rules | Hệ thống có Rules rõ ràng |
| :--- | :--- | :--- |
| **Độ ổn định** | Thấp, dễ "bay bổng" | Cao, dự đoán được |
| **Tính an toàn** | Rủi ro cao | Được kiểm soát chặt chẽ |
</details>

| Feature | System without Rules | System with Clear Rules |
| :--- | :--- | :--- |
| **Stability** | Low, prone to hallucination | High, predictable |
| **Safety** | High risk | Strictly controlled |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Quy tắc về định dạng đầu ra (Output Formatting).
- Quy tắc về đạo đức và an toàn (Safety Alignment).
- Quy tắc về quyền truy cập công cụ (Tool Usage Permissions).
</details>

- Output Formatting rules.
- Safety Alignment and Ethics.
- Tool Usage Permissions.

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Viết Rules theo thứ tự ưu tiên (Ưu tiên an toàn nhất).
- Sử dụng cấu trúc phủ định (Negative Constraints) cho các hành động cấm kỵ.
- Review Rules định kỳ để loại bỏ các rule thừa làm nhiễu Agent.
</details>

- Write Rules by priority (Safety first).
- Use Negative Constraints for forbidden actions.
- Periodically review and remove redundant rules that clutter the Agent's reasoning.

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Cấu trúc định nghĩa Rules bằng JSON hoặc YAML để dễ quản lý.
</details>

Defining Rules via JSON or YAML for easy management.

```json
{
  "safety_rules": [
    "Never execute SQL queries with DROP or DELETE.",
    "Always ask for confirmation on destructive actions."
  ],
  "formatting_rules": [
    "Always respond in JSON format.",
    "Keep reasoning in the 'thought' field."
  ]
}
```
