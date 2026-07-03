from app.extensions import db
from datetime import datetime


class AuditLog(db.Model):

    __tablename__ = "audit_logs"

    id = db.Column(db.Integer, primary_key=True)

    user_email = db.Column(db.String(120))

    action = db.Column(db.String(100))

    status = db.Column(db.String(20))

    ip_address = db.Column(db.String(50))

    browser = db.Column(db.String(250))

    timestamp = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )