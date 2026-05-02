# Red Team Report - Fraud Detection System

## 1. Objetivo

Simular ataques ao sistema para identificar vulnerabilidades.

## 2. Cenários Testados

### 2.1 API Abuse
- Tentativa de brute force em endpoints
- Resultado: mitigado via rate limiting (parcial)

### 2.2 Kafka Flooding
- Envio massivo de eventos
- Resultado: risco de lag alto

### 2.3 Payload Injection
- Inserção de payloads maliciosos
- Resultado: sem sanitização completa em consumer

### 2.4 Token Replay
- Reuso de JWT expirado
- Resultado: bloqueado corretamente

## 3. Achados Críticos

- Falta de circuit breaker no consumer
- Ausência de schema validation no Kafka

## 4. Recomendações

- Implementar schema registry (Avro/Protobuf)
- Adicionar rate limit no Kafka producer
- Implementar WAF na API
