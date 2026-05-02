# System Card - Fraud Detection System

## 1. Visão Geral

Sistema de detecção de fraude em tempo real baseado em arquitetura orientada a eventos.

## 2. Arquitetura

- Ingestão: Kafka Producer
- Processamento: Consumers + ML Service
- Orquestração: Airflow
- Storage:
  - Postgres (transações)
  - MinIO (data lake)
- Model Serving: FastAPI + MLflow
- Observabilidade: Grafana

## 3. Fluxo de Dados

1. Transação entra no Kafka
2. Consumer processa features
3. Modelo ML prevê fraude
4. Resultado armazenado no Postgres
5. Métricas enviadas ao Grafana

## 4. Componentes

- API: FastAPI
- ML Engine: scikit-learn / XGBoost
- Streaming: Kafka
- Orquestração: Airflow

## 5. Limitações

- Latência dependente do Kafka lag
- Model drift não automatizado ainda

## 6. Futuro

- Feature store (Feast)
- Detecção de drift automática
- Multi-model ensemble
