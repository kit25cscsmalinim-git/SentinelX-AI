from flask import Blueprint, render_template

from flask_login import login_required, current_user

from app.models.scan_history import ScanHistory

history = Blueprint(

    "history",

    __name__,

    url_prefix="/history"

)


@history.route("/")
@login_required
def home():

    scans = ScanHistory.query.filter_by(

        user_email=current_user.email

    ).order_by(

        ScanHistory.scanned_at.desc()

    ).all()

    return render_template(

        "history/history.html",

        scans=scans

    )