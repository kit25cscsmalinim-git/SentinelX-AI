
# =====================================
# app/services/auth_service.py
# =====================================

from flask_login import login_user

from app.extensions import db, bcrypt
from app.models.user import User
from app.services.audit_service import save_log


def register_user(form, ip_address, browser):

    existing_email = User.query.filter_by(
        email=form.email.data
    ).first()

    if existing_email:
        return False, "Email already registered."

    existing_username = User.query.filter_by(
        username=form.username.data
    ).first()

    if existing_username:
        return False, "Username already exists."

    hashed_password = bcrypt.generate_password_hash(
        form.password.data
    ).decode("utf-8")

    user = User(
        username=form.username.data,
        email=form.email.data,
        password=hashed_password
    )

    db.session.add(user)
    db.session.commit()

    save_log(
        form.email.data,
        "User Registration",
        "SUCCESS",
        ip_address,
        browser
    )

    return True, "Registration successful."


def login_user_service(form, ip_address, browser):

    user = User.query.filter_by(
        email=form.email.data
    ).first()

    if user is None:

        save_log(
            form.email.data,
            "User Login",
            "FAILED",
            ip_address,
            browser
        )

        return False, "Invalid email or password."

    if not bcrypt.check_password_hash(
        user.password,
        form.password.data
    ):

        save_log(
            form.email.data,
            "User Login",
            "FAILED",
            ip_address,
            browser
        )

        return False, "Invalid email or password."

    login_user(
        user,
        remember=form.remember.data
    )

    save_log(
        user.email,
        "User Login",
        "SUCCESS",
        ip_address,
        browser
    )

    return True, "Login successful."

