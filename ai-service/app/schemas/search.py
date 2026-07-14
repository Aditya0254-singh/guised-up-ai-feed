"""
Request/response schemas for the semantic search endpoint.
"""

from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    """
    Request payload for a semantic search query.

    Mirrors the contract expected by PythonAIClient::semanticSearch()
    on the Laravel side.
    """

    query: str = Field(..., min_length=1, description="Natural language search query.")
    limit: int | None = Field(
        default=None,
        gt=0,
        description="Maximum number of results to return. Falls back to "
        "Settings.max_search_results if not provided.",
    )


class SearchResultItem(BaseModel):
    """
    A single scored search result.
    """

    post_id: int
    score: float = Field(..., description="Similarity score, higher is more relevant.")


class SearchResponse(BaseModel):
    """
    Response payload containing ranked search results.
    """

    results: list[SearchResultItem]