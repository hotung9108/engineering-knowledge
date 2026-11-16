---
title: "12 — Code Templates"
date: 2026-11-16
tags:
  - module/12-code-templates
  - overview/12-code-templates-overview
aliases:
  - 12-code-templates-overview
difficulty: Intermediate
status: Evergreen
module: "12-code-templates"
---

# 12 — Code Templates

> Production-ready boilerplate code — sẵn sàng copy vào project thật. Mỗi template gồm **runnable code + markdown hướng dẫn**.

---

## Templates

### Spring Boot

| Template | Mô tả | Stack |
|---|---|---|
| [Base Project](./spring-boot/base-project/) | Starter template: project structure, config, Docker | Spring Boot 3.x + PostgreSQL |
| [Exception Handling](./spring-boot/exception-handling/) | GlobalExceptionHandler + ErrorResponse | Spring Boot |
| [Security JWT](./spring-boot/security-jwt/) | JWT authentication template | Spring Security + JWT |
| [Redis Config](./spring-boot/redis-config/) | Redis configuration + cache service | Spring Boot + Redis |
| [Kafka Config](./spring-boot/kafka-config/) | Kafka producer/consumer template | Spring Boot + Kafka |
| [WebSocket Config](./spring-boot/websocket-config/) | WebSocket + STOMP configuration | Spring Boot + WebSocket |
| [Docker Compose](./spring-boot/docker-compose/) | Full stack docker-compose | PostgreSQL + Redis + Kafka |

### React

| Template | Mô tả | Stack |
|---|---|---|
| Coming soon... | | |

### Data Pipeline

| Template | Mô tả | Stack |
|---|---|---|
| [Airflow DAG](./data-pipeline/airflow-dag/) | DAG template | Airflow |
| [Spark Job](./data-pipeline/spark-job/) | Spark job template | PySpark |
| [Kafka Connect](./data-pipeline/kafka-connect/) | Connector configs | Kafka Connect |

### DevOps

| Template | Mô tả | Stack |
|---|---|---|
| [GitHub Actions](./devops/github-actions/) | CI/CD workflow templates | GitHub Actions |
| [Dockerfile](./devops/dockerfile/) | Optimized Dockerfile templates | Docker |
| [Kubernetes](./devops/kubernetes/) | K8s manifest templates | Kubernetes |
| [Terraform](./devops/terraform/) | Infrastructure modules | Terraform |

### Image Processing & Computer Vision

| Template | Mô tả | Stack |
|---|---|---|
| [[sar_despeckling_suite|SAR Despeckling Suite]] | Bộ 6 thuật toán khử nhiễu đốm hạt radar (Lee, Frost, SRAD, v.v.) kèm đo lường ENL, EPI, SSI | Python + NumPy + SciPy |

### Monitoring

| Template | Mô tả | Stack |
|---|---|---|
| [Prometheus](./monitoring/prometheus/) | Config + alert rules | Prometheus |
| [Grafana](./monitoring/grafana/) | Dashboard JSON templates | Grafana |
| [ELK](./monitoring/elk/) | Logstash pipelines + Kibana dashboards | ELK Stack |

---

## Related Sections

- [[03-technologies-overview|03 — Technologies]] — Kiến thức chi tiết từng công nghệ.
- [[11-projects-overview|11 — Projects]] — Dự án thực tế ứng dụng các template này.
- [[12-code-templates-overview|Trang chủ]] — Engineering Knowledge Base.