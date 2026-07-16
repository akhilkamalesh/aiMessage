from fastapi import HTTPException, Request, status
from twilio.request_validator import RequestValidator

from src.core.config import settings


async def verify_twilio_signature(request: Request) -> None:
    """Validate the X-Twilio-Signature header against the request URL + form body.

    Twilio signs the exact URL it POSTed to, so this must run behind the same
    scheme/host that Twilio was configured with (watch for reverse-proxy rewrites).
    """
    if not settings.TWILIO_VALIDATE_SIGNATURE:
        return

    signature = request.headers.get("X-Twilio-Signature", "")
    form = await request.form()
    validator = RequestValidator(settings.TWILIO_AUTH_TOKEN)

    if not validator.validate(str(request.url), dict(form), signature):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Twilio signature")
