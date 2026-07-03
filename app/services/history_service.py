from app.extensions import db
from app.models.scan_history import ScanHistory


def save_scan(user, website, result):

    score = result["score"]

    if score >= 90:
        risk = "Low"

    elif score >= 70:
        risk = "Medium"

    else:
        risk = "High"

    scan = ScanHistory(

        user_email=user.email,

        website=website,

        score=score,

        risk=risk,

        https=result["https"],

        status=result["status"],

        server=result["server"],

        hsts=result["hsts"],

        csp=result["csp"],

        xframe=result["xframe"],

        xcontent=result["xcontent"]

    )

    db.session.add(scan)

    db.session.commit()