from pydantic import BaseModel, ConfigDict, Field


class TwilioInboundSMS(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    message_sid: str = Field(alias="MessageSid")
    from_number: str = Field(alias="From")
    to_number: str = Field(alias="To")
    body: str = Field(alias="Body")
