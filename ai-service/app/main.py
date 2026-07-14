"""
FastAPI application entrypoint for the Real Connections Feed AI service.

This service is responsible ONLY for:
- Embedding generation
- Semantic search
- Feed ranking

All authentication, CRUD, and persistence concerns remain in the Laravel
backend. This service should be treated as a stateless computation layer
called by Laravel, not as a source of truth for any data.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import get_settings

from app.api import embeddings, search, rank


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan handler.

    TODO(phase-3): Load the sentence-transformer model into memory here
    (e.g. via a singleton in app/services/embedding_service.py) so it is
    loaded once at startup rather than per-request. Left as a placeholder
    because the embedding service itself is out of scope for this phase.
    """
    # Startup
    settings = get_settings()
    print(f"Starting AI service with embedding model: {settings.embedding_model_name}")

    yield

    # Shutdown
    # TODO(phase-3): Release any loaded model resources here if needed.
    print("Shutting down AI service.")


app = FastAPI(
    title="Real Connections Feed - AI Service",
    description="Handles embedding generation, semantic search, and feed ranking.",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    """
    Basic liveness check for the AI service.

    Used by Laravel (or infra/orchestration) to confirm the service is up
    before routing embedding/search/ranking requests to it.
    """
    return {"status": "ok"}


app.include_router(
    embeddings.router,
    prefix="/embeddings",
    tags=["embeddings"],
)

app.include_router(
    search.router,
    prefix="/search",
    tags=["search"],
)

app.include_router(
    rank.router,
    prefix="/rank",
    tags=["ranking"],
)