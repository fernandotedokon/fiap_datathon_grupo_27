## 🧠 ADR-007 — Alerting & Case Management System

### Context

Nem toda fraude deve ser bloqueada automaticamente.

### Decision

Sistema de alertas:
- Kafka → Alert Service
- Integração com dashboard (Grafana / Kibana)
- Case management (status: open / investigating / closed)

### Consequences

#### ✔ Workflow de investigação
#### ✔ Auditoria completa
#### ❌ Necessidade de operação humana