from io import BytesIO
from datetime import datetime

from flask import (
    Blueprint,
    send_file,
    abort
)

from flask_login import (
    login_required,
    current_user
)

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER

from app.models.scan_history import ScanHistory


pdf = Blueprint(
    "pdf",
    __name__,
    url_prefix="/pdf"
)


@pdf.route("/<int:scan_id>")
@login_required
def download(scan_id):

    scan = ScanHistory.query.filter_by(
        id=scan_id,
        user_email=current_user.email
    ).first()

    if not scan:
        abort(404)

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER

    heading = styles["Heading2"]
    normal = styles["BodyText"]

    story = []

    report_id = datetime.now().strftime("SX-%Y%m%d-%H%M%S")

    # ==========================================
    # TITLE
    # ==========================================

    story.append(
        Paragraph(
            "SentinelX AI",
            title_style
        )
    )

    story.append(
        Paragraph(
            "<b>Enterprise Website Security Report</b>",
            heading
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            f"<b>Report ID:</b> {report_id}",
            normal
        )
    )

    story.append(
        Paragraph(
            f"<b>Generated On:</b> "
            f"{datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
            normal
        )
    )

    story.append(Spacer(1, 20))

    # ==========================================
    # WEBSITE INFORMATION
    # ==========================================

    story.append(
        Paragraph(
            "<b>Website Information</b>",
            heading
        )
    )

    story.append(Spacer(1, 10))

    info = [
        ["Website", scan.website],
        ["Security Score", f"{scan.score}/100"],
        ["Risk Level", scan.risk],
        [
            "Scan Date",
            scan.scanned_at.strftime("%d-%m-%Y %H:%M")
        ]
    ]

    info_table = Table(
        info,
        colWidths=[150, 300]
    )

    info_table.setStyle(
        TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("BACKGROUND", (0, 0), (0, -1),
             colors.HexColor("#DCEEFF")),
            ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ])
    )

    story.append(info_table)

    story.append(Spacer(1, 20))

    # ==========================================
    # SECURITY SUMMARY
    # ==========================================

    story.append(
        Paragraph(
            "<b>Security Summary</b>",
            heading
        )
    )

    story.append(Spacer(1, 10))

    summary = [
        ["HTTPS", str(scan.https)],
        ["HTTP Status", str(scan.status)],
        ["Server", str(scan.server)],
        ["HSTS", str(scan.hsts)],
        ["Content Security Policy", str(scan.csp)],
        ["X-Frame-Options", str(scan.xframe)],
        ["X-Content-Type-Options", str(scan.xcontent)]
    ]

    summary_table = Table(
        summary,
        colWidths=[220, 230]
    )

    summary_table.setStyle(
        TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("BACKGROUND", (0, 0), (0, -1),
             colors.HexColor("#EAF7EA")),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ])
    )

    story.append(summary_table)

    story.append(Spacer(1, 25))

    # ==========================================
    # AI RECOMMENDATION
    # ==========================================

    story.append(
        Paragraph(
            "<b>AI Security Recommendation</b>",
            heading
        )
    )

    story.append(Spacer(1, 10))

    if scan.score >= 90:

        recommendation = """
        Excellent security configuration detected.
        The website follows most recommended security practices.

        Continue monitoring SSL certificates,
        update server software regularly,
        and perform periodic security audits.
        """

    elif scan.score >= 70:

        recommendation = """
        Moderate security posture detected.

        Improve missing HTTP security headers,
        strengthen SSL configuration,
        and enable additional browser protections.
        """

    else:

        recommendation = """
        High Risk Website.

        Immediate remediation is recommended.

        Enable HTTPS,
        configure HSTS,
        implement Content Security Policy,
        and review overall server security.
        """

    story.append(
        Paragraph(
            recommendation,
            normal
        )
    )

    story.append(Spacer(1, 25))

    # ==========================================
    # DISCLAIMER
    # ==========================================

    story.append(
        Paragraph(
            "<b>Disclaimer</b>",
            heading
        )
    )

    story.append(
        Paragraph(
            "This report is automatically generated by SentinelX AI "
            "based on publicly available security information. "
            "It should be used for informational purposes and does "
            "not replace a full penetration test.",
            normal
        )
    )

    story.append(Spacer(1, 30))

    # ==========================================
    # FOOTER
    # ==========================================

    story.append(
        Paragraph(
            "<b>Generated by SentinelX AI</b>",
            heading
        )
    )

    story.append(
        Paragraph(
            "AI Powered Cybersecurity Platform",
            normal
        )
    )

    story.append(
        Paragraph(
            "© 2026 SentinelX AI. All Rights Reserved.",
            normal
        )
    )

    # ==========================================
    # BUILD PDF
    # ==========================================

    doc.build(story)

    buffer.seek(0)

    safe_name = (
        scan.website
        .replace("https://", "")
        .replace("http://", "")
        .replace("/", "_")
    )

    return send_file(
        buffer,
        as_attachment=True,
        download_name=f"{safe_name}_Security_Report.pdf",
        mimetype="application/pdf"
    )