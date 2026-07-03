import requests


def analyze_headers(url):

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        response = requests.get(
            url,
            timeout=10,
            allow_redirects=True
        )

        headers = response.headers

        score = 100
        recommendations = []

        def check(name):
            return name in headers

        result = {

            "url": response.url,

            "status": response.status_code,

            "server": headers.get("Server", "Unknown"),

            "https": response.url.startswith("https://"),

            "hsts": check("Strict-Transport-Security"),

            "csp": check("Content-Security-Policy"),

            "xframe": check("X-Frame-Options"),

            "xcontent": check("X-Content-Type-Options"),

            "referrer": check("Referrer-Policy"),

            "permissions": check("Permissions-Policy"),

            "powered_by": headers.get("X-Powered-By", "Hidden")

        }

        checks = [
            ("https", "Enable HTTPS."),
            ("hsts", "Enable HSTS."),
            ("csp", "Configure Content-Security-Policy."),
            ("xframe", "Add X-Frame-Options."),
            ("xcontent", "Add X-Content-Type-Options."),
            ("referrer", "Configure Referrer-Policy."),
            ("permissions", "Configure Permissions-Policy.")
        ]

        for key, message in checks:

            if not result[key]:
                score -= 10
                recommendations.append(message)

        score = max(score, 0)

        if score >= 90:
            risk = "Low"
        elif score >= 70:
            risk = "Medium"
        else:
            risk = "High"

        result["score"] = score
        result["risk"] = risk
        result["recommendations"] = recommendations

        return result

    except Exception as e:

        return {
            "error": str(e)
        }