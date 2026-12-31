
from app.agents.report_generator import report_generator


def main():

    print("\n========== REPORT GENERATOR TEST ==========")

    research_data = {
        "question": "How are AI agents improving enterprise productivity?",
        "total_sources": 3,
        "sources": [
            {"title": "Source 1"},
            {"title": "Source 2"},
            {"title": "Source 3"}
        ]
    }

    retrieved_chunks = [
        {"chunk_id": "S1_C1"},
        {"chunk_id": "S1_C2"},
        {"chunk_id": "S2_C1"}
    ]

    analysis = {
        "executive_summary": (
            "AI agents help enterprises automate repetitive "
            "tasks and improve productivity."
        ),

        "key_findings": [
            "AI agents automate repetitive business processes.",
            "AI agents can reduce operational costs.",
            "Governance is essential for safe deployment."
        ],

        "benefits": [
            "Improved employee productivity",
            "Reduced manual workload"
        ],

        "opportunities": [
            "Customer service automation",
            "Software development assistance"
        ],

        "risks": [
            "Data privacy concerns",
            "Incorrect autonomous decisions"
        ],

        "evidence_gaps": [
            "Long-term financial impact requires further research."
        ]
    }

    generated_answer = {
        "answer": (
            "AI agents improve enterprise productivity through "
            "automation, faster decision-making and reduced "
            "manual workloads."
        ),

        "limitations": [
            "Results vary across industries and implementations."
        ],

        "citations": [
            {
                "source_id": "S1",
                "title": "Enterprise AI Research",
                "url": "https://example.com/source1"
            },
            {
                "source_id": "S2",
                "title": "AI Automation Study",
                "url": "https://example.com/source2"
            }
        ]
    }

    report = report_generator.generate_report(
        question=research_data["question"],
        research_data=research_data,
        retrieved_chunks=retrieved_chunks,
        analysis=analysis,
        generated_answer=generated_answer
    )

    # Verify report sections
    assert "# Enterprise Research Report" in report
    assert "Executive Summary" in report
    assert "Key Findings" in report
    assert "Benefits" in report
    assert "Opportunities" in report
    assert "Risks and Challenges" in report
    assert "References" in report

    # Verify evidence count
    assert "Evidence chunks retrieved: 3" in report

    # Verify citations
    assert "https://example.com/source1" in report
    assert "https://example.com/source2" in report

    print("\nReport generated successfully.")
    print("\n========== GENERATED REPORT ==========\n")

    print(report)

    print("\n========== ALL TESTS PASSED ==========")


if __name__ == "__main__":
    main()
