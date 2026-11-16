---
name: brainstorm-va-ket-noi-tri-thuc
description: >-
  Use this skill to brainstorm raw engineering knowledge with the user, decompose it into
  atomic concepts, route them to corresponding module directories across 01-14, and weave
  dense bidirectional wikilinks to interconnect disparate domains into a coherent Obsidian Knowledge Graph.
---

# Kỹ Năng: Brainstorm & Kết Nối Tri Thức Toàn Diện (Knowledge Weaver)

> **Tôn chỉ kiến trúc**: Tri thức kỹ nghệ không bao giờ tồn tại ở dạng các ốc đảo rời rạc. Một kỹ sư xuất sắc là người nhìn thấy sợi dây liên kết vô hình nối từ vi mạch phần cứng, mô hình bộ nhớ hệ điều hành, cho đến kiến trúc phân tán đám mây và hệ thống Agent tự chủ. Kỹ năng này biến Agent thành một **Cộng sự Brainstorming & Nhà điêu khắc Tri thức**: tiếp nhận các dòng suy nghĩ, bài học hoặc kiến thức thô từ người dùng, phản biện, bóc tách thành các mảnh ghép nguyên tử, đặt vào đúng thư mục chuyên đề và dệt nên mạng lưới liên kết hai chiều chặt chẽ trong Obsidian.

---

## 1. Khi Nào Kích Hoạt Kỹ Năng Này

- Khi người dùng muốn chia sẻ một khối kiến thức mới (*"Tôi vừa học được về kỹ thuật X / Tôi có kinh nghiệm về hệ thống Y..."*).
- Khi người dùng yêu cầu brainstorm, đúc kết một giải pháp kiến trúc vừa hoàn thành ở dự án khác.
- Khi cần rà soát và kết nối các module đang bị cô lập (Orphaned notes) để tạo thành chuỗi tri thức bổ trợ từ lý thuyết đến thực chiến.
- Kích hoạt qua lệnh: `/brainstorm-knowledge` hoặc yêu cầu: *"hãy brainstorm và kết nối tri thức này vào các folder tương ứng"*.

---

## 2. Quy Trình 4 Bước: Từ Ý Tưởng Thô Đến Mạng Lưới Tri Thức

```mermaid
flowchart TD
    UserRaw["1. Ý tưởng / Kiến thức thô từ Người dùng"] --> Brainstorm["2. Brainstorm & Bóc tách (Decomposition)"]
    
    subgraph "Phân loại theo Ma trận 14 Module"
        Brainstorm --> M_Fund["01-fundamentals (Nguyên lý gốc)"]
        Brainstorm --> M_Conc["02-concepts (Mô hình kiến trúc)"]
        Brainstorm --> M_Tech["03-technologies (Công cụ cụ thể)"]
        Brainstorm --> M_Domain["04 - 09 Chuyên ngành (Backend, Cloud, Data, v.v.)"]
        Brainstorm --> M_Code["11 - 12 (Projects & Code Templates)"]
        Brainstorm --> M_Agent["13-autonomous-agent-systems (Agentic AI)"]
        Brainstorm --> M_Daily["14-daily-learning (Nhật ký học tập)"]
    end

    subgraph "3. Ghi chép & Chuẩn hóa Luxury"
        M_Fund --> Standardize["Chuẩn hóa: YAML Frontmatter + 6-Layer Template + Native Callouts"]
        M_Conc --> Standardize
        M_Tech --> Standardize
        M_Domain --> Standardize
        M_Code --> Standardize
        M_Agent --> Standardize
        M_Daily --> Standardize
    end

    subgraph "4. Dệt Mạng Lưới Liên Kết Hai Chiều (Graph Weaving)"
        Standardize --> Weave["Thiết lập Bidirectional Wikilinks:<br/>Lý thuyết <---> Thực chiến <---> Gotchas"]
        Weave --> ObsidianGraph["Obsidian Knowledge Graph hoàn chỉnh"]
    end
```

---

### Bước 1: Tiếp Nhận & Brainstorming Tương Tác
- Lắng nghe ý tưởng của người dùng mà không vội vàng ghi chép máy móc.
- Đặt 1-2 câu hỏi sâu về bối cảnh thực tế:
  - *Ý tưởng này giải quyết bài toán cốt lõi nào trong sản xuất?*
  - *Độ đánh đổi (Trade-off) lớn nhất là gì (Latency vs. Consistency, Cost vs. Throughput)?*
  - *Nó dựa trên nguyên lý khoa học máy tính cơ bản nào?*

### Bước 2: Bóc Tách Đa Tầng (Atomic Decomposition)
Bóc tách kiến thức thô thành 3 nhóm đối tượng:
1. **Nền tảng lý thuyết (Theory)**: Thuộc về `01-fundamentals` (OS, Network, CS) hoặc `02-concepts` (CQRS, Saga, Caching).
2. **Công nghệ & Thực chiến (Tech & Domain)**: Thuộc về `03-technologies` (Kafka, Redis, Postgres), `05-backend-engineering`, `06-data-engineering`, hoặc `08-cloud-engineering`.
3. **Mẫu mã nguồn & Hệ thống Agent (Artifacts & Systems)**: Thuộc về `11-projects`, `12-code-templates` hoặc `13-autonomous-agent-systems`.
4. **Nhật ký ngày & Bối cảnh (Log)**: Ghi lại nguồn gốc ý tưởng vào `14-daily-learning/YYYY-MM-DD/`.

### Bước 3: Áp Chuẩn Trình Bày Luxury Minimalist
Mỗi mảnh ghép khi cập nhật hoặc tạo mới **bắt buộc tuân thủ 100%**:
- **Frontmatter YAML**: Đầy đủ `title`, `date`, `tags`, `aliases`, `difficulty`, `status`, `module`.
- **Bản dịch tiếng Việt**: Phải đặt trong Native Collapsible Callout `> [!NOTE]- Vietnamese Translation` (thu gọn mặc định).
- **Tuyệt đối không dùng Emoji**: Duy trì phong cách tối giản, sang trọng chuẩn kỹ sư Staff/Principal.
- **Tone văn phong**: Bỏ các câu AI sáo rỗng (*"In today's fast-paced world..."*). Dùng số liệu định lượng (P99, RPS, Memory footprints) và phân tích failure mode cụ thể.

### Bước 4: Dệt Mạng Lưới Liên Kết Bổ Trợ (Knowledge Weaving)
Đây là trái tim của kỹ năng. Để tạo ra kiến thức vững vàng mạch lạc, mọi bài viết phải có ít nhất **3 loại liên kết hai chiều (`[[node]]`)**:

| Loại liên kết | Mục đích | Ví dụ minh họa |
| :--- | :--- | :--- |
| **Upstream Link (Nguồn gốc)** | Trỏ về nền tảng CS cơ bản giải thích lý do kỹ thuật hoạt động | `[[01-fundamentals/network/tcp-ip|TCP 3-Way Handshake]]` |
| **Downstream Link (Ứng dụng)** | Trỏ về cách kỹ thuật được triển khai trong dự án/hệ thống thực tế | `[[05-backend-engineering/03-high-performance-data/advanced-redis-patterns|Redis Connection Pooling]]` |
| **Systemic Cross-Link (Bổ trợ chéo)** | Trỏ về cách kiến trúc này tương tác với Agent hoặc Cloud | `[[13-autonomous-agent-systems/04-rules/rules|Deterministic AST Guardrails]]` |

---

## 3. Bản Đồ Điều Hướng & Ánh Xạ Thư Mục

| Thư mục đích | Trọng tâm nội dung | Khi nào đặt bài vào đây? |
| :--- | :--- | :--- |
| `01-fundamentals/` | Khoa học máy tính, OS, Mạng, Database, Git, Thuật toán | Định lý cơ bản, cấu trúc dữ liệu, cách phần cứng/hệ điều hành hoạt động |
| `02-concepts/` | Mẫu kiến trúc hệ thống phân tán | Khái niệm trừu tượng (CAP, ACID, Event-Driven, Saga, Consensus, Rate Limiting) |
| `03-technologies/` | Công cụ cụ thể (Redis, Kafka, Docker, Postgres, v.v.) | Tài liệu chuyên sâu về cách cài đặt, cấu hình, tối ưu một công nghệ |
| `04-frontend-engineering/` | Web, React, Next.js, CSS, State management | Trải nghiệm người dùng, client-side rendering, hydration, styling |
| `05-backend-engineering/` | API nâng cao, DDD, Outbox, Concurrency, JVM/Go | Kiến trúc backend chịu tải cao, tính toàn vẹn giao dịch |
| `06-data-engineering/` | Ingestion, CDC, Stream/Batch, Lakehouse, Airflow | Đường ống dữ liệu, mô hình hóa dữ liệu kho lớn, data governance |
| `07-devops-engineering/` | CI/CD, Infrastructure as Code, Kubernetes | Tự động hóa hạ tầng, container orchestration, pipeline |
| `08-cloud-engineering/` | AWS Deep Dive, Multi-cloud, Serverless | Kiến trúc đám mây, bảo mật VPC, IAM, kiến trúc không máy chủ |
| `09-ai-engineering/` | Machine Learning, Deep Learning, LLM deployment | Huấn luyện mô hình, vector embeddings, fine-tuning |
| `10-system-design/` | Thiết kế hệ thống quy mô lớn (End-to-End) | Bài toán thiết kế toàn diện (Thiết kế YouTube, Twitter, Payment Gateway) |
| `11-projects/` | Dự án thực chiến cụ thể trong repo | Mã nguồn, tài liệu hướng dẫn từng bước của project thật |
| `12-code-templates/` | Boilerplate mẫu chạy được ngay | Khung code chuẩn mẫu có sẵn test và cấu hình |
| `13-autonomous-agent-systems/` | Kiến trúc Agent tự chủ, ReAct, Swarms, MCP | Thiết kế Agent, quản lý tool, guardrails, protocols |
| `14-daily-learning/` | Nhật ký học tập & thu hoạch phiên làm việc | Dòng thời gian học tập hàng ngày, bài học thu hoạch từ các workspace |

---

## 4. Kịch Bản Minh Họa Thực Tế (Example Workflow)

### Tình huống
Người dùng nói: *"Hôm nay tôi vừa tối ưu một hệ thống bắn thông báo real-time qua WebSocket cho 50,000 người dùng đồng thời, gặp lỗi sập RAM máy chủ do mở quá nhiều kết nối TCP và phải dùng Redis Pub/Sub để chia tải giữa các node"*.

### Cách Agent thực thi kỹ năng:
1. **Brainstorming phản hồi**: Phân tích 3 điểm nghẽn: (a) Giới hạn file descriptor / RAM của TCP Socket trên Linux, (b) Hạn chế của single-node WebSocket, (c) Giải pháp phân tán bằng Redis Pub/Sub hoặc Socket.io Redis Adapter.
2. **Cắt nhỏ kiến trúc và phân bổ**:
   - **Mảnh 1 $\rightarrow$ `01-fundamentals/network/websocket.md`**: Cập nhật cơ chế nâng cấp từ HTTP sang TCP socket và cách Linux quản lý socket file descriptor.
   - **Mảnh 2 $\rightarrow$ `02-concepts/realtime/websocket.md`**: Cập nhật mô hình horizontal scaling WebSocket bằng Redis Adapter.
   - **Mảnh 3 $\rightarrow$ `05-backend-engineering/01-advanced-api-design/websocket-stomp-scaling.md`**: Bổ sung gotcha thực tế vào Layer 5: *Sập RAM khi 50,000 kết nối dồn về cùng lúc và công thức tính RAM trên mỗi kết nối TCP*.
   - **Mảnh 4 $\rightarrow$ `14-daily-learning/YYYY-MM-DD/`**: Ghi lại bài học kinh nghiệm trong nhật ký hôm nay.
3. **Dệt liên kết**:
   - Từ `01-fundamentals/network/websocket.md` chèn: *"Xem cách mở rộng quy mô phân tán tại [[websocket-stomp-scaling|Scale WebSocket với Redis]]"*.
   - Từ `05-backend-engineering` chèn: *"Hiểu rõ cơ chế quản lý bộ nhớ TCP socket ở tầng nhân OS tại [[process-thread|Process & Thread]]"*.

---

## 5. Tiêu Chí Kiểm Tra (Review Checklist)
- [ ] Kiến thức người dùng đã được thảo luận đa chiều (không copy-paste thô sơ).
- [ ] Mỗi mảnh ghép được định vị vào đúng thư mục module tương ứng.
- [ ] Tuân thủ 100% chuẩn Luxury: Frontmatter YAML, Native Callout `> [!NOTE]- Vietnamese Translation`, không emoji.
- [ ] Chèn ít nhất 2–3 liên kết hai chiều (`[[node]]`) tạo cầu nối chặt chẽ giữa lý thuyết và thực tiễn.
- [ ] Chạy lệnh `python scripts/verify_vault_quality.py` để đảm bảo không phát sinh lỗi trình bày trong Obsidian.
