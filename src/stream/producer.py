# src/stream/producer.py
import json
import numpy as np
from kafka import KafkaProducer
import os

producer = None


def convert(o):
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if hasattr(o, "item"):
        return o.item()
    raise TypeError


def get_producer():
    global producer

    if producer is None:
        try:
            producer = KafkaProducer(
                bootstrap_servers=os.getenv("KAFKA_BOOTSTRAP", "kafka:9092"),
                value_serializer=lambda v: json.dumps(v, default=convert).encode("utf-8"),
                request_timeout_ms=5000,
                retries=3,
            )
        except Exception as e:
            print(f"[Kafka WARNING] Producer não iniciado: {e}")
            producer = None

    return producer


   
def send_fraud_event(event: dict):
    p = get_producer()

    if p is None:
        print("[Kafka INFO] Evento ignorado (Kafka indisponível):", event)
        return

    p.send("fraud_alerts", event)
    p.flush()

