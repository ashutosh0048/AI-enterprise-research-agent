
from app.agents.rag_research_agent import rag_research_agent


def main():

    question = """
    How are AI agents improving enterprise productivity,
    reducing operational costs, and creating business risks?
    """

    print("\n========== LIVE RAG RESEARCH ==========\n")

    result = rag_research_agent.research_and_retrieve(
        question=question,
        top_k=5
    )

    print("Research question:", result["question"])
    print("Sources collected:", result["total_sources"])
    print("Chunks created:", result["total_chunks"])

    print("\n========== RETRIEVED EVIDENCE ==========\n")

    for index, chunk in enumerate(
        result["retrieved_chunks"], start=1
    ):
        print(f"\nRESULT {index}")
        print("Chunk ID:", chunk["chunk_id"])
        print("Source:", chunk["title"])
        print("URL:", chunk["url"])
        print(
            "Similarity:",
            round(chunk["similarity_score"], 4)
        )
        print("Content:", chunk["content"][:400])


if __name__ == "__main__":
    main()
