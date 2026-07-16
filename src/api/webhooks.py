from fastapi import APIRouter, Depends, Request
from fastapi.responses import Response
from twilio.twiml.messaging_response import MessagingResponse

from src.api.schemas import TwilioInboundSMS
from src.core.security import verify_twilio_signature
from src.database.session import get_session
from src.services.user_service import get_user_by_phone, registration_reply
from sqlmodel.ext.asyncio.session import AsyncSession

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


def _twiml_response(xml: str) -> Response:
    return Response(content=xml, media_type="application/xml")


@router.post("/sms", dependencies=[Depends(verify_twilio_signature)])
async def receive_sms(request: Request, session: AsyncSession = Depends(get_session)) -> Response:
    form = await request.form()
    payload = TwilioInboundSMS.model_validate(dict(form))

    user = await get_user_by_phone(session, payload.from_number)
    if user is None:
        return _twiml_response(registration_reply())

    # Recognized user: hand off point for the Supervisor/LangGraph invocation,
    # which is out of scope for this pass. Acknowledge receipt for now.
    response = MessagingResponse()
    response.message("Got it — logging that now.")
    return _twiml_response(str(response))
