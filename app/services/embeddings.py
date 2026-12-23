
from google import genai
from google.genai import types

from app.core.config import settings


class EmbeddingService:
    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = "gemini-embedding-001"

    def embed_documents(
        self,
        texts: list[str]
    ) -> list[list[float]]:

        if not texts:
            return []

        response = self.client.models.embed_content(
            model=self.model,
            contents=texts,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_DOCUMENT",
                output_dimensionality=768
            )
        )

        if not response.embeddings:
            raise ValueError("Gemini returned no embeddings.")

        if len(response.embeddings) != len(texts):
            raise ValueError("Embedding count does not match input count.")

        return [
            embedding.values
            for embedding in response.embeddings
        ]

    def embed_query(self, query: str) -> list[float]:
        response = self.client.models.embed_content(
            model=self.model,
            contents=query,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_QUERY",
                output_dimensionality=768
            )
        )

        if not response.embeddings:
            raise ValueError("Gemini returned no query embedding.")

        return response.embeddings[0].values


embedding_service = EmbeddingService()
