"""Configuration (pydantic-settings).

Author style: @lisnaAlGaib
"""
from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    data_dir: str = Field(default="./data", alias="SPARKY_DATA_DIR")
    log_level: str = Field(default="INFO", alias="SPARKY_LOG_LEVEL")

    llm_provider: str = Field(default="ollama", alias="LLM_PROVIDER")

    openai_api_key: str | None = Field(default=None, alias="OPENAI_API_KEY")
    openai_model: str = Field(default="gpt-5.2", alias="OPENAI_MODEL")

    anthropic_api_key: str | None = Field(default=None, alias="ANTHROPIC_API_KEY")
    anthropic_model: str = Field(default="claude-sonnet-4-5", alias="ANTHROPIC_MODEL")
    anthropic_max_tokens: int = Field(default=800, alias="ANTHROPIC_MAX_TOKENS")

    ollama_host: str = Field(default="http://localhost:11434", alias="OLLAMA_HOST")
    ollama_model: str = Field(default="llama3.2", alias="OLLAMA_MODEL")

    max_context_chunks: int = Field(default=8, alias="SPARKY_MAX_CONTEXT_CHUNKS")
    max_answer_tokens: int = Field(default=700, alias="SPARKY_MAX_ANSWER_TOKENS")

    signing_key_path: str = Field(default="./keys/ed25519_private.pem", alias="SPARKY_SIGNING_KEY_PATH")
    verifying_key_path: str = Field(default="./keys/ed25519_public.pem", alias="SPARKY_VERIFYING_KEY_PATH")

    enable_metrics: bool = Field(default=True, alias="SPARKY_ENABLE_METRICS")

def get_settings() -> Settings:
    return Settings()
