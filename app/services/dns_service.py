import dns.resolver


def get_records(domain, record_type):
    try:
        answers = dns.resolver.resolve(domain, record_type)
        return [str(r) for r in answers]
    except Exception:
        return []


def analyze_dns(domain):

    a_records = get_records(domain, "A")
    aaaa_records = get_records(domain, "AAAA")
    mx_records = get_records(domain, "MX")
    ns_records = get_records(domain, "NS")
    txt_records = get_records(domain, "TXT")

    txt_combined = " ".join(txt_records).lower()

    spf = "v=spf1" in txt_combined
    dmarc = len(get_records("_dmarc." + domain, "TXT")) > 0

    # Basic DKIM check
    dkim = len(
        get_records("default._domainkey." + domain, "TXT")
    ) > 0

    score = 100

    recommendations = []

    if not spf:
        score -= 15
        recommendations.append(
            "Configure an SPF record."
        )

    if not dmarc:
        score -= 15
        recommendations.append(
            "Configure a DMARC policy."
        )

    if not dkim:
        score -= 15
        recommendations.append(
            "Configure DKIM signing."
        )

    if not mx_records:
        score -= 10
        recommendations.append(
            "No MX records detected."
        )

    if score >= 90:
        risk = "Low"

    elif score >= 70:
        risk = "Medium"

    else:
        risk = "High"

    return {

        "domain": domain,

        "a": a_records,

        "aaaa": aaaa_records,

        "mx": mx_records,

        "ns": ns_records,

        "spf": spf,

        "dmarc": dmarc,

        "dkim": dkim,

        "score": score,

        "risk": risk,

        "recommendations": recommendations

    }