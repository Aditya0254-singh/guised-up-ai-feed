"""
Semantic search service.

Generates a query embedding for a search request. Actual similarity
matching against stored post embeddings (via pgvector) is not implemented
here — this service only prepares the embedding side of the search.
"""

from app.core.config import get_settings
from app.schemas.search import SearchRequest, SearchResponse
from app.services.embedding_service import EmbeddingService


class SearchService:
    """
    Handles the embedding-generation half of semantic search.

    The similarity-matching half (comparing this query embedding against
    stored post embeddings via pgvector cosine distance) lives in Laravel/
    PostgreSQL, not in this service — see the TODO in `search()`.
    """

    def __init__(self, embedding_service: EmbeddingService) -> None:
        self._embedding_service = embedding_service

    def search(self, request: SearchRequest) -> SearchResponse:
        """
        Generate a query embedding for the given search request.

        TODO(phase-4): This currently returns an empty result set. Once
        pgvector cosine similarity search is wired up, this method (or a
        method it calls) will need to:
          1. Generate the query embedding (already done below).
          2. Send that vector to Laravel/PostgreSQL (or query pgvector
             directly, depending on final architecture) to retrieve the
             nearest post embeddings by cosine distance.
          3. Map the returned (post_id, distance) pairs into
             SearchResultItem entries, respecting request.limit (falling
             back to Settings.max_search_results when not provided).
        No database or HTTP client logic is added here yet, per this
        phase's scope.
        """
        limit = request.limit or get_settings().max_search_results

        _query_embedding = self._embedding_service.generate_embedding(request.query)

        # TODO(phase-4): Replace with real pgvector-backed results once
        # similarity search is implemented. `limit` is computed above so
        # it's ready to use once real results exist.
        return SearchResponse(results=[])