def generate_ai_report(scan):

    score = scan["score"]

    recommendations = []

    if not scan["https"]:
        recommendations.append({
            "priority": "Critical",
            "message": "HTTPS is not enabled. Install a valid SSL/TLS certificate."
        })

    if not scan["hsts"]:
        recommendations.append({
            "priority": "High",
            "message": "Enable HSTS to protect users against SSL stripping attacks."
        })

    if not scan["csp"]:
        recommendations.append({
            "priority": "High",
            "message": "Add a Content Security Policy to reduce XSS risk."
        })

    if not scan["xframe"]:
        recommendations.append({
            "priority": "Medium",
            "message": "Configure X-Frame-Options to mitigate clickjacking."
        })

    if not scan["xcontent"]:
        recommendations.append({
            "priority": "Medium",
            "message": "Enable X-Content-Type-Options to prevent MIME sniffing."
        })

    if score >= 90:
        overall = "Excellent"
    elif score >= 75:
        overall = "Good"
    elif score >= 60:
        overall = "Fair"
    else:
        overall = "Poor"

    return {
        "overall": overall,
        "recommendations": recommendations
    }