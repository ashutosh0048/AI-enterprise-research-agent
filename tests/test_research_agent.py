
from app.agents.research_agent import research_agent


def main():

    question = """
    Research the impact of AI agents on enterprise business operations,
    including productivity, automation, risks, and future opportunities.
    """

    print("\nStarting ResearchFlow AI...\n")

    research = research_agent.conduct_research(question)

    print("\n========== RESEARCH PLAN ==========\n")

    print("Topic:", research["plan"]["topic"])
    print("Objective:", research["plan"]["objective"])

    print("\n========== SEARCH RESULTS ==========\n")

    print("Total unique sources:", research["total_sources"])

    for index, source in enumerate(research["sources"], start=1):

        print(f"\nSource {index}")
        print("Title:", source["title"])
        print("URL:", source["url"])
        print("Query:", source["query"])
        print("Relevance:", source["score"])


if __name__ == "__main__":
    main()
