from flask import (
    Blueprint,
    render_template
)

from flask_login import (
    login_required,
    current_user
)

from sqlalchemy import func

from app.models.user import User
from app.models.scan_history import ScanHistory
from app.models.malware_history import MalwareHistory
from app.extensions import db
admin = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)


@admin.route("/")
@login_required
def home():

    # Temporary admin check
    if current_user.email != "admin@sentinelx.com":

        return "<h2>Access Denied</h2>"

    total_users = User.query.count()

    total_scans = ScanHistory.query.count()

    malware_scans = MalwareHistory.query.count()

    avg_score = db.session.query(
        func.avg(
            ScanHistory.score
        )
    ).scalar()

    if avg_score is None:
        avg_score = 0

    recent_users = User.query.order_by(
        User.id.desc()
    ).limit(5)

    recent_scans = ScanHistory.query.order_by(
        ScanHistory.id.desc()
    ).limit(5)

    recent_malware = MalwareHistory.query.order_by(
        MalwareHistory.id.desc()
    ).limit(5)

    return render_template(

        "admin/dashboard.html",

        total_users=total_users,

        total_scans=total_scans,

        malware_scans=malware_scans,

        avg_score=round(avg_score),

        recent_users=recent_users,

        recent_scans=recent_scans,

        recent_malware=recent_malware

    )