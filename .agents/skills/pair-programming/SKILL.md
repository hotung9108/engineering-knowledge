---
name: pair-programming
description: >-
  Use this skill to practice pair programming with AI while retaining architectural ownership,
  critical thinking, and deep learning without outsourcing cognitive responsibility.
---

# Kỹ năng: Pair Programming với AI Không Outsource Tư Duy

## Ý tưởng cốt lõi

- Cách sử dụng AI hiệu quả và bền vững nhất là xem AI như **người cùng lập trình (Pair Programmer)**, không phải công cụ làm hộ toàn bộ và tuyệt đối không "outsource" việc suy nghĩ.
- Người kỹ sư đóng vai trò như **Bếp trưởng (Head Chef)**: Thiết kế thực đơn, lựa chọn nguyên liệu, kiểm soát chất lượng, chứ không phó mặc hoàn toàn gian bếp cho phụ bếp.

---

## Phân công trách nhiệm (Role Boundaries)

| Người dùng (Architect) | AI Agent (Co-Pilot) |
|---|---|
| Xác định bài toán, yêu cầu và phạm vi | Viết boilerplate code theo quy chuẩn |
| Quyết định kiến trúc hệ thống, cấu trúc dữ liệu | Thực hiện refactor cơ học, đổi tên biến/hàm |
| Lựa chọn đánh đổi giữa các phương án kỹ thuật | Viết test cases theo mẫu có sẵn |
| Gỡ lỗi khi agent bị bế tắc | Tra cứu định nghĩa, tìm chỗ gọi hàm, tổng hợp code |
| Quyết định cuối cùng khi merge mã nguồn | Phản biện, đưa ra 2–3 phương án lựa chọn |

---

## Thói quen làm việc thực chiến

1. **Định hình hướng đi trước khi hỏi AI**: Viết ra 3–5 dòng về cách tiếp cận bạn muốn làm, sau đó mới yêu cầu AI phản biện hoặc hiện thực hóa.
2. **Yêu cầu phân tích đánh đổi (Trade-offs)**: Khi gặp vấn đề kiến trúc, yêu cầu AI đưa ra ít nhất 2 phương án kèm ưu/nhược điểm cụ thể để bạn ra quyết định.
3. **Tự giải thích lại code**: Trước khi chấp nhận diff, hãy chắc chắn bạn có thể tự giải thích cách thức hoạt động của đoạn code đó bằng lời của mình.
4. **Tự viết mô tả commit/PR**: Mô tả mục đích thay đổi bằng góc nhìn của bạn, không sao chép máy móc tóm tắt của AI.

---

## Dấu hiệu cảnh báo bạn đang "Outsource Tư Duy"

- Bạn copy nguyên lỗi dán cho AI mà không tự đọc hiểu thông báo lỗi.
- Bạn không nắm được AI vừa chỉnh sửa những file nào trong dự án.
- Bạn chấp nhận kiến trúc AI đưa ra mà không cân nhắc phương án thay thế.
- Bạn không thể giải thích luồng dữ liệu chính của dự án chạy ra sao.
