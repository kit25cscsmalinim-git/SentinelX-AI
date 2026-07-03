from app.extensions import db


class ScanHistory(db.Model):

    __tablename__ = "scan_history"

    id = db.Column(db.Integer, primary_key=True)

    user_email = db.Column(db.String(120), nullable=False)

    website = db.Column(db.String(300), nullable=False)

    score = db.Column(db.Integer)

    risk = db.Column(db.String(20))

    https = db.Column(db.Boolean)

    status = db.Column(db.Integer)

    server = db.Column(db.String(120))

    hsts = db.Column(db.Boolean)

    csp = db.Column(db.Boolean)

    xframe = db.Column(db.Boolean)

    xcontent = db.Column(db.Boolean)

    scanned_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )