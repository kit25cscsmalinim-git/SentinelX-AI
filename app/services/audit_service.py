from app.extensions import db
from app.models.audit_log import AuditLog


def save_log(

    user_email,

    action,

    status,

    ip_address,

    browser

):

    log = AuditLog(

        user_email=user_email,

        action=action,

        status=status,

        ip_address=ip_address,

        browser=browser

    )

    db.session.add(log)

    db.session.commit()