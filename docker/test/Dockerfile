FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

# 🔧 deps de sistema
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# instala dependencia da API
COPY docker/api/requirements-api.txt .
RUN pip install --no-cache-dir -r requirements-api.txt

# instala deps de teste (da pasta docker/test)
ARG INSTALL_TEST=true
COPY docker/test/requirements-test.txt .

RUN if [ "$INSTALL_TEST" = "true" ] ; then \
    pip install --no-cache-dir -r requirements-test.txt ; \
    fi

# copia código completo
COPY . .

# comando default (sobrescrito pelo docker-compose)
CMD ["pytest", "-v"]