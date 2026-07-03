from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER


def generate_pdf(scan, filename):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    title = styles["Heading1"]
    title.alignment = TA_CENTER

    elements = []

    elements.append(
        Paragraph("SentinelX AI Security Report", title)
    )

    elements.append(Spacer(1,20))

    data = [

        ["Website", scan.website],

        ["Security Score", f"{scan.score}/100"],

        ["Risk Level", scan.risk],

        ["HTTPS", scan.https],

        ["Status Code", scan.status],

        ["Server", scan.server],

        ["HSTS", scan.hsts],

        ["Content Security Policy", scan.csp],

        ["X-Frame-Options", scan.xframe],

        ["X-Content-Type-Options", scan.xcontent],

        ["Scan Date", str(scan.scanned_at)]

    ]

    table = Table(data)

    table.setStyle(

        TableStyle([

            ("BACKGROUND",(0,0),(-1,0),colors.darkblue),

            ("TEXTCOLOR",(0,0),(-1,0),colors.white),

            ("GRID",(0,0),(-1,-1),1,colors.grey),

            ("BACKGROUND",(0,1),(0,-1),colors.lightgrey),

            ("BOTTOMPADDING",(0,0),(-1,0),10),

        ])

    )

    elements.append(table)

    doc.build(elements)