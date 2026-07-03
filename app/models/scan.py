from app.extensions import db
from datetime import datetime


class Scan(db.Model):

    __tablename__ = "scans"

    id = db.Column(db.Integer, primary_key=True)

    url = db.Column(db.String(300), nullable=False)

    https = db.Column(db.Boolean)

    security_score = db.Column(db.Integer)

    scan_time = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    user_email = db.Column(db.String(120))