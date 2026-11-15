---
name: viet-skill-va-eval
description: >-
  Use this skill to convert recurring agent mistakes into structured markdown skills,
  and evaluate skill effectiveness through automated evals.
---

# Kỹ năng: Biến lỗi lặp thành Skill & Kiểm thử bằng Eval

## Ý tưởng cốt lõi

- Hãy nhìn nhận Agent như một lập trình viên có năng lực nhưng thiếu ngữ cảnh đặc thù của dự án.
- Cách tốt nhất để "huấn luyện" agent là thông qua **Skill** (`SKILL.md`): một tập hướng dẫn hành vi từng bước rõ ràng.
- Mỗi khi quan sát thấy agent mắc một kiểu lỗi lặp đi lặp lại, hãy đúc kết kinh nghiệm đó thành một skill hoặc cập nhật skill hiện có.

---

## Quy trình đúc kết Skill

1. **Quan sát hành vi thực tế**: Đọc kỹ các bước gọi tool (tool calls), xem các file agent đã đọc và chuỗi suy luận (thinking blocks).
2. **Xác định mẫu lỗi (Failure pattern)**: Ví dụ "vội vàng đưa ra kết luận bug khi chưa đọc implementation file liên quan".
3. **Soạn thảo hướng dẫn hành động cụ thể**:
   - Viết ngắn gọn, rõ ràng, có tiêu chí kiểm tra được.
   - Ví dụ: "Trước khi kết luận, phải liệt kê danh sách file đã đọc, nêu ít nhất 2 giả thuyết kèm bằng chứng của từng giả thuyết".
4. **Kiểm nghiệm lại (Verification)**: Chạy lại chính nhiệm vụ vừa bị lỗi với skill mới để xác nhận agent không còn mắc lỗi.
5. **Thử nghiệm mở rộng**: Kiểm tra trên 2–3 bài toán khác để đảm bảo skill mới không gây tác dụng phụ ngoài ý muốn.

---

## Eval: Kiểm thử tự động cho Skill

Eval đóng vai trò như **Unit Test cho Skill**:
- Đặt ra tiêu chí đánh giá (Rubric) cụ thể cho kết quả mà skill phải đạt được.
- Chạy thử nghiệm trên nhiều ngữ cảnh khác nhau hoặc với các mô hình LLM khác nhau để so sánh độ ổn định.
