# Module 14: OpenCode Internals

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Bài này hướng dẫn cách khai thác sâu SDK và cơ chế Plugin của OpenCode để tùy chỉnh hành vi cho các Agent chuyên biệt.
</details>

> **Summary**: This module guides how to leverage the OpenCode SDK and Plugin mechanism to deeply customize the behavior of specialized Agents.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Bạn đã biết cách sử dụng OpenCode, giờ hãy học cách sửa chính "bộ máy" của nó. Giống như việc bạn không chỉ biết lái xe, mà còn biết nâng cấp động cơ của nó vậy.
</details>

You already know how to use OpenCode; now learn how to modify its "engine." It's like not just knowing how to drive a car, but knowing how to upgrade its engine.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Là tập hợp các API, SDK và Plugin Hooks do OpenCode cung cấp nhằm mở rộng khả năng của hệ thống.
</details>

A set of APIs, SDKs, and Plugin Hooks provided by OpenCode to extend the system's capabilities.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Giúp nhà phát triển tùy chỉnh luồng AI, ghi log, hoặc thêm công cụ mới mà không cần sửa code chính của OpenCode.
</details>

To allow developers to customize AI flows, logging, or add new tools without modifying OpenCode's core codebase.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | Chỉ sử dụng tính năng có sẵn | Sử dụng OpenCode Internals |
| :--- | :--- | :--- |
| **Tùy chỉnh** | Hạn chế | Không giới hạn |
| **Tương thích** | Natively support | High (cần hiểu code) |
</details>

| Feature | Using out-of-the-box features | Using OpenCode Internals |
| :--- | :--- | :--- |
| **Customization** | Limited | Unlimited |
| **Compatibility** | Natively supported | High (requires understanding code) |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Tự động gửi thông báo khi Agent hoàn thành công việc.
- Inject biến môi trường bảo mật vào mọi lệnh shell của Agent.
</details>

- Automated notifications upon Agent completion.
- Inject secret environment variables into every Agent shell command.

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Hãy bắt đầu với các ví dụ trong `/docs/plugins` trước khi xây dựng plugin phức tạp.
- Luôn kiểm tra các `Events` có sẵn để tận dụng tối đa hook.
</details>

- Start with examples in `/docs/plugins` before building complex plugins.
- Always check available `Events` to fully leverage hooks.

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Cấu trúc Plugin OpenCode cơ bản.
</details>

Basic OpenCode Plugin structure.

```typescript
// .opencode/plugins/my-plugin.ts
import type { Plugin } from "@opencode-ai/plugin"
export const MyPlugin: Plugin = async (ctx) => {  
  return {    
    "tool.execute.before": async (input, output) => {
        // Custom logic
    }
  }
}
```
