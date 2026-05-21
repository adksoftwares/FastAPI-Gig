from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "FastAPI Integration Bridge"
    DEBUG: bool = False
    API_V1_STR: str = "/api/v1"
    
    # System A config
    API_KEY_SYSTEM_A: str = ""
    
    # System B config
    API_KEY_SYSTEM_B: str = ""
    
    # Webhook Secrets
    WEBHOOK_SECRET: str = ""

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)

settings = Settings()
