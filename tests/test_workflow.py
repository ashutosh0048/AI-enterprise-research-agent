
from app.agents.workflow import research_workflow


def main():

    question = """
    How are AI agents improving enterprise productivity,
    reducing operational costs, and creating business risks?
    """

    print("\n========== RESEARCHFLOW AI ==========")

    initial_state = {
        "question": question
    }

    # Execute complete LangGraph workflow.
    result = research_workflow.invoke(initial_state)

    print("\n========== FINAL RESEARCH REPORT ==========")

    print("\nQUESTION:")
    print(result["question"])

    print("\nSOURCES COLLECTED:")
    print(result["research_data"]["total_sources"])

    print("\nCHUNKS CREATED:")
    print(result["total_chunks"])

    print("\nRETRIEVED EVIDENCE:")
    print(len(result["retrieved_chunks"]))

    print("\nEXECUTIVE SUMMARY:")
    print(result["analysis"]["executive_summary"])

    print("\nFINAL ANSWER:")
    print(result["generated_answer"]["answer"])

    print("\nCITATIONS:")

    for citation in result["generated_answer"]["citations"]:
        print(
            f"\n[{citation['source_id']}] "
            f"{citation['title']}"
        )
        print(citation["url"])

    print("\n========== WORKFLOW COMPLETED ==========")


if __name__ == "__main__":
    main()
