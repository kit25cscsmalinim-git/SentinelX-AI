from io import BytesIO

from reportlab.lib.styles import getSampleStyleSheet

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)


def create_pdf(scan):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "<b><font size=18>SentinelX AI</font></b>",
            styles["Title"]
        )
    )

    story.append(
        Paragraph(
            "Website Security Report",
            styles["Heading2"]
        )
    )

    story.append(Spacer(1,20))

    story.append(
        Paragraph(
            f"<b>Website:</b> {scan.website}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Security Score:</b> {scan.score}/100",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Risk Level:</b> {scan.risk}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1,15))

    story.append(
        Paragraph(
            "<b>Security Headers</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            f"HTTPS : {scan.https}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"HSTS : {scan.hsts}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"CSP : {scan.csp}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"X-Frame : {scan.xframe}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"X-Content : {scan.xcontent}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1,20))

    if scan.score >= 90:

        ai = "Excellent security posture."

    elif scan.score >= 70:

        ai = "Some security improvements are recommended."

    else:

        ai = "Critical vulnerabilities detected."

    story.append(
        Paragraph(
            "<b>AI Recommendation</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            ai,
            styles["Normal"]
        )
    )

    doc.build(story)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf