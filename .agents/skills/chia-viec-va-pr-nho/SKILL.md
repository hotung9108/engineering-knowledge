---
name: chia-viec-va-pr-nho
description: >-
  Use this skill to decompose tasks for parallel agent execution without conflicts,
  and enforce small, atomic, reversible changes.
---

# Kỹ năng: Chia việc song song & Giữ thay đổi nhỏ (Atomic Tasks)

## Ý tưởng cốt lõi

- **Chỉ song song hóa khi đã tin tưởng output của 1 agent đơn lẻ**.
- **Lịch sử Git là tài sản ngữ cảnh**: Mỗi thay đổi nhỏ, rõ ràng giúp việc review nhanh chóng, dễ cô lập lỗi và có thể revert ngay lập tức mà không ảnh hưởng toàn bộ codebase.

---

## Cơ chế chia việc song song

1. **Mỗi agent một nhánh hoặc một Git Worktree riêng**:
   ```bash
   git worktree add ../feature-a -b feature-a
   git worktree add ../feature-b -b feature-b
   ```
2. **Xác định ranh giới rõ ràng trước khi giao**:
   - Giao rõ danh sách file được sửa.
   - Nêu rõ các file **tuyệt đối không được đụng vào** (ví dụ: database schema chung, config lõi).
3. **Thống nhất hợp đồng dữ liệu trước**: Schema DB, API interface, TypeScript types dùng chung phải được người dùng chốt trước, không để hai agent tự ý sáng tạo khác nhau.
4. **Merge tuần tự**: Merge từng nhánh một, chạy CI test sau mỗi lần merge để giải quyết xung đột sớm.

---

## Quy tắc cho thay đổi nhỏ (Small Changes)

- Một nhiệm vụ / một PR chỉ làm **một việc duy nhất**.
- Tách riêng việc dọn dẹp (refactor/delete) ra khỏi việc viết tính năng mới.
- Giải thích rõ *tại sao (why)* thay đổi, không chỉ liệt kê *đã đổi gì (what)*.
