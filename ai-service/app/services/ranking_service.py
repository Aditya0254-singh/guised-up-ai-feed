"""
Feed ranking service.

Orchestrates RelationshipService, AuthenticityService, and (eventually)
semantic similarity scoring into a single weighted final score per
candidate post, then returns them sorted for the feed.
"""

import math
from dataclasses import dataclass
from datetime import datetime, timezone

from app.core.weights import RankingWeights, get_ranking_weights
from app.schemas.ranking import CandidatePost, RankedPost, RankingRequest, RankingResponse
from app.services.authenticity_service import AuthenticityService
from app.services.relationship_service import InteractionSummary, RelationshipService


@dataclass(frozen=True)
class RankingBreakdown:
    """
    Internal representation of a candidate post's full score breakdown.

    This is NOT an API schema — it exists solely to separate score
    *calculation* (this class) from API *serialization* (RankedPost).
    Keeping them distinct means the scoring logic can change shape
    internally (e.g. add a new intermediate signal) without touching the
    public API contract, and vice versa.
    """

    post_id: int
    relationship_score: float
    semantic_score: float
    freshness_score: float
    authenticity_score: float
    final_score: float
    reason: str

    def to_ranked_post(self) -> RankedPost:
        """Convert this internal breakdown into the public API schema."""
        return RankedPost(
            post_id=self.post_id,
            relationship_score=self.relationship_score,
            semantic_score=self.semantic_score,
            freshness_score=self.freshness_score,
            authenticity_score=self.authenticity_score,
            final_score=self.final_score,
            reason=self.reason,
        )


class RankingService:
    """
    Computes a ranked ordering of candidate posts for a given user by
    blending relationship, semantic, freshness, and authenticity signals
    according to configurable RankingWeights.
    """

    # Freshness decay half-life-ish constant, in days. A post loses
    # meaningful freshness score over roughly a week, matching typical
    # social feed recency expectations.
    FRESHNESS_DECAY_DAYS: float = 7.0

    def __init__(
        self,
        relationship_service: RelationshipService,
        authenticity_service: AuthenticityService,
    ) -> None:
        self._relationship_service = relationship_service
        self._authenticity_service = authenticity_service

    def rank(self, request: RankingRequest) -> RankingResponse:
        """
        Rank all candidates in the given request, returning them sorted
        descending by final_score.
        """
        weights = get_ranking_weights()

        breakdowns = [
            self._score_candidate(candidate, weights)
            for candidate in request.candidates
        ]

        breakdowns.sort(key=lambda b: b.final_score, reverse=True)

        return RankingResponse(
            ranked_posts=[breakdown.to_ranked_post() for breakdown in breakdowns]
        )

    def _score_candidate(
        self,
        candidate: CandidatePost,
        weights: RankingWeights,
    ) -> RankingBreakdown:
        """
        Compute the full score breakdown for a single candidate post.
        """
        # TODO(phase-4): Relationship scoring currently assumes no
        # interaction history is available at this layer (RankingRequest
        # does not yet carry per-candidate interaction summaries). Once
        # Laravel is updated to include interaction counts alongside each
        # CandidatePost, replace this empty InteractionSummary with the
        # real one so relationship_score reflects actual history rather
        # than defaulting to 0.0.
        relationship_score = self._relationship_service.calculate_relationship_score(
            InteractionSummary()
        )

        semantic_score = self.calculate_semantic_score(candidate)

        freshness_score = self._calculate_freshness_score(candidate.created_at)

        authenticity_score, authenticity_reason = (
            self._authenticity_service.calculate_authenticity(candidate.content)
        )

        final_score = (
            relationship_score * weights.relationship
            + semantic_score * weights.semantic
            + freshness_score * weights.freshness
            + authenticity_score * weights.authenticity
        )

        reason = self._build_reason(
            relationship_score=relationship_score,
            semantic_score=semantic_score,
            freshness_score=freshness_score,
            authenticity_score=authenticity_score,
            authenticity_reason=authenticity_reason,
        )

        return RankingBreakdown(
            post_id=candidate.post_id,
            relationship_score=relationship_score,
            semantic_score=semantic_score,
            freshness_score=freshness_score,
            authenticity_score=authenticity_score,
            final_score=final_score,
            reason=reason,
        )

    def calculate_semantic_score(self, candidate: CandidatePost) -> float:
        """
        Placeholder for semantic relevance scoring.

        TODO(phase-4): Future implementation will compare this candidate's
        content embedding (generated via EmbeddingService) against a
        user-interest vector (e.g. an aggregate of embeddings from posts
        the user has engaged with) or an active search query embedding,
        using cosine similarity. This requires:
          1. A source for the user's interest/query vector.
          2. Either a precomputed candidate embedding (fetched from
             Laravel/pgvector) or on-the-fly generation via
             EmbeddingService.generate_embedding(candidate.content).
        Neither of these inputs is available in the current
        RankingRequest/CandidatePost contract, so a neutral placeholder
        value is returned instead of a real computation.
        """
        return 0.5

    def _calculate_freshness_score(self, created_at: str) -> float:
        """
        Compute a freshness score using exponential decay based on how
        many days old the post is, clamped to [0.0, 1.0].

        freshness = exp(-days_old / FRESHNESS_DECAY_DAYS)
        """
        created_at_dt = datetime.fromisoformat(created_at)
        if created_at_dt.tzinfo is None:
            created_at_dt = created_at_dt.replace(tzinfo=timezone.utc)

        now = datetime.now(timezone.utc)
        days_old = max((now - created_at_dt).total_seconds() / 86400, 0.0)

        freshness = math.exp(-days_old / self.FRESHNESS_DECAY_DAYS)

        return max(0.0, min(freshness, 1.0))

    def _build_reason(
        self,
        relationship_score: float,
        semantic_score: float,
        freshness_score: float,
        authenticity_score: float,
        authenticity_reason: str,
    ) -> str:
        """
        Build a human-readable reason string from the two strongest
        positive-contributing signals.

        Unlike AuthenticityService's internal reason (which explains one
        heuristic's strongest factor), this reason explains ranking
        decisions at the score-composition level — i.e. why this post rose
        toward the top of the feed.
        """
        candidates: list[tuple[str, float]] = [
            ("strong relationship with the author", relationship_score),
            ("highly relevant content", semantic_score),
            ("a recent post", freshness_score),
            ("authentic personal content", authenticity_score),
        ]

        # Consider only signals meaningfully above the neutral midpoint;
        # a signal that isn't actually strong shouldn't be reported as if
        # it drove the ranking.
        positive_signals = [(label, score) for label, score in candidates if score > 0.6]

        if not positive_signals:
            return "Ranked primarily on baseline recency and relevance."

        positive_signals.sort(key=lambda item: item[1], reverse=True)
        top_two = positive_signals[:2]

        if len(top_two) == 1:
            return f"{top_two[0][0].capitalize()}."

        return f"{top_two[0][0].capitalize()} and {top_two[1][0]}."