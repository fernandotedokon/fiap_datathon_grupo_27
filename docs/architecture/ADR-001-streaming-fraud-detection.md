## 🧠 ADR-001 — Streaming Fraud Detection Architecture
### Context

Fraude em pagamentos ocorre em tempo real e exige decisão em milissegundos. Processamento batch não atende requisitos de prevenção (apenas detecção tardia).

### Decision

Adotar arquitetura streaming-first baseada em eventos:

- Kafka para ingestão de transações
- Stream processor (Flink / Spark Streaming)
- Serviço de scoring em tempo real
- Persistência em Data Lake para treino

Fluxo:


```bash
Transaction → Kafka → Stream Processing → Feature Service → ML Model → Decision Engine → Action
```



### Alternatives Considered
- Batch ML (ineficiente para fraude)
- Micro-batch (latência alta)
- Streaming puro (complexidade maior)

### Consequences

#### ✔ Detecção em tempo real
#### ✔ Redução de fraude financeira
#### ❌ Maior complexidade de engenharia
#### ❌ Observabilidade mais difícil