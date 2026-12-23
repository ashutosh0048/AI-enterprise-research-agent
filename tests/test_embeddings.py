
from app.services.embeddings import embedding_service


def main():

    texts = [
        "AI agents automate enterprise business operations.",
        "Artificial intelligence improves business productivity.",
        "Solar energy is generated using photovoltaic cells."
    ]

    print("Generating document embeddings...")

    embeddings = embedding_service.embed_documents(texts)

    for index, embedding in enumerate(embeddings, start=1):
        print(f"\nText {index}: {texts[index - 1]}")
        print("Vector dimensions:", len(embedding))
        print("First 5 values:", embedding[:5])

    query = "How does AI improve business productivity?"

    print("\nGenerating query embedding...")

    query_embedding = embedding_service.embed_query(query)

    print("Query:", query)
    print("Query vector dimensions:", len(query_embedding))
    print("First 5 values:", query_embedding[:5])


if __name__ == "__main__":
    main()
