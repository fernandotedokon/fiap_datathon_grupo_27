## 🧠 ADR-004 — Real-Time Scoring API

### Context

Modelos precisam responder em tempo real dentro do fluxo de pagamento.

### Decision

Criar serviço:
- FastAPI (ou Go para baixa latência)
- Endpoint /score_transaction
- Cache de features + modelo carregado em memória

### Alternatives
- Batch scoring (inadequado)
- Lambda serverless (latência variável)

### Consequences

#### ✔ Inferência < 50ms
#### ✔ Escalável horizontalmente
#### ❌ Requer observabilidade forte