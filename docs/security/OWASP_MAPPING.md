# OWASP Threat Mapping

## 1. Injection
- Risco: SQL Injection no Postgres
- Mitigação: ORM + queries parametrizadas

## 2. Broken Authentication
- Risco: API fraudada
- Mitigação: JWT + refresh token

## 3. Data Exposure
- Risco: vazamento de transações
- Mitigação: criptografia + IAM

## 4. Kafka Security
- Risco: consumo indevido de eventos
- Mitigação: ACL + SASL

## 5. Model Poisoning
- Risco: dados maliciosos no treino
- Mitigação: validação de input + data validation pipeline

## 6. Observabilidade Attack
- Risco: manipulação de métricas
- Mitigação: Grafana auth + read-only dashboards
