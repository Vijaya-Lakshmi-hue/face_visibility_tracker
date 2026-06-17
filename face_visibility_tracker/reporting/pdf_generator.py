from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


class PDFGenerator:

    @staticmethod
    def generate(
        report,
        filename
    ):

        doc = SimpleDocTemplate(
            filename
        )

        styles = (
            getSampleStyleSheet()
        )

        content = []

        content.append(
            Paragraph(
                "Interview Monitoring Report",
                styles["Title"]
            )
        )

        content.append(
            Spacer(1, 12)
        )

        for key, value in report.items():

            content.append(
                Paragraph(
                    f"<b>{key}</b>: {value}",
                    styles["BodyText"]
                )
            )

        doc.build(content)