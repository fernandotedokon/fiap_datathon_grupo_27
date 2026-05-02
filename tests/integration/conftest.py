import pytest
from fastapi.testclient import TestClient

# ajuste aqui conforme sua estrutura real
from src.api.main import app


@pytest.fixture(scope="session")
def client():
    """
    Cliente HTTP de teste reutilizado para toda a sessão de testes.
    Evita recriação da aplicação a cada teste.
    """
    with TestClient(app) as c:
        yield c
