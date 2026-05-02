# 🏗️ Arquitetura do Sistema

O sistema segue arquitetura orientada a eventos:

## Fluxo principal

1. Producer gera transações
2. Kafka ingere eventos
3. Consumer processa dados
4. Modelo ML classifica fraude
5. Resultado é armazenado e visualizado

## Componentes

- Kafka Broker → Streaming de dados
- Producer → Simulação de transações
- Consumer → Processamento em tempo real
- ML Service → Inferência de fraude
- PostgreSQL → Persistência
- Grafana → Visualização

## Fluxo

Producer → Kafka → Consumer → ML Model → DB → Grafana