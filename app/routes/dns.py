from flask import (
    Blueprint,
    render_template,
    request
)

from flask_login import login_required

from app.services.dns_service import analyze_dns

dns = Blueprint(
    "dns",
    __name__,
    url_prefix="/dns"
)


@dns.route("/", methods=["GET", "POST"])
@login_required
def home():

    result = None

    if request.method == "POST":

        domain = request.form.get("domain", "").strip()

        if domain:

            domain = domain.replace("https://", "")
            domain = domain.replace("http://", "")
            domain = domain.split("/")[0]

            result = analyze_dns(domain)

    return render_template(
        "dns/analyzer.html",
        result=result
    )