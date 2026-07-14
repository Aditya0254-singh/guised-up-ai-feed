"""
Search API router.

Exposes POST /search, translating HTTP requests into calls against
SearchService. Contains no search or similarity logic itself.
"""

from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.search import SearchRequest, SearchResponse
from app.services.embedding_service import EmbeddingService, get_embedding_service
from app.services.search_service import SearchService

router = APIRouter()


def get_search_service(
    embedding_service: EmbeddingService = Depends(get_embedding_service),
) -> SearchService:
    """
    Construct a SearchService with its EmbeddingService dependency injected.

    A new SearchService instance is built per request, but it wraps the
    same shared, cached EmbeddingService singleton — so the expensive
    model itself is never re-loaded, while SearchService remains a cheap,
    stateless object.
    """
    return SearchService(embedding_service=embedding_service)


@router.post("", response_model=SearchResponse)
def search_posts(
    request: SearchRequest,
    search_service: SearchService = Depends(get_search_service),
) -> SearchResponse:
    """
    Perform a semantic search for the given query.

    NOTE: pgvector similarity matching is not implemented yet — see the
    TODO inside SearchService.search(). This endpoint currently returns
    an empty result set produced by that service.
    """
    try:
        return search_service.search(request)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Failed to process search request: {exc}",
        ) from exc