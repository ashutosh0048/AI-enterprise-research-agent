
from app.agents.workflow import research_workflow
from pathlib import Path
from datetime import datetime
from app.services.pdf_exporter import pdf_exporter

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

    if result.get("error"):
     print("\nWORKFLOW ERROR:")
     print(result["error"])
     return


    # Save generated research report
    
    # Create reports directory
    reports_dir = Path("output/reports")
    reports_dir.mkdir(parents=True, exist_ok=True)

    # Generate timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# Save Markdown report
    markdown_path = reports_dir / f"research_report_{timestamp}.md"

    markdown_path.write_text(
        result["report"],
        encoding="utf-8"
    )

    print(f"\n[Report] Markdown saved: {markdown_path}")

    # Generate PDF report
    pdf_path = reports_dir / f"research_report_{timestamp}.pdf"

    pdf_exporter.export(
        markdown_report=result["report"],
        output_path=str(pdf_path)
    )

    print(f"[Report] PDF saved: {pdf_path}")

    print("\n[Report] Both report formats generated successfully.")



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

    print("\n========== GENERATED MARKDOWN REPORT ==========\n")
    print(result["report"])

    print("\n========== WORKFLOW COMPLETED ==========")


if __name__ == "__main__":
    main()
