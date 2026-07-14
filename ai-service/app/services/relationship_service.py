"""
Relationship strength scoring service.

Computes a normalized relationship score between a user and a post's
author, based on a summary of past interactions. Contains no database
access — interaction data is expected to be gathered and passed in by
whatever caller (e.g. the future RankingService) assembles it.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class InteractionSummary:
    """
    Aggregate counts of past interactions between a user and a post's
    author, keyed by interaction type.

    Counts are expected to be non-negative; no validation is performed
    here since this is a plain data container, not a boundary schema
    (validation belongs to the Pydantic request schema at the API layer).
    """

    view_count: int = 0
    reaction_count: int = 0
    reply_count: int = 0


class RelationshipService:
    """
    Computes how strong a user's relationship is with a post's author,
    based on historical interaction frequency and type.

    Weights are fixed constants (VIEW=1, REACTION=3, REPLY=5) reflecting
    the relative signal strength of each interaction type — a reply
    indicates far more engagement/investment than a passive view.
    """

    VIEW_WEIGHT: int = 1
    REACTION_WEIGHT: int = 3
    REPLY_WEIGHT: int = 5

    # Raw scores are normalized against this ceiling. This value represents
    # a "strongly engaged" relationship (e.g. roughly equivalent to 10
    # replies, or a proportionally larger number of lower-weight
    # interactions) and was chosen as a deterministic, explainable cutoff
    # rather than derived from a live data distribution — keeping the
    # score calculation stable and reproducible regardless of dataset size.
    MAX_EXPECTED_RAW_SCORE: float = 50.0

    def calculate_relationship_score(self, summary: InteractionSummary) -> float:
        """
        Calculate a normalized relationship strength score in [0.0, 1.0]
        from an interaction summary.
        """
        raw_score = (
            summary.view_count * self.VIEW_WEIGHT
            + summary.reaction_count * self.REACTION_WEIGHT
            + summary.reply_count * self.REPLY_WEIGHT
        )

        return self.normalize_score(raw_score)

    def normalize_score(self, raw_score: float) -> float:
        """
        Normalize a raw weighted interaction score into the [0.0, 1.0]
        range.

        Uses a simple linear cap against MAX_EXPECTED_RAW_SCORE rather than
        a non-linear curve (e.g. log or sigmoid) — this keeps the score
        trivially explainable ("X% of the way to a strongly-engaged
        relationship") which matters for a system that needs to justify
        feed ordering decisions.
        """
        if raw_score <= 0:
            return 0.0

        normalized = raw_score / self.MAX_EXPECTED_RAW_SCORE
        return min(normalized, 1.0)