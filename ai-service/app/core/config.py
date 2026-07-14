"""
Application configuration, loaded from environment variables via Pydantic
Settings. This is the single source of truth for tunable service-level
values — no embedding model names, weight defaults, or limits should be
hardcoded anywhere else in the codebase.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Core service settings, loaded from environment variables (or a .env
    file in local development).
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # --- Embedding configuration ---
    embedding_model_name: str = "sentence-transformers/all-MiniLM-L6-v2"

    # --- Search configuration ---
    max_search_results: int = 20

    # --- Ranking weight defaults ---
    # NOTE: These are DEFAULT values only. The canonical, documented source
    # of ranking weights is app/core/weights.py — kept here as well so they
    # can be overridden per-environment (e.g. staging vs. production) via
    # env vars without a code change.
    relationship_weight: float = 0.25
    semantic_weight: float = 0.35
    freshness_weight: float = 0.25
    authenticity_weight: float = 0.15


@lru_cache
def get_settings() -> Settings:
    """
    Return a cached Settings instance.

    Cached via lru_cache so environment variables are read once per process
    rather than on every request.
    """
    return Settings()