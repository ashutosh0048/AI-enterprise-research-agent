
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable,
)


class PDFExporter:

    def export(self, markdown_report: str, output_path: str):

        """
        Convert a Markdown research report into a formatted PDF.
        Supports headings, paragraphs, bullet points and basic
        inline bold formatting.
        """

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        document = SimpleDocTemplate(
            str(path),
            pagesize=A4,
            rightMargin=0.7 * inch,
            leftMargin=0.7 * inch,
            topMargin=0.7 * inch,
            bottomMargin=0.7 * inch
        )

        styles = getSampleStyleSheet()

        styles.add(
            ParagraphStyle(
                name="ReportTitle",
                parent=styles["Title"],
                fontSize=22,
                leading=28,
                alignment=TA_CENTER,
                spaceAfter=20
            )
        )

        styles.add(
            ParagraphStyle(
                name="SectionHeading",
                parent=styles["Heading2"],
                fontSize=15,
                leading=20,
                spaceBefore=16,
                spaceAfter=9,
                textColor=colors.HexColor("#17365D")
            )
        )

        styles.add(
            ParagraphStyle(
                name="ReportBody",
                parent=styles["BodyText"],
                fontSize=10,
                leading=15,
                spaceAfter=8
            )
        )

        story = []

        for line in markdown_report.splitlines():

            line = line.strip()

            if not line:
                story.append(Spacer(1, 5))
                continue

            if line == "---":
                story.append(
                    HRFlowable(
                        width="100%",
                        thickness=0.7,
                        color=colors.grey
                    )
                )
                story.append(Spacer(1, 8))
                continue

            # Main heading
            if line.startswith("# "):

                text = escape(line[2:])

                story.append(
                    Paragraph(text, styles["ReportTitle"])
                )

            # Section heading
            elif line.startswith("## "):

                text = escape(line[3:])

                story.append(
                    Paragraph(text, styles["SectionHeading"])
                )

            # Subheading
            elif line.startswith("### "):

                text = escape(line[4:])

                story.append(
                    Paragraph(text, styles["Heading3"])
                )

            # Bullet point
            elif line.startswith("- "):

                text = escape(line[2:])

                story.append(
                    Paragraph(
                        "&#8226; " + text,
                        styles["ReportBody"]
                    )
                )

            # Numbered reference
            elif (
                len(line) > 2
                and line[0].isdigit()
                and ". " in line[:5]
            ):

                story.append(
                    Paragraph(
                        escape(line),
                        styles["ReportBody"]
                    )
                )

            # Normal paragraph
            else:

                story.append(
                    Paragraph(
                        escape(line),
                        styles["ReportBody"]
                    )
                )

        document.build(story)

        return str(path)


pdf_exporter = PDFExporter()
