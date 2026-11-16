---
title: "14 — Daily Learning & Study Logs"
date: 2026-11-16
tags:
  - module/14-daily-learning
  - overview/14-daily-learning-overview
aliases:
  - 14-daily-learning-overview
difficulty: Intermediate
status: Evergreen
module: "14-daily-learning"
---

# 14 — Daily Learning & Study Logs

> Không gian lưu trữ nhật ký học tập kỹ thuật, ghi chép tiến độ hàng ngày, thực hành code và liên kết tri thức vào Obsidian Knowledge Graph.

---

## Quy Trình Ghi Chép Hàng Ngày

```mermaid
graph LR
    D["📅 Daily Note<br/>(Mục tiêu & Thực hành)"] --> F["01 Fundamentals<br/>(Nền tảng CS)"]
    D --> C["02 Concepts<br/>(Kiến trúc hệ thống)"]
    D --> T["03 Technologies<br/>(Công nghệ thực chiến)"]
    D --> A["13 Agent Systems<br/>(Hệ thống AI Agent)"]
    D --> P["11 Projects<br/>(Dự án thực tế)"]

    style D fill:#F59E0B,color:#fff
```

---

## Hướng Dẫn Sử Dụng Nhanh

1. **Tạo nhật ký mới**:
   - Trên Obsidian Desktop hoặc Mobile: Bấm vào icon **Lịch / Daily Notes** trên thanh công cụ bên trái (hoặc bấm `Ctrl + P` $\rightarrow$ gõ `Open today's daily note`).
   - Ghi chú sẽ tự động được khởi tạo theo mẫu tại: `[[daily-template|daily-template.md]]`.
2. **Tận dụng Graph View**:
   - Trong mỗi bài học, hãy sử dụng liên kết hai chiều dạng `[[tên-file]]` (ví dụ: `[[01-fundamentals/operating-system/process-thread|Process vs Thread]]`).
   - Việc này giúp Obsidian Graph View tự động vẽ nên mạng lưới neuron kết nối các ngày học với kho tri thức của bạn.

---

## Bảng Theo Dõi Nhật Ký Học Tập (Dataview Dashboard)

*(Bảng này sẽ tự động cập nhật danh sách các ngày học khi xem trong Obsidian)*

```dataview
TABLE file.folder AS "Thư mục ngày", file.mtime AS "Cập nhật lúc"
FROM "14-daily-learning"
WHERE regexmatch("^\d{4}-\d{2}-\d{2}$", file.name)
SORT file.name DESC
```

---

## Liên Kết Nhanh
- Trở về trang chủ: [[README|Engineering Knowledge Base]]
- Mẫu nhật ký: [[daily-template]]