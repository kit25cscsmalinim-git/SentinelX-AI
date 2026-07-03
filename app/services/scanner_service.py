import requests


def scan_website(url):

    result = {}

    try:

        response = requests.get(
            url,
            timeout=10
        )

        headers = response.headers

        result["https"] = url.startswith("https")

        result["status"] = response.status_code

        result["server"] = headers.get(
            "Server",
            "Unknown"
        )

        result["hsts"] = (
            "Strict-Transport-Security"
            in headers
        )

        result["csp"] = (
            "Content-Security-Policy"
            in headers
        )

        result["xframe"] = (
            "X-Frame-Options"
            in headers
        )

        result["xcontent"] = (
            "X-Content-Type-Options"
            in headers
        )

        score = 0

        if result["https"]:
            score += 25

        if result["hsts"]:
            score += 20

        if result["csp"]:
            score += 20

        if result["xframe"]:
            score += 20

        if result["xcontent"]:
            score += 15

        result["score"] = score

        return result

    except Exception as e:

        return {
            "error": str(e)
        }