from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "知识库文稿辅助系统"
    app_env: str = "development"
    dify_mock_mode: bool = True
    dify_api_url: str = ""
    dify_api_key: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
