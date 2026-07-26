from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    ENVIRONMENT: str = "development"
    
    O9_API_KEY: str = "mock-api-key"
    O9_BASE_URL: str = "https://api.o9solutions.com/v1"
    
    OPENAI_API_KEY: str = "mock-openai-key"
    
    DATABASE_URL: str = "postgresql://user:pass@localhost:5432/supply_chain"
    
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
