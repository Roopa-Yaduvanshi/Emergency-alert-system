from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    SMTP_SERVER: str
    SMTP_PORT: int
    EMAIL_USER: str
    EMAIL_PASS: str
    TWILIO_SID: str
    TWILIO_AUTH_TOKEN: str
    TWILIO_PHONE: str

    class Config:
        env_file = ".env"

settings = Settings()
