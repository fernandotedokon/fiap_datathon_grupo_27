# Model Card - Fraud Detection Model

## 1. Descrição

Modelo supervisionado para classificação de transações como fraude ou legítima.

## 2. Tipo de Modelo

- XGBoost / Random Forest (baseline)
- Output: Probabilidade de fraude

## 3. Features

- Valor da transação
- Horário
- Localização
- Histórico do usuário
- Categoria da compra

## 4. Target

- is_fraud (0 = normal, 1 = fraude)

## 5. Métricas

- ROC-AUC
- Precision (fraude)
- Recall (fraude)
- F1-score

## 6. Treinamento

- Dataset: histórico de transações simuladas
- Split: 70/30
- Validação cruzada: 5 folds

## 7. Viés e Limitações

- Possível bias em classes desbalanceadas
- Dados sintéticos podem não refletir produção

## 8. Uso Responsável

- Não utilizar como único decisor de bloqueio
- Sempre combinar com regras de negócio
