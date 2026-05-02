## 🧠 ADR-002 — Real-Time Feature Engineering Layer
### Context

Modelos de fraude dependem de features comportamentais como:

- frequência de transações
- valor médio por usuário
- geolocalização
- device fingerprint

### Decision

Criar um Feature Store em tempo real + batch consistente:

- Redis (features online)
- PostgreSQL / Parquet (offline features)
- Pipeline de sincronização

### Alternatives
- Features dentro do modelo (não escalável)
- Apenas batch features (latência alta)


### Consequences

#### ✔ Consistência entre treino e inferência
#### ✔ Baixa latência (<50ms)
#### ❌ Complexidade de sincronização