---
title: "Obsidian Git Sync & Antigravity MCP Setup Guide"
date: 2026-11-16
tags:
  - module/docs
  - obsidian/setup
  - tooling/git-sync
  - mcp/integration
aliases:
  - obsidian-setup
  - cam-nang-obsidian
difficulty: Intermediate
status: Evergreen
module: "docs"
---

# Cẩm Nang Toàn Diện: Thiết Lập Obsidian Git Sync & Antigravity MCP

> Hướng dẫn thiết lập hệ sinh thái ghi chú kỹ thuật đa thiết bị: Đồng bộ Git 2 chiều giữa PC và Điện thoại (Android & iOS), kết nối Antigravity Agent qua Model Context Protocol (MCP), và danh sách các plugin tối ưu cho Knowledge Base.

---

## 1. Bộ Plugin Khuyến Nghị Cho Obsidian

Để biến Obsidian thành một môi trường tra cứu và học tập kỹ thuật chuẩn mực (Engineering Knowledge Base), hãy cài đặt các plugin sau trong **Settings > Community plugins**:

### A. Quản lý & Tương tác Dữ liệu
1. **[Dataview](obsidian://show-plugin?id=dataview)** *(Tác giả: Michael Brenan)*:
   - **Công dụng**: Biến Obsidian thành một cơ sở dữ liệu có thể truy vấn bằng ngôn ngữ SQL/DQL. Tự động liệt kê danh sách tài liệu, bảng tiến độ học tập, tags.
   - **Ví dụ truy vấn theo dõi tiến độ các bài viết**:
     ````markdown
     ```dataview
     TABLE file.folder AS "Thư mục", status AS "Trạng thái", file.mtime AS "Cập nhật lần cuối"
     FROM "01-fundamentals" OR "02-concepts" OR "03-technologies"
     SORT file.mtime DESC
     ```
     ````

2. **[Omnisearch](obsidian://show-plugin?id=omnisearch)** *(Tác giả: Simon C.*)*:
   - **Công dụng**: Công cụ tìm kiếm full-text thông minh sử dụng thuật toán BM25 và AI. Tìm kiếm cực nhạy trong các khối code (code blocks), tiếng Việt có dấu, và hỗ trợ tìm kiếm mờ (fuzzy search) khi gõ sai chính tả.

### B. Trải nghiệm Soạn thảo & Định dạng
3. **[Editing Toolbar](obsidian://show-plugin?id=editing-toolbar)** (hoặc **[cMenu](obsidian://show-plugin?id=cmenu)**):
   - **Công dụng**: Cung cấp thanh công cụ nổi (formatting bar) trực quan như Word hay Notion. Rất tiện để chèn nhanh bảng biểu (Table), Callout, và khối Callout song ngữ `> [!NOTE]- Vietnamese Translation` cho tài liệu mà không cần gõ thủ công thẻ HTML.

4. **[Paste URL into Selection](obsidian://show-plugin?id=paste-url-into-selection)**:
   - **Công dụng**: Phím tắt `Ctrl + V` tự động chuyển đổi văn bản đang bôi đen thành định dạng Markdown Hyperlink `[Văn bản](URL)` thay vì ghi đè lên từ đó.

### C. Đồng bộ & Kết nối MCP
5. **[Obsidian Git](obsidian://show-plugin?id=obsidian-git)** *(Tác giả: Denis Olehov)*:
   - **Công dụng**: Tự động Commit, Push và Pull repository với GitHub theo chu kỳ định sẵn trên máy tính và Android.
6. **[Local REST API](obsidian://show-plugin?id=obsidian-local-rest-api)** *(Tác giả: Adam Coddington)*:
   - **Công dụng**: Mở cổng API cục bộ bảo mật (cổng 27123 / 27124) để Antigravity kết nối qua giao thức MCP.
   - *(Lựa chọn thay thế)*: **[MCP Connector](obsidian://show-plugin?id=mcp-connector)** *(Tác giả: istefox)*.

---

## 2. Hướng Dẫn Đồng Bộ Git Trên Điện Thoại (Mobile Sync)

### Bước 0: Chuẩn bị GitHub Personal Access Token (PAT)
*(Bắt buộc cho cả Android và iOS để xác thực không cần mật khẩu)*

1. Đăng nhập [GitHub.com](https://github.com) trên trình duyệt máy tính.
2. Bấm vào Avatar góc trên bên phải $\rightarrow$ **Settings** $\rightarrow$ Kéo xuống cuối cột bên trái chọn **Developer settings**.
3. Chọn **Personal access tokens** $\rightarrow$ **Tokens (classic)** $\rightarrow$ **Generate new token (classic)**.
4. Điền:
   - **Note**: `Obsidian Mobile Token`
   - **Expiration**: Chọn `No expiration` hoặc `90 days`.
   - **Scopes**: Tick chọn ô **`repo`** (Full control of private repositories).
5. Bấm **Generate token** và **copy đoạn mã token** (dạng `ghp_...`) lưu lại an toàn.

---

### PHƯƠNG ÁN 1: Dành cho Điện thoại Android (Dùng Plugin Obsidian Git)

#### Bước 1: Cài đặt Plugin trên Android
1. Mở app **Obsidian** trên Android $\rightarrow$ Tạo một Vault mới (đặt tên: `Engineering-Knowledge`).
2. Vào **Settings** (icon bánh răng) $\rightarrow$ **Community plugins** $\rightarrow$ Bật *Turn on community plugins*.
3. Bấm **Browse** $\rightarrow$ Tìm kiếm `Obsidian Git` $\rightarrow$ Chọn **Install** rồi bấm **Enable**.

#### Bước 2: Kéo dữ liệu từ GitHub về điện thoại
1. Mở **Command Palette** trong Obsidian (kéo từ cạnh trên xuống hoặc icon `>_`).
2. Gõ tìm lệnh: **`Obsidian Git: Clone an existing remote repo`**.
3. Nhập link HTTPS của repo: `https://github.com/<tai-khoan>/engineering-knowledge.git`.
4. Khi app yêu cầu thông tin đăng nhập:
   - **Username**: Tên tài khoản GitHub của bạn.
   - **Password**: **Dán mã Personal Access Token (PAT)** đã tạo ở Bước 0.
5. Chờ Obsidian tải toàn bộ tài liệu về máy.

#### Bước 3: Cấu hình tự động Sync trên Android
Vào **Settings > Obsidian Git**:
- **Vault backup interval (minutes)**: Đặt `10` (Cứ mỗi 10 phút app tự commit và push các ghi chú mới lên GitHub).
- **Auto pull interval (minutes)**: Đặt `10` (Tự động kéo thay đổi mới nhất về điện thoại).
- Bật tuỳ chọn: **`Auto backup after file change`** và **`Auto pull on startup`** (Mỗi khi mở app sẽ tự kéo dữ liệu mới nhất).

---

### PHƯƠNG ÁN 2: Dành cho iPhone / iPad (iOS) (Dùng App Working Copy)

Do cơ chế bảo mật Sandbox của Apple, plugin Obsidian Git không thể chạy Git trực tiếp trên iOS. Ta sẽ dùng ứng dụng **Working Copy** làm cầu nối:

#### Bước 1: Clone Repo về Working Copy
1. Lên App Store cài đặt ứng dụng **Working Copy**.
2. Mở Working Copy $\rightarrow$ Bấm nút **`+`** ở góc trên $\rightarrow$ Chọn **Clone repository**.
3. Nhập URL repo GitHub của bạn $\rightarrow$ Đăng nhập tài khoản GitHub hoặc nhập PAT để kéo repo về.

#### Bước 2: Mở Repo bằng Obsidian
1. Mở ứng dụng **Obsidian** trên iPhone.
2. Tại màn hình chào mừng, chọn **"Open folder as vault"**.
3. Cửa sổ ứng dụng **Files (Tệp)** hiện lên $\rightarrow$ Chọn mục **Working Copy** $\rightarrow$ Chọn thư mục repo vừa clone.
4. Bấm **Mở / Done**. Bây giờ Obsidian đọc và ghi trực tiếp vào thư mục của Working Copy.

#### Bước 3: Đẩy dữ liệu lên GitHub
- **Thủ công**: Khi viết xong trên iPhone, mở Working Copy $\rightarrow$ Bấm **Commit** $\rightarrow$ Bấm **Push**.
- **Tự động bằng iOS Shortcut**:
  1. Mở app **Phím tắt (Shortcuts)** trên iPhone $\rightarrow$ Chọn tab **Tự động hóa (Automation)** $\rightarrow$ Tạo mới.
  2. Chọn điều kiện: **"Khi đóng ứng dụng Obsidian"**.
  3. Chọn hành động: Chọn action **"Sync Repository"** của app Working Copy.
  4. Tắt tùy chọn *"Hỏi trước khi chạy"*. Từ giờ, mỗi khi bạn thoát app Obsidian, iPhone sẽ tự động đẩy ghi chú lên GitHub!

---

## 3. Cấu Hình Antigravity MCP Kết Nối Với Obsidian

Antigravity hỗ trợ chuẩn giao thức **Model Context Protocol (MCP)** qua hai phương thức: **Streamable HTTP** (kết nối trực tiếp qua cổng mạng local) và **Stdio** (qua tiến trình dòng lệnh).

### Cách 1: Kết nối Streamable HTTP qua Plugin MCP Connector (Khuyên dùng — Đã kích hoạt)

1. **Trên Obsidian Desktop (PC)**:
   - Cài đặt plugin **MCP Connector** ([obsidian://show-plugin?id=mcp-connector](obsidian://show-plugin?id=mcp-connector)).
   - Bật plugin $\rightarrow$ Vào **Settings > MCP Connector > Access control**.
   - Cổng mặc định là `27200`. Tạo hoặc copy Bearer Token được cấp.

2. **Cấu hình trên Antigravity**:
   - File cấu hình MCP toàn cục tại: `~/.gemini/config/mcp_config.json` (hoặc `%USERPROFILE%\.gemini\config\mcp_config.json` trên Windows).
   - Khối cấu hình server `obsidian` đã được lưu:
     ```json
     {
       "mcpServers": {
         "obsidian": {
           "url": "http://127.0.0.1:27200/mcp",
           "headers": {
             "Authorization": "Bearer Gr2r-DTpSSXKXtadBjoPFmkgJX6cOTp2k4F2vXuMoHI"
           }
         }
       }
     }
     ```

3. **Kiểm tra kết nối**:
   - Khởi động lại Antigravity session.
   - Bấm vào menu **Additional Options (...) > MCP Servers** trong giao diện Antigravity để xác nhận server `obsidian` đã hiển thị màu xanh và sẵn sàng gọi các công cụ: `get_active_file`, `update_active_file`, `append_to_active_file`, `patch_active_file`, `show_file_in_obsidian`...

---

### Cách 2: Kết nối qua Plugin Local REST API

Nếu bạn muốn chuyển sang dùng plugin **Local REST API** ([obsidian://show-plugin?id=obsidian-local-rest-api](obsidian://show-plugin?id=obsidian-local-rest-api)):
- Plugin chạy trên cổng `27124` (HTTPS) hoặc `27123` (HTTP).
- API Key: `727f78287c87d61d2d13c8da43b3acfd4c5545bec21321a274c3309e50dbb420`.
- Sử dụng bridge Stdio qua NPX:
  ```json
  {
    "mcpServers": {
      "obsidian": {
        "command": "npx",
        "args": ["-y", "@oleksandrkucherenko/mcp-obsidian"],
        "env": {
          "API_KEY": "727f78287c87d61d2d13c8da43b3acfd4c5545bec21321a274c3309e50dbb420",
          "API_URLS": "[\"https://127.0.0.1:27124\"]"
        }
      }
    }
  }
  ```

---

### Cách 2: Kết nối Filesystem MCP Trực tiếp vào Repo (Phương án dự phòng)

Nếu bạn không muốn mở cổng mạng hoặc không muốn bật Obsidian liên tục khi code, bạn có thể cấp quyền cho Antigravity tương tác trực tiếp với các file Markdown qua MCP Filesystem:

Trong file `~/.gemini/config/mcp_config.json`:
```json
{
  "mcpServers": {
    "obsidian-vault": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "D:\\Codin\\projects\\engineering-knowledge"
      ]
    }
  }
}
```

---

## 4. Quy Trình Vận Hành 2 Chiều Mượt Mà

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Bạn (Lập trình viên)
    participant Phone as Obsidian Mobile
    participant Git as GitHub Remote
    participant PC as Obsidian PC
    participant AGY as Antigravity AI Agent

    Note over Dev,Phone: Kịch bản 1: Ghi chú khi đang di chuyển
    Dev->>Phone: Ghi nhanh ý tưởng / lỗi gặp phải
    Phone->>Git: Auto-push lên GitHub (sau 10 phút hoặc khi đóng app)
    
    Note over Dev,PC: Kịch bản 2: Làm việc trên máy tính
    Git->>PC: Obsidian Git tự động Auto-pull về PC
    Dev->>AGY: Yêu cầu mở rộng bài học hoặc giải bài toán
    AGY->>PC: Antigravity gọi MCP đọc/sửa trực tiếp tài liệu
    PC->>Git: Commit & Push nội dung mới lên GitHub
    Git->>Phone: Điện thoại Auto-pull, sẵn sàng đọc khi ra ngoài!
```

---

## 5. Quy Tắc Bảo Vệ Bộ Nhớ & Tránh Lỗi Đồng Bộ

> [!CAUTION]
> Để đảm bảo điện thoại hoạt động trơn tru và không bị treo do quá tải RAM khi đồng bộ Git:
> 1. File `.gitignore` của dự án đã được cấu hình loại trừ toàn bộ:
>    - Thư mục môi trường ảo Python: `.venv/`, `venv/`.
>    - Thư mục thư viện Node: `node_modules/`.
>    - Các thư mục sinh file build: `.next/`, `dist/`, `build/`, `target/`.
> 2. Luôn giữ mỗi lần commit nhỏ gọn và có mô tả rõ ràng.
> 3. Nếu xảy ra xung đột (merge conflict) trên điện thoại: Chỉ cần mở tab Git trong Obsidian, chọn file bị conflict và chọn *"Accept theirs"* (lấy bản trên GitHub) hoặc *"Accept ours"* (giữ bản cục bộ).
