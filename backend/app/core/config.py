from pydantic_settings import BaseSettings
from pydantic import Field
from typing import List

class Settings(BaseSettings):
    app_env: str = Field(default="development", alias="APP_ENV")
    api_host: str = Field(default="0.0.0.0", alias="API_HOST")
    api_port: int = Field(default=8000, alias="API_PORT")

    mongodb_uri: str = Field(default="mongodb://localhost:27017", alias="MONGODB_URI")
    mongodb_db: str = Field(default="portfolio_allocation", alias="MONGODB_DB")

    gemini_api_key: str = Field(default="", alias="GEMINI_API_KEY")

    cors_origins: List[str] = Field(default_factory=lambda: ["http://localhost:5173"], alias="CORS_ORIGINS")

    model_config = {
        "env_file": ".env",
        "case_sensitive": False,
        "env_nested_delimiter": ",",
    }

settings = Settings()