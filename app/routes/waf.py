from flask import (
    Blueprint,
    render_template,
    request
)

from flask_login import login_required

from app.services.waf_service import detect_waf

waf = Blueprint(
    "waf",
    __name__,
    url_prefix="/waf"
)


@waf.route("/", methods=["GET", "POST"])
@login_required
def home():

    result = None

    if request.method == "POST":

        url = request.form.get("url", "").strip()

        if url:
            result = detect_waf(url)

    return render_template(
        "waf/detector.html",
        result=result
    )