
from app.rag.pipeline import RAGPipeline


def main():

    pipeline = RAGPipeline()

    sources = [
        {
            "title": "AI in Enterprise",
            "url": "https://example.com/ai",
            "content": """
            Artificial intelligence agents are transforming
            enterprise business operations.

            AI agents automate repetitive tasks, improve
            employee productivity and reduce operational costs.

            Companies use AI agents in customer service,
            finance, procurement and human resources.
            """ * 8
        },
        {
            "title": "AI Security",
            "url": "https://example.com/security",
            "content": """
            Security is an important concern in enterprise
            artificial intelligence systems.

            AI agents can introduce risks such as prompt
            injection, unauthorized access and data leakage.

            Human supervision and access control are important
            for safe deployment.
            """ * 8
        },
        {
            "title": "Solar Energy",
            "url": "https://example.com/solar",
            "content": """
            Solar photovoltaic systems convert sunlight
            into electrical energy.

            Solar panels are used in residential,
            commercial and industrial applications.
            """ * 8
        }
    ]

    print("\n========== DOCUMENT INGESTION ==========\n")

    total_chunks = pipeline.ingest_documents(sources)

    print("Documents ingested:", len(sources))
    print("Total chunks stored:", total_chunks)

    print("\n========== SEMANTIC RETRIEVAL ==========\n")

    query = "How do AI agents improve business productivity?"

    results = pipeline.retrieve(
        query=query,
        top_k=3
    )

    print("User Query:", query)

    print("\nRetrieved Results:")

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")
        print("Chunk ID:", result["chunk_id"])
        print("Source:", result["title"])
        print("URL:", result["url"])
        print("Similarity:", round(result["similarity_score"], 4))
        print("Content:", result["content"][:300])


if __name__ == "__main__":
    main()
