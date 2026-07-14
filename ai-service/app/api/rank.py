"""
Ranking API router.

Exposes POST /rank, translating HTTP requests into calls against
RankingService. Contains no scoring or ranking logic itself.
"""

from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.ranking import RankingRequest, RankingResponse
from app.services.authenticity_service import AuthenticityService
from app.services.relationship_service import RelationshipService
from app.services.ranking_service import RankingService

router = APIRouter()


def get_relationship_service() -> RelationshipService:
    """Construct a RelationshipService instance."""
    return RelationshipService()


def get_authenticity_service() -> AuthenticityService:
    """Construct an AuthenticityService instance."""
    return AuthenticityService()


def get_ranking_service(
    relationship_service: RelationshipService = Depends(get_relationship_service),
    authenticity_service: AuthenticityService = Depends(get_authenticity_service),
) -> RankingService:
    """
    Construct a RankingService with its dependencies injected.

    RelationshipService and AuthenticityService are stateless and cheap to
    construct, so no caching/singleton is needed here (unlike
    EmbeddingService, which wraps an expensive loaded model).
    """
    return RankingService(
        relationship_service=relationship_service,
        authenticity_service=authenticity_service,
    )


@router.post("", response_model=RankingResponse)
def rank_posts(
    request: RankingRequest,
    ranking_service: RankingService = Depends(get_ranking_service),
) -> RankingResponse:
    """
    Rank a candidate set of posts for the given user.
    """
    try:
        return ranking_service.rank(request)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Failed to rank candidates: {exc}",
        ) from exc