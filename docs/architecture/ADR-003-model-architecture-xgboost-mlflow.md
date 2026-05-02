## 🧠 ADR-003 — ML Model Strategy (XGBoost + MLflow)

### Context

Fraude é altamente desbalanceada e tabular.

### Decision

Usar:

- XGBoost como modelo principal
- MLflow para tracking
- A/B testing de modelos


### Alternatives
- Deep Learning (overkill)
- Regras puras (baixa cobertura)
- Isolation Forest apenas (baixa precisão supervisionada)

### Consequences

#### ✔ Alta performance em dados tabulares
#### ✔ Interpretabilidade razoável
#### ❌ Precisa tuning contínuo