from flask import Blueprint, render_template, request
from flask_login import login_required
from app.extensions import csrf
from app.services.whois_service import lookup_domain

whois_bp = Blueprint(
    "whois",
    __name__,
    url_prefix="/whois"
)


@whois_bp.route("/", methods=["GET", "POST"])
@csrf.exempt
@login_required
def home():

    result = None

    if request.method == "POST":

        domain = request.form.get("domain")

        result = lookup_domain(domain)

    return render_template(
        "whois/whois.html",
        result=result
    )