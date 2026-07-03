import dns.resolver


def get_txt(name):
    try:
        answers = dns.resolver.resolve(name, "TXT")
        return [str(r) for r in answers]
    except Exception:
        return []


def get_mx(domain):
    try:
        answers = dns.resolver.resolve(domain, "MX")
        return [str(r.exchange) for r in answers]
    except Exception:
        return []


def analyze_email_security(domain):

    mx = get_mx(domain)

    spf = any(
        "v=spf1" in txt.lower()
        for txt in get_txt(domain)
    )

    dmarc = len(
        get_txt("_dmarc." + domain)
    ) > 0

    dkim = len(
        get_txt("default._domainkey." + domain)
    ) > 0

    score = 100
    recommendations = []

    if not mx:
        score -= 15
        recommendations.append(
            "No MX records detected."
        )

    if not spf:
        score -= 20
        recommendations.append(
            "Configure SPF."
        )

    if not dmarc:
        score -= 20
        recommendations.append(
            "Configure DMARC."
        )

    if not dkim:
        score -= 20
        recommendations.append(
            "Configure DKIM."
        )

    if score >= 90:
        risk = "Low"

    elif score >= 70:
        risk = "Medium"

    else:
        risk = "High"

    return {

        "domain": domain,

        "mx": mx,

        "spf": spf,

        "dmarc": dmarc,

        "dkim": dkim,

        "score": score,

        "risk": risk,

        "recommendations": recommendations

    }