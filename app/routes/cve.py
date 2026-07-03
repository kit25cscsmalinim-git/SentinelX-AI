from flask import (
    Blueprint,
    render_template,
    request
)

from flask_login import login_required
from app.extensions import csrf

from app.services.cve_service import lookup_cves

cve_bp = Blueprint(
    "cve",
    __name__,
    url_prefix="/cve"
)


@cve_bp.route("/", methods=["GET", "POST"])
@csrf.exempt
@login_required
def home():

    results = None

    if request.method == "POST":

        server = request.form.get("server")

        results = lookup_cves(server)

    return render_template(
        "cve/cve.html",
        results=results
    )