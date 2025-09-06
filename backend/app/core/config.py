from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://admin:123456@db:5432/hxjdb"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

settings = Settings()
