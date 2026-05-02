FROM python:3.10

WORKDIR /app

# requirements agora está na mesma pasta do Dockerfile
COPY docker/ml/requirements-ml.txt .

RUN pip install --no-cache-dir -r requirements-ml.txt

# mantém acesso ao src porque o context é a raiz
COPY src/ ./src/