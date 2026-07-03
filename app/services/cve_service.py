import requests


def lookup_cves(server):

    try:

        url = (
            "https://services.nvd.nist.gov/rest/json/cves/2.0"
            f"?keywordSearch={server}"
        )

        response = requests.get(
            url,
            timeout=10
        )

        data = response.json()

        vulnerabilities = []

        for item in data.get("vulnerabilities", [])[:5]:

            cve = item["cve"]

            vulnerabilities.append({

                "id": cve["id"],

                "published": cve["published"],

                "description": cve["descriptions"][0]["value"][:250]

            })

        return vulnerabilities

    except Exception:

        return []