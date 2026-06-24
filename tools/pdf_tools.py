from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.platypus import Spacer
from reportlab.platypus import PageBreak
from reportlab.lib.styles import getSampleStyleSheet

import json


def generate_pdf():

    with open(
        "market_report.json",
        "r",
        encoding="utf-8"
    ) as f:

        report = json.load(f)

    doc = SimpleDocTemplate("market_report.pdf")
    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "MARKET INTELLIGENCE REPORT",
            styles["Title"]
        )
    )

    story.append(
        Spacer(1, 20)
    )

    for theme in report["themes"]:

        story.append(
            Paragraph(
                theme["theme"],
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                f"Posts: {theme['post_count']}",
                styles["BodyText"]
            )
        )

        story.append(
            Paragraph(
                f"Trend Score: {theme['trend_score']}",
                styles["BodyText"]
            )
        )

        story.append(
            Spacer(1, 12)
        )

        story.append(
            Paragraph(
                "Startup Ideas",
                styles["Heading3"]
            )
        )

        for idea in theme["startup_ideas"]:

            story.append(
                Paragraph(
                    f"• {idea['name']}",
                    styles["BodyText"]
                )
            )

        story.append(
            PageBreak()
        )

    doc.build(story)

    print("PDF generated successfully.")