"""
Configuration management for voice agent system.
"""
import os
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Vapi Configuration
    vapi_api_key: str
    vapi_phone_number: Optional[str] = None

    # ElevenLabs Configuration
    elevenlabs_api_key: str
    elevenlabs_voice_id: Optional[str] = None

    # Twilio Configuration
    twilio_account_sid: str
    twilio_auth_token: str
    twilio_phone_number: Optional[str] = None

    # OpenAI Configuration
    openai_api_key: str
    openai_model: str = "gpt-4"
    openai_max_tokens: int = 500
    openai_temperature: float = 0.7

    # Application Configuration
    app_env: str = "development"
    app_port: int = 8000
    app_host: str = "0.0.0.0"
    log_level: str = "INFO"

    # Database Configuration
    database_url: Optional[str] = None

    # Webhook Configuration
    webhook_base_url: Optional[str] = None
    webhook_secret: Optional[str] = None

    # Security
    api_secret_key: str
    jwt_secret: Optional[str] = None

    # Feature Flags
    enable_call_recording: bool = True
    enable_transcription: bool = True
    enable_analytics: bool = True

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
