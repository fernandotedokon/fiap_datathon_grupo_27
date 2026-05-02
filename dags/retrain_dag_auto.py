from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator, BranchPythonOperator
from airflow.operators.empty import EmptyOperator
from datetime import datetime, timedelta

import pandas as pd
import requests
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from airflow.utils.log.logging_mixin import LoggingMixin

# =========================
# CONFIG
# =========================
FILE_PATH = "/data/processed/train_fraud.csv"
API_URL = "http://api:8000/predict"

MAX_RETRIES = 3
TIMEOUT = 5
BACKOFF_FACTOR = 2
MAX_WORKERS = 10

log = LoggingMixin().log

default_args = {
    "owner": "airflow",
    "retries": 1,
    "retry_delay": timedelta(minutes=1)
}

# =========================
# FUNÇÕES
# =========================

def check_dataset():
    if not os.path.exists(FILE_PATH):
        log.warning("Arquivo não existe")
        return "skip_predict"

    df = pd.read_csv(FILE_PATH)

    if df.empty:
        log.warning("Arquivo vazio")
        return "skip_predict"

    log.info(f"Dataset OK: {len(df)} linhas")
    return "run_predict"


def send_request_with_retry(payload):
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.post(API_URL, json=payload, timeout=TIMEOUT)

            if response.status_code == 200:
                return response.json()

            log.warning(
                f"Erro API {response.status_code}: {response.text} | tentativa {attempt}"
            )

        except Exception as e:
            log.warning(f"Erro request tentativa {attempt}: {e}")

        time.sleep(BACKOFF_FACTOR ** attempt)

    log.error(f"Falha definitiva payload: {payload}")
    return None


def run_predict_from_csv():
    if not os.path.exists(FILE_PATH):
        raise Exception("Arquivo não encontrado")

    df = pd.read_csv(FILE_PATH)

    if df.empty:
        raise Exception("Dataset vazio")

    log.info(f"Iniciando processamento: {len(df)} registros")

    records = df.to_dict(orient="records")

    results = []
    failures = 0

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = [
            executor.submit(send_request_with_retry, {
                "amount": float(row["amount"]),
                "user_id": int(row["user_id"]),
                "device_id": str(row["device_id"]),
                "lat": float(row["lat"]),
                "lon": float(row["lon"]),
                "merchant_lat": float(row["merchant_lat"]),
                "merchant_lon": float(row["merchant_lon"]),
            })
            for row in records
        ]

        for future in as_completed(futures):
            result = future.result()

            if result:
                results.append(result)
            else:
                failures += 1

    total = len(records)
    success = len(results)

    log.info(f"Total: {total} | Sucesso: {success} | Falhas: {failures}")

    if failures > total * 0.3:
        raise Exception("Muitas falhas na API (>30%)")

    if results:
        output_path = "/data/processed/predictions.csv"
        pd.DataFrame(results).to_csv(output_path, index=False)
        log.info(f"Resultados salvos em {output_path}")


# =========================
# DAG
# =========================

with DAG(
    "fraud_retraining_auto",
    default_args=default_args,
    start_date=datetime(2026, 4, 27),
    schedule_interval="@daily",
    catchup=False,
    is_paused_upon_creation=False,
    tags=["fraud", "ml", "production"]
) as dag:

    generate_data_auto = BashOperator(
        task_id="generate_dataset_auto",
        bash_command="python /opt/airflow/src/data/generate_dataset.py"
    )

    check_data = BranchPythonOperator(
        task_id="check_dataset_not_empty",
        python_callable=check_dataset
    )

    predict_auto = PythonOperator(
        task_id="run_predict",
        python_callable=run_predict_from_csv
    )

    skip = EmptyOperator(task_id="skip_predict")

    # =========================
    # TESTES (mantidos)
    # =========================

    predict_fraude_auto = BashOperator(
        task_id="run_predict_fraud_auto",
        bash_command="""
        curl -s -X POST http://api:8000/predict \
        -H "Content-Type: application/json" \
        -d '{
            "amount": 2500,
            "user_id": 123,
            "device_id": "new_device",
            "lat": -23.5,
            "lon": -46.6,
            "merchant_lat": -23.4,
            "merchant_lon": -46.5
        }'
        """
    )

    predict_no_fraude_auto = BashOperator(
        task_id="run_predict_no_fraud_auto",
        bash_command="""
        curl -s -X POST http://api:8000/predict \
        -H "Content-Type: application/json" \
        -d '{
            "amount": 1825,
            "user_id": 103,
            "device_id": "dev_271",
            "lat": -24.5,
            "lon": -49.6,
            "merchant_lat": -24.7,
            "merchant_lon": -49.0
        }'
        """
    )

    end = EmptyOperator(task_id="end")

    # =========================
    # FLUXO
    # =========================

    generate_data_auto >> check_data

    check_data >> predict_auto
    check_data >> skip

    # produção
    predict_auto >> end
    skip >> end

    # testes (rodam após geração de dados, independentes)
    generate_data_auto >> predict_fraude_auto >> predict_no_fraude_auto >> end