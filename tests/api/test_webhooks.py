import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession

from src.api.main import app
from src.core.config import settings
from src.database.models import User
from src.database.session import get_session

settings.TWILIO_VALIDATE_SIGNATURE = False

test_engine = create_async_engine("sqlite+aiosqlite:///:memory:")
test_session_factory = async_sessionmaker(test_engine, expire_on_commit=False, class_=AsyncSession)


async def _override_get_session():
    async with test_session_factory() as session:
        yield session


app.dependency_overrides[get_session] = _override_get_session


@pytest.fixture(autouse=True)
async def setup_db():
    async with test_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)
    yield
    async with test_engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.drop_all)


async def _post_sms(from_number: str, body: str = "bench 225x5x3 rpe 8"):
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        return await client.post(
            "/webhooks/sms",
            data={
                "MessageSid": "SM123",
                "From": from_number,
                "To": "+10000000000",
                "Body": body,
            },
        )


async def test_unregistered_number_gets_registration_link():
    response = await _post_sms("+15551234567")
    assert response.status_code == 200
    assert "register" in response.text.lower() or settings.REGISTRATION_URL in response.text


async def test_known_number_gets_acknowledgment():
    async with test_session_factory() as session:
        session.add(User(phone_number="+15559876543", is_verified=True))
        await session.commit()

    response = await _post_sms("+15559876543")
    assert response.status_code == 200
    assert "got it" in response.text.lower()
