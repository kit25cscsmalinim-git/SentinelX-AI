from flask import (
    Blueprint,
    render_template,
    request
)

from flask_login import login_required
from app.extensions import csrf

from app.services.port_service import scan_ports


port_bp = Blueprint(
    "port",
    __name__,
    url_prefix="/port"
)


@port_bp.route("/", methods=["GET", "POST"])
@csrf.exempt
@login_required
def home():

    result = None

    if request.method == "POST":

        host = request.form.get("host")

        result = scan_ports(host)

    return render_template(
        "port/port.html",
        result=result
    )