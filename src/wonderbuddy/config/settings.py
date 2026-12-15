from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[3]

class Settings(BaseSettings):
    database_url: str = ""
    groq_api_key: str = ""
    groq_model: str = "openai/gpt-oss-20b"
    groq_timeout_seconds: int = 30
    groq_max_tokens: int = 900
    app_env: str = "development"
    langfuse_public_key: str = ""
    langfuse_secret_key: str = ""
    langfuse_base_url: str = "https://jp.cloud.langfuse.com"
    # Default rates apply to openai/gpt-oss-20b on Groq; update when model/pricing changes.
    groq_input_usd_per_1m_tokens: float = 0.17
    groq_cached_input_usd_per_1m_tokens: float = 0.09
    groq_output_usd_per_1m_tokens: float = 0.36
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @property
    def resolved_database_url(self) -> str:
        if self.database_url:
            return self.database_url
        data_dir = ROOT_DIR / "data"
        data_dir.mkdir(parents=True, exist_ok=True)
        return f"sqlite:///{(data_dir / 'wonderbuddy.db').as_posix()}"

@lru_cache
def get_settings() -> Settings:
    return Settings()
