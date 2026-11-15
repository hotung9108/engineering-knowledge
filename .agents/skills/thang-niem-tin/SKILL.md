---
name: thang-niem-tin
description: >-
  Use this skill to calibrate and escalate AI agent autonomy levels step-by-step
  based on verifiable evidence; use when deciding how much autonomy and scope to grant the agent.
---

# Kỹ năng: Leo thang niềm tin vào Agent (Trust Escalation)

## Ý tưởng cốt lõi

Vấn đề lớn nhất khi làm việc với agent là **làm sao để tin được nó**. Việc xây dựng lòng tin tương tự như quản lý một đội ngũ: nếu chưa tin tưởng, bạn buộc phải micromanage từng dòng lệnh.
- **Không có đường tắt**: Mức độ tin cậy đến từ quan sát và bằng chứng kiểm chứng cụ thể trên chính dự án của bạn, không đến từ cảm tính hay trào lưu.
- **Nâng cấp từng bước**: Chỉ nâng cấp tự chủ khi các lỗi ở cấp độ hiện tại đã được kiểm soát tự động.

---

## Các cấp tự chủ (Autonomy Levels)

| Cấp | Cơ chế hoạt động | Điều kiện để nâng cấp |
|---|---|---|
| **0** | 1 agent, người dùng theo dõi từng bước và từng output | Hiểu rõ agent hay sai ở đâu |
| **1** | 1 agent, người dùng chỉ review diff cuối cùng | Có automated test / linter bắt được lỗi cơ bản |
| **2** | 2–3 agent chạy song song trên các nhánh riêng | Nhiệm vụ có ranh giới rõ ràng, không xung đột file |
| **3** | Agent chạy nền cho tác vụ lặp lại (tái hiện bug, báo cáo) | Agent có khả năng tự kiểm chứng bằng ứng dụng thật |
| **4** | Agent tự merge PR, người dùng review sau khi vào main | Guardrail cứng dày đặc, PR nhỏ, dễ revert tức thì |

*Lưu ý: Phần lớn các tác vụ lập trình hàng ngày chỉ nên dừng ở Cấp 1–2.*

---

## Quy trình thực hiện

1. **Xác định cấp độ hiện tại** của bạn và dự án.
2. **Ghi lại 3–5 lỗi agent hay mắc nhất** (đoán mò, không đọc code liên quan, tự tin khẳng định nhưng sai).
3. **Thêm cơ chế bắt lỗi tự động** cho từng lỗi (qua test, lint rule, compiler check).
4. **Vận hành thử nghiệm**: Khi phần lớn output ổn định và lỗi được hệ thống tự bắt, mới nâng lên 1 cấp.
5. **Nâng từng cấp một**, tuyệt đối không nhảy cóc.

---

## Dấu hiệu bắt buộc phải hạ cấp

- Agent khẳng định "đã sửa xong" nhưng thực tế chưa đọc code liên quan.
- Người dùng bắt đầu merge diff mà không đọc vì chủ quan "chắc ổn".
- Lỗi cũ lặp lại dù đã từng nhắc nhở.
- Có lỗi phát sinh trên production mà CI không bắt được.
