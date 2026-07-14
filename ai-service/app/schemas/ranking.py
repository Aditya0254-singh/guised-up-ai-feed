"""
Request/response schemas for the feed ranking endpoint.
"""

from pydantic import BaseModel, Field


class CandidatePost(BaseModel):
    """
    Candidate post submitted for ranking.
    """

    post_id: int
    author_id: int
    content: str = Field(
        ...,
        description="Post text content."
    )
    created_at: str = Field(
        ...,
        description="ISO 8601 timestamp."
    )


class RankingRequest(BaseModel):
    """
    Request payload for ranking a candidate set of posts for a given user.

    Mirrors the contract expected by PythonAIClient::rankFeed() on the
    Laravel side.
    """

    user_id: int
    candidates: list[CandidatePost]


class RankedPost(BaseModel):
    """
    A single post with its computed ranking signal breakdown.

    Each component score is exposed individually (rather than only the
    final blended score) so that ranking decisions are explainable/
    debuggable, both for engineering and for product tuning of weights.
    """

    post_id: int
    relationship_score: float = Field(..., description="Signal derived from user-author relationship strength.")
    semantic_score: float = Field(..., description="Signal derived from semantic/embedding similarity.")
    freshness_score: float = Field(..., description="Signal derived from post recency.")
    authenticity_score: float = Field(..., description="Signal derived from authenticity/quality heuristics.")
    final_score: float = Field(..., description="Weighted blend of all component scores.")
    reason: str = Field(..., description="Human-readable explanation of why this post was ranked as it was.")


class RankingResponse(BaseModel):
    """
    Response payload containing the ranked candidate posts.
    """

    ranked_posts: list[RankedPost]