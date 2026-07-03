from flask import (
    Blueprint,
    render_template,
    request
)

from flask_login import login_required

from app.services.password_service import analyze_password

password = Blueprint(
    "password",
    __name__,
    url_prefix="/password"
)


@password.route("/", methods=["GET", "POST"])
@login_required
def home():

    result = None

    if request.method == "POST":

        pwd = request.form.get("password")

        if pwd:

            result = analyze_password(pwd)

    return render_template(
        "password/checker.html",
        result=result
    )