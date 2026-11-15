---
name: verification
description: >-
  Use this skill to build automated verification loops so the agent runs the real
  application, verifies tests/logs, and provides concrete evidence instead of guessing.
---

# Kỹ năng: Xây dựng vòng kiểm chứng (Verification Loop)

## Ý tưởng cốt lõi

Verification là kỹ năng **quan trọng nhất** khi làm việc với AI Agent:
- Agent phải chạy được code, lấy trace, xem log, chạy test — tương tác với ứng dụng như một người dùng thật.
- Điều này không đảm bảo code *tối ưu nhất*, nhưng đảm bảo code **chạy đúng** và **không suy đoán mò**.
- Nếu không có verification loop, người dùng sẽ trở thành "nút thắt cổ chai" (bottleneck): agent viết code $\rightarrow$ người dùng chạy thử $\rightarrow$ thấy lỗi $\rightarrow$ chụp ảnh báo lại agent $\rightarrow$ lặp lại vô tận.

---

## Các bước triển khai

1. **Xác định điểm chạm (Interface)**: CLI, API, web frontend, mobile simulator, hoặc service backend.
2. **Cung cấp công cụ kiểm thử**:
   - Web / Frontend: Chạy headless browser hoặc curl kiểm tra HTTP endpoints.
   - API / Backend: Script chạy gọi endpoint và so sánh status code, JSON response.
   - CLI / Module: Chạy unit test suite hoặc lệnh chạy thử với input cụ thể.
3. **Thiết lập Feature Map**: Cung cấp sơ đồ tính năng hoặc chỉ dẫn các bước tái hiện hành vi của ứng dụng để agent hiểu ngữ cảnh.
4. **Bắt buộc báo cáo bằng chứng**: Khi agent hoàn thành công việc, agent phải báo cáo:
   - Lỗi có còn xảy ra không?
   - Chính xác lệnh/test case đã chạy là gì?
   - Output log / trace thực tế ra sao?
   - Những điểm gì **chưa kiểm tra được**?

---

## Mẫu yêu cầu chuẩn (Verification Prompting)

Mỗi khi giao task cho agent, bổ sung yêu cầu:
```text
Sau khi sửa đổi, hãy thực hiện kiểm chứng và báo cáo:
1. Lệnh bạn đã chạy để kiểm tra.
2. Bằng chứng thực tế (test pass, log sạch, không có exception).
3. Những trường hợp biên (edge cases) nào bạn chưa kiểm chứng được.
```
