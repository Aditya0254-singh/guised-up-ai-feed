"""
Embedding generation service.

Wraps a SentenceTransformer model as a process-wide singleton, exposing
simple methods to embed single or batched text inputs.
"""

from functools import lru_cache

import numpy as np
from sentence_transformers import SentenceTransformer

from app.core.config import get_settings


class EmbeddingService:
    """
    Generates dense vector embeddings from text using a SentenceTransformer
    model.

    Model loading is intentionally isolated to this class so that the
    (relatively expensive) model weights are loaded into memory exactly
    once per process, rather than once per request.
    """

    def __init__(self, model_name: str) -> None:
        self._model_name = model_name
        self._model = SentenceTransformer(model_name)

    @property
    def model_name(self) -> str:
        """Name of the underlying embedding model."""
        return self._model_name

    def generate_embedding(self, text: str) -> list[float]:
        """
        Generate an embedding vector for a single piece of text.

        Returns a plain Python list (not a numpy array) since this is the
        JSON-serializable shape expected by EmbeddingResponse.vector.
        """
        vector: np.ndarray = self._model.encode(text, convert_to_numpy=True)
        return vector.tolist()

    def generate_embeddings(self, texts: list[str]) -> list[list[float]]:
        """
        Generate embedding vectors for a batch of texts.

        Batching through the model directly (rather than looping over
        generate_embedding) lets SentenceTransformer apply its internal
        batching/parallelism, which is significantly faster for multiple
        inputs.
        """
        vectors: np.ndarray = self._model.encode(texts, convert_to_numpy=True)
        return vectors.tolist()

    # TODO(phase-3): This service ONLY computes vectors — it never persists
    # them. Vector storage (writing to the `embeddings` table, including the
    # pgvector column) is owned entirely by the Laravel backend, via the
    # response this service returns to PythonAIClient::generateEmbedding().
    # Do not add any database or HTTP write logic here.


@lru_cache
def get_embedding_service() -> EmbeddingService:
    """
    Return a cached, process-wide EmbeddingService instance.

    Cached via lru_cache so the SentenceTransformer model is loaded once
    per process and reused across all requests/services that depend on it.
    """
    settings = get_settings()
    return EmbeddingService(model_name=settings.embedding_model_name)