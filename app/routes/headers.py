from flask import (
    Blueprint,
    render_template,
    request
)

from flask_login import login_required

from app.services.headers_service import analyze_headers

headers = Blueprint(
    "headers",
    __name__,
    url_prefix="/headers"
)


@headers.route("/", methods=["GET", "POST"])
@login_required
def home():

    result = None

    if request.method == "POST":

        url = request.form.get("url", "").strip()

        if url:

            result = analyze_headers(url)

    return render_template(
        "headers/analyzer.html",
        result=result
    )