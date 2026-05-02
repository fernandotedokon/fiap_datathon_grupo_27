import json
import os
import smtplib
import time
import traceback
from email.mime.text import MIMEText
from kafka import KafkaConsumer
from dotenv import load_dotenv

load_dotenv()

KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
TOPIC = os.getenv("KAFKA_TOPIC_EMAIL", "fraud-email-alerts")

SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")
EMAIL_TO = os.getenv("EMAIL_TO")

def send_email(subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_USER
    msg["To"] = EMAIL_TO

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(EMAIL_USER, EMAIL_PASS)
        server.send_message(msg)

def process_message(message):
    data = json.loads(message.value)

    score = data.get("score", 0)
    transaction_id = data.get("transaction_id")

    if score >= 0.5:
        subject = f"FRAUDE CRÍTICA - Transação {transaction_id}"
        body = json.dumps(data, indent=2)

        send_email(subject, body)
        print(f"[EMAIL] Alerta enviado para transação {transaction_id}")

def main():

    # =========================
    # KAFKA CONSUMER - NAO ENVIAR NO CONSUMER
    # =========================
    
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP,
        value_deserializer=lambda x: json.loads(x.decode("utf-8")),
        group_id="fraud-email-consumer",
        auto_offset_reset="earliest",
        enable_auto_commit=True
    )
    

    print("[START] Consumer de Email iniciado...")

    for message in consumer:
        try:
            process_message(message)
        except Exception as e:
            print("[ERROR] Falha ao processar mensagem")
            traceback.print_exc()
            time.sleep(2)

if __name__ == "__main__":
    main()