import numpy as np
import pandas as pd
import os

np.random.seed(42)


def generate(n=0):

    # =========================
    # # FRAUD RULES LOAD CONFIG
    # =========================
    AMOUNT_THRESHOLD = float(os.getenv("AMOUNT_THRESHOLD", 200))
    AMOUNT_WEIGHT = float(os.getenv("AMOUNT_WEIGHT", 0.4))

    NEW_DEVICE_VALUE = os.getenv("NEW_DEVICE_VALUE", "new_device")
    DEVICE_WEIGHT = float(os.getenv("DEVICE_WEIGHT", 0.3))

    DISTANCE_THRESHOLD = float(os.getenv("DISTANCE_THRESHOLD", 1.0))
    DISTANCE_WEIGHT = float(os.getenv("DISTANCE_WEIGHT", 0.4))

    FRAUD_SCORE_THRESHOLD = float(os.getenv("FRAUD_SCORE_THRESHOLD", 0.6))

    MERCHANT_LAT = float(os.getenv("MERCHANT_LAT", 0.2))
    MERCHANT_LON = float(os.getenv("MERCHANT_LON", 0.2))
    MERCHANT_SUM = float(os.getenv("MERCHANT_SUM", 0.5))

    # =============================
    # # FRAUD RULES - RANDOM CONFIG
    # =============================
    USER_ID_INITIAL = int(os.getenv("USER_ID_INITIAL", 1))
    USER_ID_END = int(os.getenv("USER_ID_END", 500))

    DEVICE_ID_INITIAL = int(os.getenv("DEVICE_ID_INITIAL", 1))
    DEVICE_ID_END = int(os.getenv("DEVICE_ID_END", 300))
    DEVICE_ID_KNOWN = float(os.getenv("DEVICE_ID_KNOWN", 0.95))
    DEVICE_ID_UNKNOWND = float(os.getenv("DEVICE_ID_UNKNOWN", 0.05))

    AMOUNT_RANDOM = float(os.getenv("AMOUNT_RANDOM", 2000))
    USER_LAT_INITIAL = float(os.getenv("USER_LAT_INITIAL", -25))
    USER_LAT_END = float(os.getenv("USER_LAT_END", -20))
    USER_LON_INITIAL = float(os.getenv("USER_LON_INITIAL", -50))
    USER_LON_END = float(os.getenv("USER_LON_END", -45))

    MERCHANT_LAT_INITIAL = float(os.getenv("MERCHANT_LAT_INITIAL", 0))
    MERCHANT_LAT_END = float(os.getenv("MERCHANT_LAT_END", 0.1))
    MERCHANT_LON_INITIAL = float(os.getenv("MERCHANT_LON_INITIAL", 0))
    MERCHANT_LON_END = float(os.getenv("MERCHANT_LON_END", 0.1))


    data = []

    for i in range(n):

        user_id = np.random.randint(USER_ID_INITIAL, USER_ID_END)
        device_id = np.random.choice(
            [f"dev_{np.random.randint(DEVICE_ID_INITIAL, DEVICE_ID_END)}", NEW_DEVICE_VALUE],
            p=[DEVICE_ID_KNOWN, DEVICE_ID_UNKNOWND]
        )

        amount = np.random.exponential(AMOUNT_RANDOM)
        lat = np.random.uniform(USER_LAT_INITIAL, USER_LAT_END)
        lon = np.random.uniform(USER_LON_INITIAL, USER_LON_END)

        merchant_lat = lat + np.random.normal(MERCHANT_LAT_INITIAL, MERCHANT_LAT_END)
        merchant_lon = lon + np.random.normal(MERCHANT_LON_INITIAL, MERCHANT_LON_END)


        """
        user_id = np.random.randint(1, 500)
        device_id = np.random.choice(
            [f"dev_{np.random.randint(1, 300)}", "new_device"],
            p=[0.95, 0.05]
        )

        amount = np.random.exponential(2000)
        lat = np.random.uniform(-25, -20)
        lon = np.random.uniform(-50, -45)

        merchant_lat = lat + np.random.normal(0, 0.1)
        merchant_lon = lon + np.random.normal(0, 0.1)
        """
        # =========================
        # FRAUD RULES (SINAL REAL)
        # =========================
        fraud_score = 0

        if amount > AMOUNT_THRESHOLD:
            fraud_score += AMOUNT_WEIGHT

        if device_id == NEW_DEVICE_VALUE:
            fraud_score += DEVICE_WEIGHT

        #distance = ((lat - merchant_lat)**2 + (lon - merchant_lon)**2) ** 0.5
        distance = ((lat - merchant_lat)**MERCHANT_LAT + (lon - merchant_lon)**MERCHANT_LON) ** MERCHANT_SUM
        if distance > DISTANCE_THRESHOLD:
            fraud_score += DISTANCE_WEIGHT

        is_fraud = 1 if fraud_score > FRAUD_SCORE_THRESHOLD else 0

        data.append([
            amount,
            user_id,
            device_id,
            lat,
            lon,
            merchant_lat,
            merchant_lon,
            is_fraud
        ])

    df = pd.DataFrame(data, columns=[
        "amount", "user_id", "device_id",
        "lat", "lon",
        "merchant_lat", "merchant_lon",
        "target"
    ])

    df.to_csv("/opt/airflow/data/processed/train_fraud.csv", index=False)
    print("Dataset gerado com fraude realista!")

if __name__ == "__main__":
    n = int(os.getenv("FRAUD_GENERATE", 5))
    generate(n)
