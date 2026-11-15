---
name: guardrail-cung
description: >-
  Use this skill to design hard constraints (CI, linter, import boundaries, strict typing)
  that strictly prevent agents from generating malformed or non-compliant code.
---

# Kỹ năng: Thiết kế Guardrail cứng (Hard Guardrails)

## Ý tưởng cốt lõi

Một codebase hoàn toàn dựa vào "vibe coding" (giao phó tùy ý cho agent mà không có ràng buộc kỹ thuật) sẽ sớm trở nên lộn xộn, vì agent luôn có xu hướng đi tắt và giải quyết vấn đề theo cách tiện nhất lúc đó.

### Phân lớp bảo vệ:

| Loại Guardrail | Ví dụ | Mức độ hiệu lực |
|---|---|---|
| **Cứng (Hard)** | Type checker (`tsc`, `mypy`), Linters (`eslint`, `ruff`), Import graph tests, CI builds, Unit tests | **Tuyệt đối**: CI fail thì không merge được, agent không thể lách qua |
| **Mềm (Soft)** | Prompt nhắc nhở, `AGENTS.md`, style guide văn bản, code review miệng | **Tương đối**: Agent vẫn có thể quên hoặc thực hiện thiếu nhất quán |

> [!IMPORTANT]
> Hãy kết hợp cả hai lớp, nhưng **không bao giờ chỉ dựa vào lớp mềm**. Lớp cứng là nền tảng cốt lõi giữ vững chất lượng kiến trúc.

---

## Nguyên tắc thiết kế

1. **Con đường đúng phải là con đường ngắn nhất**: Thiết kế API và template sao cho viết code đúng cách là cách dễ viết nhất đối với agent.
2. **Gom code theo tính năng (Colocation)**: Tổ chức mã nguồn sao cho các file thuộc về một tính năng nằm gọn trong cùng một thư mục, giúp agent chỉ cần tập trung ngữ cảnh trong phạm vi hẹp.
3. **Chặn import chéo lớp bằng linter / CI**: Không cho phép code ở lớp giao diện import trực tiếp repository hay database logic.
4. **Biến "nhắc lần hai" thành luật tự động**: Nếu bạn phải comment nhắc cùng một lỗi hai lần trên PR, hãy biến nó thành một rule linter, một test case hoặc một pre-commit hook.
5. **Giới hạn quyền hạn**: Hạn chế credential và quyền can thiệp vào production data.
