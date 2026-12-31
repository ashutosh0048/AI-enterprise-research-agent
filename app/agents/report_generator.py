
from datetime import datetime


class ReportGenerator:

    def generate_report(
        self,
        question: str,
        research_data: dict,
        retrieved_chunks: list[dict],
        analysis: dict,
        generated_answer: dict
    ) -> str:

        """
        Generate a structured Markdown research report
        from the existing research workflow results.
        """

        report = []

        # 1. Report title
        report.append("# Enterprise Research Report\n")

        report.append(f"**Research Question:** {question}\n")

        report.append(
            f"**Generated On:** {datetime.now().strftime('%d %B %Y')}\n"
        )

        report.append("---\n")

        # 2. Executive Summary
        report.append("## 1. Executive Summary\n")

        report.append(
            analysis.get(
                "executive_summary",
                "No executive summary available."
            )
        )

        report.append("\n")

        # 3. Research Methodology
        report.append("## 2. Research Methodology\n")

        total_sources = research_data.get("total_sources", 0)

        report.append(
            f"- Web sources collected: {total_sources}"
        )

        report.append(
            f"- Evidence chunks retrieved: {len(retrieved_chunks)}"
        )

        report.append(
            "- Research approach: Web research, "
            "document retrieval and AI-powered analysis."
        )

        report.append("\n")

        # 4. Key Findings
        report.append("## 3. Key Findings\n")

        for index, finding in enumerate(
            analysis.get("key_findings", []),
            start=1
        ):

            report.append(f"### Finding {index}\n")

            if isinstance(finding, dict):
                report.append(
                    str(finding.get("finding", finding))
                )
            else:
                report.append(str(finding))

            report.append("\n")

        # 5. Benefits
        report.append("## 4. Benefits\n")

        for benefit in analysis.get("benefits", []):
            report.append(f"- {benefit}")

        report.append("\n")

        # 6. Opportunities
        report.append("## 5. Opportunities\n")

        for opportunity in analysis.get("opportunities", []):
            report.append(f"- {opportunity}")

        report.append("\n")

        # 7. Risks
        report.append("## 6. Risks and Challenges\n")

        for risk in analysis.get("risks", []):
            report.append(f"- {risk}")

        report.append("\n")

        # 8. Final Answer
        report.append("## 7. Research Conclusion\n")

        report.append(
            generated_answer.get(
                "answer",
                "No final answer available."
            )
        )

        report.append("\n")

        # 9. Limitations and Evidence Gaps
        report.append("## 8. Limitations and Evidence Gaps\n")

        limitations = generated_answer.get("limitations", [])
        evidence_gaps = analysis.get("evidence_gaps", [])

        for limitation in limitations:
            report.append(f"- {limitation}")

        for gap in evidence_gaps:
            report.append(f"- {gap}")

        report.append("\n")

        # 10. References
        report.append("## 9. References\n")

        citations = generated_answer.get("citations", [])

        for index, citation in enumerate(citations, start=1):

            report.append(
                f"{index}. **{citation['title']}**"
            )

            report.append(
                f"   - Source ID: {citation['source_id']}"
            )

            report.append(
                f"   - URL: {citation['url']}"
            )

            report.append("\n")

        return "\n".join(report)


report_generator = ReportGenerator()
