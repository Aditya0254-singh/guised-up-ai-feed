"""
Embeddings API router.

Exposes POST /embeddings, translating HTTP requests into calls against
EmbeddingService. Contains no embedding logic itself.
"""

from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.embedding import EmbeddingRequest, EmbeddingResponse
from app.services.embedding_service import EmbeddingService, get_embedding_service

router = APIRouter()


@router.post("", response_model=EmbeddingResponse)
def create_embedding(
    request: EmbeddingRequest,
    embedding_service: EmbeddingService = Depends(get_embedding_service),
) -> EmbeddingResponse:
    """
    Generate an embedding vector for the given post content.
    """
    try:
        vector = embedding_service.generate_embedding(request.content)
    except Exception as exc:
        # Narrowly scoped to model-inference failures (e.g. malformed
        # input the model can't tokenize/encode). Not a catch-all for
        # unrelated errors — those should propagate as 500s naturally.
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Failed to generate embedding: {exc}",
        ) from exc

    return EmbeddingResponse(
        post_id=request.post_id,
        vector=vector,
        model_name=embedding_service.model_name,
    )