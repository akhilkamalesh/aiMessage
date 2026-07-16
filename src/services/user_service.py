from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from twilio.twiml.messaging_response import MessagingResponse

from src.core.config import settings
from src.database.models import User


async def get_user_by_phone(session: AsyncSession, phone_number: str) -> User | None:
    result = await session.exec(select(User).where(User.phone_number == phone_number))
    return result.first()


def registration_reply() -> str:
    """TwiML reply pointing an unrecognized number to the web registration flow."""
    response = MessagingResponse()
    response.message(f"Looks like you're new here! Create your profile at {settings.REGISTRATION_URL}")
    return str(response)
