from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Data Service"
    api_version: str = "v1"
    database_url: str
    secret_key: str
    debug: bool = False

    class Config:
        env_file = ".env"

settings = Settings()