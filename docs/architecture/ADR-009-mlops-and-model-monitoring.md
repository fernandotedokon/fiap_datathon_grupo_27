## 🧠 ADR-009 — MLOps & Model Monitoring

### Context

Modelos de fraude degradam com o tempo (concept drift).

### Decision

Implementar:

- MLflow tracking
- Data drift detection (PSI, KS test)
- Retraining automático (pipeline agendado)

### Consequences

#### ✔ Modelo sempre atualizado
#### ✔ Menos falsos positivos
#### ❌ Pipeline complexo