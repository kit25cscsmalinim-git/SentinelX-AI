from flask import Blueprint, jsonify
from flask_login import login_required, current_user

from app.models.scan_history import ScanHistory

api = Blueprint(
    "api",
    __name__,
    url_prefix="/api"
)


@api.route("/dashboard")
@login_required
def dashboard_data():

    scans = ScanHistory.query.filter_by(
        user_email=current_user.email
    ).all()

    total = len(scans)

    if total == 0:
        avg = 0
    else:
        avg = round(
            sum(scan.score for scan in scans) / total
        )

    latest = []

    for scan in scans[-5:][::-1]:

        latest.append({

            "website": scan.website,

            "score": scan.score,

            "risk": scan.risk,

            "date": scan.scanned_at.strftime("%d-%m-%Y %H:%M")

        })

    return jsonify({

        "total": total,

        "average": avg,

        "latest": latest

    })