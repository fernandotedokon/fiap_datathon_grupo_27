FROM python:3.11

WORKDIR /app

COPY docker/stream/requirements-consumer.txt .
RUN pip install --no-cache-dir -r requirements-consumer.txt

COPY . .

CMD ["python", "-m", "src.stream.consumer_email"]