"""Part of SaaS Boilerplate by Viprasol Tech Private Limited (https://viprasol.com).

Application settings sourced from the environment via pydantic-settings.
"""

from __future__ import annotations

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration for the SaaS backend."""

    model_config = SettingsConfigDict(
        env_prefix="SAAS_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Viprasol SaaS Boilerplate"
    environment: str = "development"
    debug: bool = False

    # Secret used to sign auth tokens. Override in production via SAAS_SECRET_KEY.
    secret_key: str = "change-me-in-production"
    token_ttl_seconds: int = 60 * 60 * 24

    # Default pagination bounds.
    default_page_size: int = 20
    max_page_size: int = 100


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached :class:`Settings` instance."""

    return Settings()
