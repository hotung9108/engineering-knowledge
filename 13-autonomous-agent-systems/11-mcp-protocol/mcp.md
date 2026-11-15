# Module 11: MCP Protocol Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

> **Tóm tắt**: Bài này hướng dẫn cách sử dụng Model Context Protocol (MCP) để kết nối Agent với các nguồn dữ liệu bên ngoài một cách chuẩn hóa.
</details>

> **Summary**: This module guides how to use the Model Context Protocol (MCP) to connect Agents with external data sources in a standardized way.

## ELI5 (Explain Like I'm 5)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

MCP giống như một cái cổng USB chuẩn. Dù bạn có chuột, bàn phím hay ổ cứng, bạn chỉ cần cắm vào cổng USB là dùng được. MCP giúp Agent "cắm" vào bất cứ dữ liệu nào (database, file, web) mà không cần viết lại mã nguồn cho từng loại.
</details>

MCP is like a standard USB port. Whether you have a mouse, keyboard, or hard drive, you just plug it into the USB port and it works. MCP allows Agents to "plug into" any data source (database, file, web) without rewriting code for each one.

## Layer 1: What is it? (What)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Model Context Protocol (MCP) là tiêu chuẩn mở giúp AI Agent dễ dàng kết nối và truy xuất ngữ cảnh (context) từ các nguồn dữ liệu bên ngoài.
</details>

Model Context Protocol (MCP) is an open standard that makes it easy for AI Agents to connect and retrieve context from external data sources.

## Layer 2: Why does it exist? (Why)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Trước MCP, mỗi hệ thống dữ liệu đều cần một driver tích hợp riêng. MCP tạo ra một ngôn ngữ chung, giúp Agent có thể lấy dữ liệu từ bất cứ đâu.
</details>

Before MCP, every data system required a proprietary integration driver. MCP creates a common language, allowing Agents to pull data from anywhere.

## Layer 3: Without vs. With Comparison (Compare)

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

| Đặc điểm | Tích hợp dữ liệu truyền thống | Sử dụng MCP |
| :--- | :--- | :--- |
| **Khả năng kết nối** | Khó, riêng lẻ | Dễ dàng, tiêu chuẩn |
| **Bảo trì** | Phải update thủ công | Nhờ cộng đồng hỗ trợ |
</details>

| Feature | Traditional Integration | Using MCP |
| :--- | :--- | :--- |
| **Connectivity** | Difficult, bespoke | Easy, standardized |
| **Maintenance** | Manual updates | Community-supported |

## Layer 4: Common Use Cases

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Kết nối Agent với database nội bộ của công ty.
- Truy xuất thông tin từ các ứng dụng như GitHub, Slack, Notion.
</details>

- Connecting Agents to internal company databases.
- Retrieving information from apps like GitHub, Slack, Notion.

## Layer 5: Deep Practice

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

- Sử dụng MCP Servers có sẵn từ cộng đồng để không phải xây dựng lại từ đầu.
- Luôn kiểm soát quyền truy cập dữ liệu (Permissions) trong quá trình cấu hình MCP.
</details>

- Use community-provided MCP Servers to avoid building from scratch.
- Always manage data access Permissions during MCP configuration.

## Layer 6: Code Templates & Integration

<details>
<summary>🇻🇳 <b>Hiển thị bản dịch Tiếng Việt</b></summary>
<br>

Tích hợp MCP server vào cấu hình của Agent.
</details>

Integrating an MCP server into Agent configuration.

```json
// opencode.json
{
  "mcpServers": {
    "postgres": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-postgres", "postgresql://user:pass@localhost:5432/db"]
    }
  }
}
```
