def generate_recommendations(result):

    recommendations = []

    if not result.get("https"):
        recommendations.append({
            "level": "High",
            "title": "HTTPS is not enabled",
            "message": (
                "Enable HTTPS and redirect all HTTP traffic "
                "to HTTPS using TLS certificates."
            )
        })

    if not result.get("hsts"):
        recommendations.append({
            "level": "Medium",
            "title": "HSTS header missing",
            "message": (
                "Add the Strict-Transport-Security header "
                "to prevent protocol downgrade attacks."
            )
        })

    if not result.get("csp"):
        recommendations.append({
            "level": "High",
            "title": "Content Security Policy missing",
            "message": (
                "Configure a Content-Security-Policy header "
                "to reduce XSS attacks."
            )
        })

    if not result.get("xframe"):
        recommendations.append({
            "level": "Medium",
            "title": "X-Frame-Options missing",
            "message": (
                "Use DENY or SAMEORIGIN to prevent clickjacking."
            )
        })

    if not result.get("xcontent"):
        recommendations.append({
            "level": "Low",
            "title": "X-Content-Type-Options missing",
            "message": (
                "Set X-Content-Type-Options to nosniff."
            )
        })

    if len(recommendations) == 0:
        recommendations.append({
            "level": "Safe",
            "title": "Excellent Security",
            "message": (
                "No major security header issues were detected."
            )
        })

    return recommendations