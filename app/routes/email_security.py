from flask import (
    Blueprint,
    render_template,
    request
)

from flask_login import login_required

from app.services.email_security_service import analyze_email_security

email_security = Blueprint(
    "email_security",
    __name__,
    url_prefix="/email-security"
)


@email_security.route("/", methods=["GET", "POST"])
@login_required
def home():

    result = None

    if request.method == "POST":

        domain = request.form.get("domain", "").strip()

        if domain:

            domain = domain.replace("https://", "")
            domain = domain.replace("http://", "")
            domain = domain.split("/")[0]

            result = analyze_email_security(domain)

    return render_template(
        "email_security/analyzer.html",
        result=result
    )
