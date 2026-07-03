from flask import Blueprint, render_template, request
from flask_login import login_required
from app.extensions import csrf

from app.services.scanner_service import scan_website
from app.services.ssl_service import analyze_ssl
from app.services.whois_service import lookup_domain
from app.services.dns_service import analyze_dns
from app.services.port_service import scan_ports
from app.services.ai_advisor import generate_ai_report

deep_scan = Blueprint(
    "deep_scan",
    __name__,
    url_prefix="/deepscan"
)


@deep_scan.route("/", methods=["GET", "POST"])
@csrf.exempt
@login_required
def home():

    report = None

    if request.method == "POST":

        website = request.form.get("website")

        host = (
            website.replace("https://", "")
            .replace("http://", "")
            .split("/")[0]
        )

        web = scan_website(website)
        ssl = analyze_ssl(host)
        whois = lookup_domain(host)
        dns = analyze_dns(host)
        ports = scan_ports(host)

        ai = None

        if web and not web.get("error"):
            ai = generate_ai_report(web)

        report = {

            "website": website,

            "website_scan": web,

            "ssl": ssl,

            "whois": whois,

            "dns": dns,

            "ports": ports,

            "ai": ai

        }

    return render_template(
        "deep_scan/deep_scan.html",
        report=report
    )