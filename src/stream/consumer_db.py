import json
import os
import psycopg2
import time
import traceback
from kafka import KafkaConsumer
from dotenv import load_dotenv

load_dotenv()

KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
TOPIC = os.getenv("KAFKA_TOPIC", "fraud-alerts")

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "fraud")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "postgres")

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )

def save_to_db(conn, data):
    with conn.cursor() as cur:
        cur.execute("""
            INSERT INTO fraud_alerts (transaction_id, user_id, amount, score, location)
            VALUES (%s, %s, %s, %s, %s)
        """, (
            data.get("transaction_id"),
            data.get("user_id"),
            data.get("amount"),
            data.get("score"),
            data.get("location")
        ))
    conn.commit()

def main():
    conn = get_connection()

    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP,
        value_deserializer=lambda x: json.loads(x.decode("utf-8")),
        group_id="fraud-db-consumer",
        auto_offset_reset="earliest",
        enable_auto_commit=True
    )

    print("[START] Consumer de Persistência iniciado...")

    for message in consumer:
        try:
            save_to_db(conn, message.value)
            print(f"[DB] Salvo: {message.value.get('transaction_id')}")
        except Exception:
            print("[ERROR] Falha ao salvar no banco")
            traceback.print_exc()
            conn.rollback()
            time.sleep(2)

if __name__ == "__main__":
    main()