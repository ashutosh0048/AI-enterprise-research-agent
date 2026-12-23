
from app.agents.research_agent import research_agent
from app.agents.analyzer import research_analyzer


def main():

    question = """
    Research the impact of AI agents on enterprise business operations,
    including productivity, automation, risks, and future opportunities.
    """

    print("\n========== STEP 1: WEB RESEARCH ==========\n")

    research_data = research_agent.conduct_research(question)

    print("Sources collected:", research_data["total_sources"])

    print("\n========== STEP 2: RESEARCH ANALYSIS ==========\n")

    analysis = research_analyzer.analyze(research_data)

    print("\nEXECUTIVE SUMMARY:")
    print(analysis.executive_summary)

    print("\nKEY FINDINGS:")

    for index, finding in enumerate(analysis.key_findings, start=1):

        print(f"\n{index}. {finding.finding}")
        print("Explanation:", finding.explanation)
        print("Sources:", finding.source_ids)

    print("\nBENEFITS:")

    for item in analysis.benefits:
        print("-", item)

    print("\nRISKS:")

    for item in analysis.risks:
        print("-", item)

    print("\nOPPORTUNITIES:")

    for item in analysis.opportunities:
        print("-", item)

    print("\nEVIDENCE GAPS:")

    for item in analysis.evidence_gaps:
        print("-", item)


if __name__ == "__main__":
    main()
