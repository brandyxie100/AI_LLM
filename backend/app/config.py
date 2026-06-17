"""Application configuration from environment variables."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# backend/app/config.py -> repo root is parents[2]
_REPO_ROOT = Path(__file__).resolve().parents[2]
_BACKEND_ROOT = Path(__file__).resolve().parents[1]

_ENV_CANDIDATES = (
    _REPO_ROOT / ".env",
    _BACKEND_ROOT / ".env",
    Path(".env"),
)


def _resolve_env_files() -> tuple[str, ...]:
    """Collect existing .env files; repo root first."""
    found = tuple(str(path) for path in _ENV_CANDIDATES if path.is_file())
    return found if found else (".env",)


class Settings(BaseSettings):
    """Runtime settings loaded from environment."""

    model_config = SettingsConfigDict(
        env_file=_resolve_env_files(),
        extra="ignore",
    )

    database_url: str = "sqlite+aiosqlite:///./kid_ai.db"
    openai_api_key: str = ""
    openai_api_base: str = "https://api.openai.com/v1"
    openai_model: str = "gpt-4o-mini"
    deepseek_api_key: str = ""
    deepseek_api_base: str = "https://api.deepseek.com/v1"
    deepseek_model: str = "deepseek-reasoner"
    anthropic_api_key: str = ""
    anthropic_base_url: str = "https://api.anthropic.com"
    anthropic_model: str = "claude-sonnet-4-6"
    jwt_secret: str = "dev-secret-change-in-production"
    cors_origins: str = "http://localhost:3000"
    demo_tenant_id: str = "demo-tenant-001"

    @property
    def cors_origin_list(self) -> list[str]:
        """Parse comma-separated CORS origins."""
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]

    @property
    def anthropic_api_base_normalized(self) -> str:
        """Anthropic SDK expects host without trailing /v1."""
        url = self.anthropic_base_url.rstrip("/")
        if url.endswith("/v1"):
            url = url[:-3]
        return url or "https://api.anthropic.com"

    @property
    def configured_llm_providers(self) -> list[str]:
        """Providers with API keys, in preferred fallback order."""
        providers: list[str] = []
        if self.openai_api_key.strip():
            providers.append("openai")
        if self.deepseek_api_key.strip():
            providers.append("deepseek")
        if self.anthropic_api_key.strip():
            providers.append("anthropic")
        return providers

    @property
    def use_mock_llm(self) -> bool:
        """Use mock LLM when no provider API key is configured."""
        return not self.configured_llm_providers


settings = Settings()
