
from app.rag.chunker import document_chunker
from app.rag.vector_store import FAISSVectorStore
from app.services.embeddings import embedding_service


class RAGPipeline:

    def __init__(self):
        self.chunker = document_chunker
        self.embedder = embedding_service
        self.vector_store = FAISSVectorStore(dimension=768)

        self.total_chunks = 0

    def ingest_documents(self, sources: list[dict]) -> int:

        # Step 1: Split documents into chunks.
        chunks = self.chunker.chunk_documents(sources)

        if not chunks:
            raise ValueError("No valid document chunks found.")

        # Step 2: Extract text from chunks.
        texts = [
            chunk["content"]
            for chunk in chunks
        ]

        # Step 3: Generate embeddings.
        embeddings = self.embedder.embed_documents(texts)

        # Step 4: Store embeddings and metadata in FAISS.
        self.vector_store.add_documents(chunks, embeddings)

        self.total_chunks += len(chunks)

        return len(chunks)

    def retrieve(
        self,
        query: str,
        top_k: int = 5
    ) -> list[dict]:

        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        if self.total_chunks == 0:
            raise ValueError("No documents have been ingested.")

        # Step 1: Convert user query into an embedding.
        query_embedding = self.embedder.embed_query(query)

        # Step 2: Search FAISS for similar document chunks.
        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        return results


rag_pipeline = RAGPipeline()
