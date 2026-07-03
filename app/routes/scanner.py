from flask import (
    Blueprint,
    render_template,
    request
)

from flask_login import (
    login_required,
    current_user
)

from app.services.scanner_service import scan_website
from app.services.ai_service import generate_recommendations
from app.services.ai_advisor import generate_ai_report
from app.services.history_service import save_scan


scanner = Blueprint(
    "scanner",
    __name__,
    url_prefix="/scanner"
)


@scanner.route("/", methods=["GET", "POST"])
@login_required
def scan():

    result = None
    recommendations = []
    ai_report = None

    if request.method == "POST":

        url = request.form.get("url")

        result = scan_website(url)

        if result and not result.get("error"):

            ai_report = generate_ai_report(
                result
            )

            save_scan(
                current_user,
                url,
                result
            )

            recommendations = generate_recommendations(
                result
            )

    return render_template(
        "scanner/scan.html",
        result=result,
        recommendations=recommendations,
        ai_report=ai_report
    )