"""
Authenticity heuristic scoring service.

Computes an explainable authenticity score for a piece of post content
using transparent, rule-based signals rather than an opaque AI classifier.
Every score is traceable back to a specific, human-readable reason.
"""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class AuthenticitySignal:
    """
    A single named signal contribution to the overall authenticity score.

    delta may be positive (rewarding authentic-looking text) or negative
    (penalizing spammy/inauthentic patterns). `label` is used to build the
    final human-readable `reason` string.
    """

    label: str
    delta: float


class AuthenticityService:
    """
    Scores post content for "authenticity" using explainable heuristics:
    text length, personal pronoun usage, sentence structure, repetition,
    ALL CAPS usage, and emoji spam.

    Deliberately avoids machine-learned classifiers so that every score is
    traceable to a specific, human-readable reason — important for a
    feature that directly affects what users see in their feed.
    """

    PERSONAL_PRONOUNS: frozenset[str] = frozenset({
        "i", "me", "my", "mine", "myself",
        "we", "us", "our", "ours", "ourselves",
    })

    # Baseline score before signals are applied. Kept in the middle of the
    # range so both positive and negative signals can meaningfully move it.
    BASE_SCORE: float = 0.5

    def calculate_authenticity(self, content: str) -> tuple[float, str]:
        """
        Calculate an authenticity score and explanation for a piece of
        post content.

        Returns a tuple of (authenticity_score, reason), where
        authenticity_score is normalized to [0.0, 1.0].
        """
        signals = self._collect_signals(content)

        score = self.BASE_SCORE + sum(signal.delta for signal in signals)
        score = max(0.0, min(1.0, score))

        reason = self._build_reason(signals)

        return score, reason

    def _collect_signals(self, content: str) -> list[AuthenticitySignal]:
        """
        Evaluate each heuristic independently and collect their signal
        contributions. Order does not affect the final score (signals are
        summed), but does affect which signal is reported as "strongest"
        when magnitudes tie, since _build_reason takes the first max match.
        """
        signals: list[AuthenticitySignal] = []

        signals.append(self._score_length(content))
        signals.append(self._score_personal_pronouns(content))
        signals.append(self._score_sentence_structure(content))
        signals.append(self._score_repetition_penalty(content))
        signals.append(self._score_all_caps_penalty(content))
        signals.append(self._score_emoji_spam_penalty(content))

        return signals

    def _score_length(self, content: str) -> AuthenticitySignal:
        """
        Reward substantive text length; penalize extremely short content
        that reads more like a fragment or spam link than a genuine post.
        """
        length = len(content.strip())

        if length < 10:
            return AuthenticitySignal("Very short, low-substance text", -0.15)
        if length > 40:
            return AuthenticitySignal("Substantive length with detail", 0.10)
        return AuthenticitySignal("Adequate length", 0.0)

    def _score_personal_pronouns(self, content: str) -> AuthenticitySignal:
        """
        Reward first-person storytelling language, a strong signal of
        genuine personal posts versus promotional/broadcast content.
        """
        words = re.findall(r"[a-zA-Z']+", content.lower())
        pronoun_count = sum(1 for word in words if word in self.PERSONAL_PRONOUNS)

        if pronoun_count >= 2:
            return AuthenticitySignal("Personal storytelling with first-person voice", 0.15)
        if pronoun_count == 1:
            return AuthenticitySignal("Some personal voice", 0.05)
        return AuthenticitySignal("No personal pronouns detected", -0.05)

    def _score_sentence_structure(self, content: str) -> AuthenticitySignal:
        """
        Reward well-formed sentences (proper punctuation, reasonable
        sentence count) over run-on or fragmentary text.
        """
        sentences = [s.strip() for s in re.split(r"[.!?]+", content) if s.strip()]

        if not sentences:
            return AuthenticitySignal("No clear sentence structure", -0.10)

        avg_words_per_sentence = sum(len(s.split()) for s in sentences) / len(sentences)

        if 4 <= avg_words_per_sentence <= 25:
            return AuthenticitySignal("Good sentence structure", 0.10)
        if avg_words_per_sentence > 25:
            return AuthenticitySignal("Overly long, run-on sentences", -0.05)
        return AuthenticitySignal("Very short, fragmentary sentences", -0.05)

    def _score_repetition_penalty(self, content: str) -> AuthenticitySignal:
        """
        Penalize excessive repeated characters (e.g. "sooooo good!!!!") or
        repeated whole words, both common in spam/promotional text.
        """
        has_char_repetition = bool(re.search(r"(.)\1{3,}", content))

        words = re.findall(r"[a-zA-Z']+", content.lower())
        word_repetition = False
        if words:
            most_common_count = max(words.count(w) for w in set(words))
            word_repetition = most_common_count >= 4 and len(words) < 30

        if has_char_repetition or word_repetition:
            return AuthenticitySignal("Excessive repeated characters or words", -0.20)
        return AuthenticitySignal("No excessive repetition", 0.0)

    def _score_all_caps_penalty(self, content: str) -> AuthenticitySignal:
        """
        Penalize excessive ALL CAPS usage, commonly associated with
        shouting/promotional spam rather than genuine posts.
        """
        letters = [c for c in content if c.isalpha()]
        if not letters:
            return AuthenticitySignal("No alphabetic content to evaluate", 0.0)

        caps_ratio = sum(1 for c in letters if c.isupper()) / len(letters)

        if caps_ratio > 0.5:
            return AuthenticitySignal("Excessive ALL CAPS usage", -0.20)
        return AuthenticitySignal("Normal capitalization", 0.0)

    def _score_emoji_spam_penalty(self, content: str) -> AuthenticitySignal:
        """
        Penalize excessive emoji usage relative to text length, a common
        pattern in promotional/spam content.
        """
        emoji_pattern = re.compile(
            "["
            "\U0001F300-\U0001FAFF"
            "\U00002600-\U000027BF"
            "\U0001F1E6-\U0001F1FF"
            "]+",
            flags=re.UNICODE,
        )
        emoji_count = len(emoji_pattern.findall(content))

        if emoji_count >= 5:
            return AuthenticitySignal("Excessive emoji usage", -0.15)
        return AuthenticitySignal("Reasonable or no emoji usage", 0.0)

    def _build_reason(self, signals: list[AuthenticitySignal]) -> str:
        """
        Build a single human-readable reason from the strongest signal
        (by absolute magnitude), positive or negative.
        """
        strongest = max(signals, key=lambda s: abs(s.delta))

        if strongest.delta == 0.0:
            return "No strong authenticity signals detected either way."

        return strongest.label + "."