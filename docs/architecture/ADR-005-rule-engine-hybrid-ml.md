## 🧠 ADR-005 — Hybrid Rule + ML Decision Engine

### Context

Fraude não pode depender apenas de ML.

### Decision

Sistema híbrido:


```bash
Rules Engine + ML Score → Risk Aggregator → Final Decision
```


Exemplo:

- ML Score > 0.85 → block
- Rule match (blacklist) → block
- Medium score → manual review

### Alternatives
- Only ML (risco de falsos negativos)
- Only rules (não escala)

### Consequences

#### ✔ Alta segurança
#### ✔ Explicabilidade
#### ❌ Mais complexidade de decisão