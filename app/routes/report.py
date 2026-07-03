from flask import Blueprint, render_template
from flask_login import login_required

from app.models.scan_history import ScanHistory

report = Blueprint(
    "report",
    __name__,
    url_prefix="/report"
)


@report.route("/<int:scan_id>")
@login_required
def view(scan_id):

    scan = ScanHistory.query.get_or_404(scan_id)

    return render_template(
        "report/view.html",
        scan=scan
    )