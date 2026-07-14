"""
Configurable ranking weight definitions.

This module is the canonical source of ranking weights used by the (future)
feed-ranking service. Weights should NEVER be hardcoded inline in ranking
logic — always import and reference RankingWeights so that tuning the feed
algorithm means changing values in exactly one place.

TODO(phase-3): Once FeedRankingService is implemented, it should construct
its scoring formula strictly from a RankingWeights instance (typically
sourced from Settings via get_settings(), with these class defaults as the
fallback), rather than any literal numbers in the scoring code itself.
"""

from dataclasses import dataclass

from app.core.config import get_settings


@dataclass(frozen=True)
class RankingWeights:
    """
    Weights applied to each ranking signal when computing a post's final
    feed score. All weights are expected to sum to 1.0, though this is not
    enforced here — validation of that invariant belongs to the ranking
    service once implemented.
    """

    relationship: float
    semantic: float
    freshness: float
    authenticity: float


def get_ranking_weights() -> RankingWeights:
    """
    Build a RankingWeights instance from current application settings.

    Centralizing this construction means any future override mechanism
    (e.g. per-user A/B tested weights) only needs to change this function,
    not every call site that needs weights.
    """
    settings = get_settings()

    return RankingWeights(
        relationship=settings.relationship_weight,
        semantic=settings.semantic_weight,
        freshness=settings.freshness_weight,
        authenticity=settings.authenticity_weight,
    )