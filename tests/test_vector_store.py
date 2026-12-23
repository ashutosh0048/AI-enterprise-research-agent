
from app.rag.vector_store import FAISSVectorStore


def main():

    store = FAISSVectorStore(dimension=3)

    documents = [
        {
            "chunk_id": "S1_C1",
            "content": "AI agents automate enterprise operations."
        },
        {
            "chunk_id": "S2_C1",
            "content": "Solar panels generate electricity."
        },
        {
            "chunk_id": "S3_C1",
            "content": "Machine learning improves business productivity."
        }
    ]

    # Simple dummy vectors for testing FAISS.
    embeddings = [
        [1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0],
        [0.9, 0.1, 0.0]
    ]

    store.add_documents(documents, embeddings)

    # Query vector similar to AI-related documents.
    query_embedding = [1.0, 0.0, 0.0]

    results = store.search(query_embedding, top_k=2)

    print("Retrieved documents:")

    for result in results:
        print("\nChunk ID:", result["chunk_id"])
        print("Content:", result["content"])
        print("Similarity:", round(result["similarity_score"], 4))


if __name__ == "__main__":
    main()
