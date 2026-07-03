
# =====================================
# app/routes/auth.py
# =====================================

from flask import (
    Blueprint,
    render_template,
    redirect,
    url_for,
    flash,
    request
)

from app.forms import (
    RegisterForm,
    LoginForm
)

from app.services.auth_service import (
    register_user,
    login_user_service
)

from flask_login import (
    logout_user,
    login_required
)

auth = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)


@auth.route("/register", methods=["GET", "POST"])
def register():

    form = RegisterForm()

    if form.validate_on_submit():

        success, message = register_user(
            form,
            request.remote_addr,
            request.user_agent.string
        )

        if success:
            flash(message, "success")

            return redirect(
                url_for("auth.login")
            )

        flash(message, "danger")

    return render_template(
        "auth/register.html",
        form=form
    )


@auth.route("/login", methods=["GET", "POST"])
def login():

    form = LoginForm()

    if form.validate_on_submit():

        success, message = login_user_service(
            form,
            request.remote_addr,
            request.user_agent.string
        )

        if success:
            print("✅ LOGIN SUCCESS")
            print(
                "Dashboard URL:",
                url_for("dashboard.home")
            )

            flash(message, "success")

            return redirect(
                url_for("dashboard.home")
            )

        else:
            print(
                "❌ LOGIN FAILED:",
                message
            )

            flash(message, "danger")

    return render_template(
        "auth/login.html",
        form=form
    )
@auth.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "Logged out successfully.",
        "success"
    )

    return redirect(
        url_for("main.home")
    )
