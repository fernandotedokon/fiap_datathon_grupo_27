## 🧠 ADR-008 — Data Lake & Event Streaming Layer

### Context

Dados precisam ser armazenados para treino e auditoria.

### Decision
- Data Lake (S3 / MinIO)
- Kafka como backbone de eventos
- Parquet para histórico

### Consequences

#### ✔ Histórico completo de transações
#### ✔ Treinamento ML consistente
#### ❌ Custo de storage e governança