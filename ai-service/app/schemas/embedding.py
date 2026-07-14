"""
Request/response schemas for the embedding generation endpoint.
"""

from pydantic import BaseModel, Field


class EmbeddingRequest(BaseModel):
    """
    Request payload for generating an embedding from post content.

    Mirrors the contract expected by PythonAIClient::generateEmbedding()
    on the Laravel side.
    """

    post_id: int = Field(..., description="ID of the post to embed.")
    content: str = Field(..., min_length=1, description="Post text content to embed.")


class EmbeddingResponse(BaseModel):
    """
    Response payload containing the generated embedding vector.
    """

    post_id: int
    vector: list[float] = Field(..., description="Embedding vector.")
    model_name: str = Field(..., description="Name of the model used to generate the vector.")