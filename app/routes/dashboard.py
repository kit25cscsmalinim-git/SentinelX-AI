from flask import Blueprint, render_template
from flask_login import login_required, current_user

from app.models.scan_history import ScanHistory


dashboard = Blueprint(
    "dashboard",
    __name__,
    url_prefix="/dashboard"
)


@dashboard.route("/")
@login_required
def home():

    scans = ScanHistory.query.filter_by(
        user_email=current_user.email
    ).all()

    total_scans = len(scans)

    safe = len([
        s for s in scans
        if s.score >= 90
    ])

    medium = len([
        s for s in scans
        if 70 <= s.score < 90
    ])

    high = len([
        s for s in scans
        if s.score < 70
    ])

    avg_score = 0

    if total_scans:
        avg_score = int(
            sum(
                s.score for s in scans
            ) / total_scans
        )

    recent = ScanHistory.query.filter_by(
        user_email=current_user.email
    ).order_by(
        ScanHistory.scanned_at.desc()
    ).limit(5).all()

    # Chart Data
    labels = []
    scores = []

    for scan in reversed(recent):
        labels.append(
            scan.website
        )
        scores.append(
            scan.score
        )

    return render_template(

        "dashboard/dashboard.html",

        total_scans=total_scans,

        safe=safe,

        medium=medium,

        high=high,

        avg_score=avg_score,

        recent=recent,

        labels=labels,

        scores=scores
    )