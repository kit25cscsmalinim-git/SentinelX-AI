from flask import (
    Blueprint,
    render_template,
    request
)

from flask_login import login_required

from app.extensions import csrf
from app.services.ssl_service import analyze_ssl


ssl_bp = Blueprint(
    "ssl",
    __name__,
    url_prefix="/ssl"
)


@ssl_bp.route("/", methods=["GET", "POST"])
@csrf.exempt
@login_required
def home():

    result = None

    if request.method == "POST":

        url = request.form.get("url")

        url = (
            url.replace("https://", "")
               .replace("http://", "")
               .split("/")[0]
        )

        result = analyze_ssl(url)

    return render_template(
        "ssl/ssl.html",
        result=result
    )