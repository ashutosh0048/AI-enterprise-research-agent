
from app.agents.rag_research_agent import rag_research_agent
from app.agents.answer_generator import answer_generator


def main():

    question = """
    How are AI agents improving enterprise productivity,
    reducing operational costs, and creating business risks?
    """

    print("\n========== STEP 1: WEB RESEARCH + RAG ==========\n")

    research_result = rag_research_agent.research_and_retrieve(
        question=question,
        top_k=5
    )

    print("Sources collected:", research_result["total_sources"])
    print("Chunks created:", research_result["total_chunks"])
    print(
        "Relevant chunks retrieved:",
        len(research_result["retrieved_chunks"])
    )

    print("\n========== STEP 2: AI ANSWER GENERATION ==========\n")

    answer = answer_generator.generate(
        question=question,
        retrieved_chunks=research_result["retrieved_chunks"]
    )

    print("\nRESEARCH ANSWER:")
    print(answer["answer"])

    print("\nKEY POINTS:")

    for index, point in enumerate(answer["key_points"], start=1):
        print(f"\n{index}. {point['point']}")
        print("Sources:", point["source_ids"])

    print("\nLIMITATIONS:")

    for limitation in answer["limitations"]:
        print("-", limitation)

    print("\nCITATIONS:")

    for citation in answer["citations"]:
        print(f"\n[{citation['source_id']}] {citation['title']}")
        print(citation["url"])


if __name__ == "__main__":
    main()
