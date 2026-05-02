# 🌐 API de Detecção de Fraude

API construída com FastAPI.

## Endpoints

- GET /health → status
- POST /predict → previsão de fraude
- GET /transactions → histórico

## Entrada
JSON com dados da transação

## Saída
- score de fraude
- label (0 ou 1)