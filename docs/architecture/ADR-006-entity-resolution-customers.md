## 🧠 ADR-006 — Entity Resolution (Customer Identity Graph)

### Context

Fraudsters usam múltiplos dispositivos e contas.

### Decision

Criar grafo de identidade:
- device_id
- CPF/CNPJ hash
- IP address
- behavioral fingerprint

Usar:

- Graph database (Neo4j ou Postgres + recursive queries)

### Consequences

#### ✔ Detecção de fraude organizada
#### ✔ Anti-collusion detection
#### ❌ Infra mais pesada