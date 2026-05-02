import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from src.api.main import app
from unittest.mock import patch


@pytest_asyncio.fixture
async def client():
    transport = ASGITransport(app=app)

    async with AsyncClient(
        transport=transport,
        base_url="http://test"
    ) as ac:
        # 🔥 força startup manual
        await app.router.startup()
        yield ac
        await app.router.shutdown()


@pytest.fixture(autouse=True)
def mock_kafka():
    with patch("src.api.main.send_fraud_event") as mock:
        yield mock