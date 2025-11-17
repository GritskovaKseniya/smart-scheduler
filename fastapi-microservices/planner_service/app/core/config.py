from pydantic import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Planner Service"
    api_version: str = "v1"
    database_url: str = "postgresql://user:password@localhost/planner_db"
    secret_key: str = "your_secret_key"
    debug: bool = False

    class Config:
        env_file = ".env"

settings = Settings()