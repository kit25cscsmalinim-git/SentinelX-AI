import requests


WAF_SIGNATURES = {

    "cloudflare": "cloudflare",

    "akamai": "akamai",

    "imperva": "imperva",

    "sucuri": "sucuri",

    "aws": "awselb",

    "fastly": "fastly",

    "stackpath": "stackpath",

    "azure": "azure",

    "f5": "bigip"

}


def detect_waf(url):

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:

        response = requests.get(
            url,
            timeout=10,
            allow_redirects=True
        )

        headers = response.headers

        server = headers.get("Server", "").lower()

        powered = headers.get(
            "X-Powered-By",
            ""
        ).lower()

        detected = "Unknown"

        for waf, signature in WAF_SIGNATURES.items():

            if signature in server or signature in powered:

                detected = waf.title()

                break

        return {

            "url": response.url,

            "status": response.status_code,

            "server": headers.get("Server", "Unknown"),

            "powered": headers.get(
                "X-Powered-By",
                "Hidden"
            ),

            "waf": detected

        }

    except Exception as e:

        return {

            "error": str(e)

        }