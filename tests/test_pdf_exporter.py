
from pathlib import Path

from app.services.pdf_exporter import pdf_exporter


def main():

    print("\n========== PDF EXPORTER TEST ==========")

    sample_report = """
# Enterprise Research Report

**Research Question:** How are AI agents improving productivity?

---

## 1. Executive Summary

AI agents help enterprises automate repetitive tasks.

## 2. Key Findings

- Improved productivity.
- Reduced operational costs.
- Faster business processes.

## 3. Risks and Challenges

- Data privacy concerns.
- Incorrect autonomous decisions.

## 4. References

1. Enterprise AI Research
   - Source ID: S1
   - URL: https://example.com
"""

    output_path = "output/reports/test_report.pdf"

    saved_path = pdf_exporter.export(
        markdown_report=sample_report,
        output_path=output_path
    )

    assert Path(saved_path).exists()
    assert Path(saved_path).stat().st_size > 0

    print("\nPDF generated successfully:", saved_path)
    print("\n========== ALL TESTS PASSED ==========")


if __name__ == "__main__":
    main()
