-- =============================================================================
-- Dados de fraude fictícios para demonstração do agente de análise
-- =============================================================================

CREATE TABLE IF NOT EXISTS predictions (
    id SERIAL PRIMARY KEY,
    user_id INT,
    amount FLOAT,
    fraud_score FLOAT,
    is_fraud BOOLEAN,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- =============================================================================
-- 2026
-- =============================================================================
INSERT INTO predictions (user_id, amount, fraud_score, is_fraud) VALUES
                            (123, 3500.0, 0.5599999999999999, true),
                            (124, 5500.0, 0.5599999999999999, true),
                            (124, 5500.0, 0.5599999999999999, true),
                            (124, 5500.0, 0.5599999999999999, true),
                            (103, 1825.0, 0.7599999999999999, false),
                            (104, 125.0, 0.7599999999999999, false),
                            (105, 125.0, 0.7599999999999999, false);


-- =============================================================================
-- Índices para consultas analíticas eficientes
-- =============================================================================
CREATE INDEX IF NOT EXISTS idx_predictions_user_id     ON predictions (user_id);
CREATE INDEX IF NOT EXISTS idx_predictions_amount      ON predictions (amount);
CREATE INDEX IF NOT EXISTS idx_predictions_fraud_score ON predictions (fraud_score);

