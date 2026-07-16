from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/aimessage"

    TWILIO_ACCOUNT_SID: str = ""
    TWILIO_AUTH_TOKEN: str = ""
    TWILIO_VALIDATE_SIGNATURE: bool = True

    GROQ_API_KEY: str = ""

    REGISTRATION_URL: str = "https://aimessage.app/register"


settings = Settings()
