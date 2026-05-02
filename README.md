

# 📈 Plataforma de Detecção de Fraude em Tempo Real para Sistemas Financeiros
**Powered by Group 27, 6MLET**

### Detecta e previne transações fraudulentas em tempo real utilizando pipelines de streaming escaláveis, modelos de machine learning e práticas de MLOps.



## 🧠 Visão Geral

📌 Visão Geral

Este projeto implementa um sistema completo de detecção de fraude capaz de:

- Processar transações em tempo real
- Avaliar risco de fraude com modelos de machine learning
- Disparar alertas e ações automaticamente
- Monitorar a saúde do sistema e performance do modelo

A arquitetura foi projetada para ser escalável, observável e pronta para produção.



## 🔥 Arquitetura

Componentes principais:

- Orquestração → Airflow
- Machine Learning → Modelo de predição
- Armazenamento → PostgreSQL / Data Lake
- Processamento de Streaming → Kafka Producer, Consumers (análise de fraude)
- Monitoramento → Prometheus + Grafana
- Rastreamento de Modelos → MLflow


🏗️ Visão geral
```bash
                                                  ┌───────────────────────┐
                                                  │  Airflow (orquestra)  │
                                                  └──────────┬────────────┘
                                                             │
                                ┌────────────────────────────┼──────────────────────────┐
                                │                            │                          │
                                ▼                            ▼                          ▼
                           📊 Ingestão               🤖 Treinamento             🔁 Re-training
                           (pipelines)                 (ML pipeline)         (schedule diário/hora/minuto)
                                │                            │
                                ▼                            ▼
                            Data Lake                 MLflow Tracking
                            (MinIO/S3)                 (experimentos)
                                 │                           │
                                 └────────────────────┬──────┘
                                                      ▼
                                            📦 Modelo versionado
                                                      │
                                                      ▼
                                             🚀 API de Previsão
                                            (FastAPI predictions)
                                                      │
                                                      ▼
                      ┌──────────────────────────┐─────────────────────────────┐────────────────────────────┐
                      │                          ▼                             ▼                            ▼
                      │                  ┌────────────┐                 ┌────────────────┐                Agente
                      │                  │💾 Persist  │                 │ Kafka Producer │                  │
                      │                  │ (Banco db) │                 │ (fraud-alerts) │             💾 Query
                      │                  └────────────┘                 └───────┬────────┘               Banco DB
                      │                                                         │
                      ▼                                          ┌──────────────┼──────────────┐
    📡 Monitoramento & Observabilidade                           │              │              │
       ┌──────────────┬──────────────┐                    💾 Persist      📧 Notify    ⚙️ Orchestrator
       ▼              ▼              ▼                       Consumer        Consumer        Consumer
   Prometheus      Grafana       Alertmanag                      │              │              │
  (metrics)     (dashboards)     (alertas)                    Banco DB          Email         Airflow
                                                                 │              │              │
                                                                 └──────────────┬──────────────┘
                                                                                │
                                                                                ▼  
                                                               📡 Monitoramento & Observabilidade 
                                                                  ┌──────────────┬──────────────┐  
                                                                  ▼              ▼              ▼                                                                               
                                                              Prometheus      Grafana       Alertmanag 
                                                              (metrics)     (dashboards)     (alertas)
```




## 🧱 Estrutura do Projeto

```bash
fiap-datathon-grupo-27/
│
│── github/
│   └── workflows/
│       ├── ci-cd.yml
│       ├── deploy.py
│       ├── monitor.py
│       └── train.py
│
├── dags/
│   ├── ingestion_dag.py
│   └── retrain_dag_auto.py
│
├── data/
│   └── raw/
│   │   └── transactions.py
│   └── processed/
│       ├── train.py
│       └── train_train_fraud.py
│
├── src/
│   ├── api/
│   │   ├── main.py
│   │   ├── metrics.py
│   │   ├── model.pkl
│   │   ├── schemas.py
│   │   └── service.py
│   ├── data/
│   │   └── generate_dataset.py
│   ├── db/
│   │   ├── database.py
│   │   ├── ini.sql
│   │   └── repository.py
│   ├── domain/
│   │   └── fraud_rules.py
│   ├── features/
│   │   └── build_features.py
│   ├── models/
│   │   ├── explain.py
│   │   ├── predict.py
│   │   └── train.py
│   ├── monitoring/
│   │   ├── drift.py
│   │   └── prometheus.yml
│   └── stream/
│   │   ├── consumer_db.py
│   │   ├── consumer_email.py
│   │   └── producer.py
│   ├── agente/
│   │   ├── .env
│   │   ├── agent.py
│   │   ├── docker-compose.yml
│   │   ├── Dockerfile
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── pyproject.toml
│   │   ├── README.md
│   │   └── seed.sql
│   │
├── tests/
│   └── unit/
│   │   ├── condtest.py
│   │   ├── test_build_feature.py
│   │   └── test_fraud_rules.py
│   └── integration/
│       ├── condtest.py
│       ├── test_predict_flow.py
│       └── test_predict.py
│
├── docs/
│   ├── architecture/
│   └── security/
│   
├── infra/
│   └── prometheus.yml
│
├── models/
│   └── model.pkl
│
├── monitoring/
│   ├── alerts.yml
│   └── prometheus.yml
│
├── docker/
│   ├── airflow/
│   │   ├── Dockerfile
│   │   └── requirements-airflow.txt
│   ├── api/
│   │   ├── Dockerfile
│   │   └── requirements-api.txt
│   ├── ml/
│   │   ├── Dockerfile
│   │   └── requirements-ml.txt
│   ├── stream/
│   │   ├── Dockerfile
│   │   └── requirements-consumer.txt
│   └── test/
│       ├── Dockerfile
│       └── requirements-test.txt
│
├── configure.env
├── docker-compose.yml
├── docker-compose.test.yml
│
└── README.md
     
```


## ⚙️ Tecnológica

- Orquestração: Airflow
- Backend: Python (FastAPI)
- Streaming: Kafka
- Machine Learning: Scikit-learn / PyTorch
- Banco de Dados: PostgreSQL
- Observabilidade: Prometheus + Grafana
- MLOps: MLflow + MinIO
- Containerização: Docker + Docker Compose


## 🔄 Fluxo de Dados
1. A ingestão dos dados são orquestrados no Airflow.
2. Eventos da transação são avaliados pelo modelo de ML calcula a probabilidade de fraude.
3. Todas as operações e os resultados são armazenados, alertas são gerados.
4. A transação com score de fraude, são publicados no Kafka.
5. Um consumidor processa e envia email ao cliente.
6. Métricas são expostas para o Prometheus
7. Dashboards exibem padrões de fraude no Grafana


## 🧪 Modelo
- Tipo: Classificação (Fraude vs Não Fraude)
- Features: Comportamento da transação, frequência, valor, padrões de geo localização
- Saída: Score de probabilidade de fraude

Mais detalhes estão disponíveis no Model Card.


## 📊 Observabilidade

- Métricas: Taxa de fraude, latência, throughput
- Dashboards: Grafana
- Logs: Estruturados
- Alertas: Picos de fraude e falhas no sistema


## 🔐 Segurança e Conformidade

- Autenticação via JWT para endpoints protegidos
- Tratamento de dados alinhado à LGPD
- Boas práticas baseadas em OWASPma


## ⚙️ Como Executar

### 1. Clonar o repositório

```bash
git clone <https://github.com/fernandotedokon/fiap_datathon_grupo_27.git>

cd fiap_datathon_grupo_27
```



### 2. Suba o serviço com Docker Compose

```bash
docker compose up --build
```


## 🐳 Como Executar o Projeto via docker

1. Dockerfile único (único para API e Streamlit)
2. docker-compose.yml 
3. docker-compose.test.yml 
4. Estrutura de pastas recomendada
5. Como subir tudo com um comando

#### 📦 Requisitos

- Ter Docker instalado e inicializado
- Docker estar integrado WSL

### 1. Configure as variáveis de ambiente

- Edite .env e insira as configurações do email 
```bash
cp configure.env

SMTP_SERVER=XXXXXXXXXX
EMAIL_USER=XXXXXXXXXX
EMAIL_PASS=XXXXXXXXXX
EMAIL_TO=XXXXXXXXXX
```
- Gerar chave para Airflow
```bash
Execute "python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())""
AIRFLOW__CORE__FERNET_KEY=XXXXXX
```


### 2. Como subir plataforma e teste, estando na raiz do projeto:
```bash
docker compose -f docker-compose.yml -f docker-compose.test.yml up --build

docker-compose build
docker-compose up --build
```
Ou em modo background:
```bash
docker-compose up -d
```

### 3. Como subir agente, tem que estar na pasta src/agente:
```bash
docker-compose build
docker-compose up --build
```


### 🌐 Acesso dos Serviços disponiveis

| Serviço    | URL                                                            |
| ---------- | -------------------------------------------------------------- |
| Airflow    | [http://localhost:8080](http://localhost:8080)                 | 
| API        | [http://localhost:8000/docs](http://localhost:8000/docs)       |
| Metrics    | [http://localhost:8000/metrics](http://localhost:8000/metrics) |
| Prometheus | [http://localhost:9090](http://localhost:9090)                 |
| Grafana    | [http://localhost:3000](http://localhost:3000)                 |
| MLflow     | [http://localhost:5000](http://localhost:5000)                 |
| KAFKA UI   | [http://localhost:8081](http://localhost:8081)                 |
| API Agente | [http://localhost:8001/docs](http://localhost:8001/docs)       |





## 📊 Estrutura do Dashboard (Grafana)

### 🔴 KPI (topo)

- Total de transações
- Total de fraudes
- Taxa de fraude (%)


### 📈 Série Temporal (Fraudes ao longo do tempo)

- Fraudes por tempo
```bash
SELECT 
  date_trunc('minute', created_at) AS time,
  COUNT(*) FILTER (WHERE is_fraud = true) AS fraudes
FROM predictions
GROUP BY time
ORDER BY time;
```


### 📊 Queries no Grafana (via Prometheus)

Taxa de fraude:

```bash
rate(fraud_predictions_total[5m]) / rate(transactions_total[5m])
```

Volume:
```bash
rate(transactions_total[1m])
```



## Integração com MLflow

- No pipeline:

```bash
import mlflow

mlflow.log_metric("fraud_rate", frauds / total)
mlflow.log_metric("avg_amount", avg_amount)
mlflow.log_metric("fraud_count", frauds)
```

- comparar versões do modelo
- detectar drift





## ✅ Como testar e validar cada etapa do projeto

### ⚙️ 1. Orquestração — Airflow

- ache Airflow

Responsável por:
  - gerar dataset
  - treinar modelo
  - validar modelo
  

🔁 DAG ideal:
```bash
generate_data
    ↓
train_model
    ↓
evaluate_model
    ↓
register_model (MLflow)
    ↓
deploy_model
```


### 🤖 2. MLflow (coração do ML)

MLflow

📌 Tracking:
- accuracy
- precision
- recall
- AUC

📌 Registry:
- versiona modelos
- staging / production

📌 Experiments:
- compara runs

💡 Fluxo real:
```bash
Train → Log metrics → Register model → Promote to production
```



### 🚀 3. API de Fraude (serving)

Exemplo
```bash
POST /predict
```

#### 3.1 Envie uma requisição de teste 

- Simular Transação normal

```bash
curl -X 'POST' \
  'http://localhost:8000/predict' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
 "amount": 1825,
  "user_id": 103,
  "device_id": "dev_271",
  "lat": -24.5,
  "lon": -49.6,
  "merchant_lat": -24.7,
  "merchant_lon": -49.0
} '
```

Exemplo de resposta:
```json
{
  "fraud_score": 0.47,
  "rule_score": 0.4,
  "model_score": 0.5,
  "is_fraud": false
}
```

- Simular Transação Fraude

```bash
curl -X 'POST' \
  'http://localhost:8000/predict' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
 "amount": 1257,
  "user_id": 103,
  "device_id": "new_device",
  "lat": -24.5,
  "lon": -49.6,
  "merchant_lat": -24.7,
  "merchant_lon": -49.0
}
'
```
Exemplo de resposta:
```json
{
  "fraud_score": 0.5599999999999999,
  "rule_score": 0.7,
  "model_score": 0.5,
  "is_fraud": true
}
```



#### 3.2 Envie uma requisição de teste para agente

```bash
curl -s -X POST http://localhost:8001/invoke \
  -H "Content-Type: application/json" \
  -d '{"message": "Qual valor total de fraude?"}' \
  | python3 -m json.tool
```

Exemplo de resposta:

```json
{
  "output": "O valor total da fraude é de 20.000 reais...",
  "tools_used": ["search_database", "calculate"],
  "token_count": 1842,
  "step_count": 4,
  "duration_ms": 12350
}
```




🔗 API carrega modelo do MLflow
```bash
model = mlflow.pyfunc.load_model("models:/fraud-model/Production")
```



### 📊 4. Monitoramento (Grafana + Prometheus)

📈 O que monitorar:
API:
  - requests/sec
  - latency
  - error rate
ML:
  - drift de dados
  - drift de features
  - queda de performance

📊 Dashboard Grafana KPI:
  - Total de Transações
  - Total de Fraudes
  - Taxa de Fraude(%)
  - Série Temporal (Fraudes ao longo do tempo) 



### 🚨 5. Alertas (Alertmanager)

- Alertmanager

🔴 alerta crítico:
  - fraude subiu 300%

🟡 alerta médio:
  - latência > 500ms

🔴 alerta ML:
  - AUC caiu abaixo de 0.75





