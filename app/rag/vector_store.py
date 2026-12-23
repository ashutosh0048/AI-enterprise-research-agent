
import faiss
import numpy as np


class FAISSVectorStore:

    def __init__(self, dimension: int = 768):
        self.dimension = dimension

        # Inner product index for cosine similarity.
        self.index = faiss.IndexFlatIP(dimension)

        # Stores the original document chunks.
        self.documents = []

    def add_documents(
        self,
        chunks: list[dict],
        embeddings: list[list[float]]
    ):

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Number of chunks and embeddings must match."
            )

        if not chunks:
            return

        vectors = np.array(
            embeddings,
            dtype=np.float32
        )

        if vectors.ndim != 2 or vectors.shape[1] != self.dimension:
            raise ValueError("Embedding dimension mismatch.")

        if not np.isfinite(vectors).all():
            raise ValueError("Embeddings contain invalid values.")

        # Normalize vectors to enable cosine similarity.
        faiss.normalize_L2(vectors)

        # Add vectors to FAISS.
        self.index.add(vectors)

        # Preserve document metadata.
        self.documents.extend(chunks)

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 5
    ) -> list[dict]:

        if not self.documents:
            return []

        if top_k <= 0:
            raise ValueError("top_k must be positive.")

        query_vector = np.array(
            [query_embedding],
            dtype=np.float32
        )

        if query_vector.shape[1] != self.dimension:
            raise ValueError("Query embedding dimension mismatch.")

        if not np.isfinite(query_vector).all():
            raise ValueError("Query embedding contains invalid values.")

        faiss.normalize_L2(query_vector)

        k = min(top_k, len(self.documents))

        scores, indices = self.index.search(query_vector, k)

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index == -1:
                continue

            document = self.documents[index].copy()

            document["similarity_score"] = float(score)

            results.append(document)

        return results


vector_store = FAISSVectorStore()
