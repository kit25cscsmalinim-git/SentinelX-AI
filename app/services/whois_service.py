import whois


def lookup_domain(domain):
    try:
        w = whois.whois(domain)

        return {
            "success": True,
            "domain": w.domain_name,
            "registrar": w.registrar,
            "creation_date": w.creation_date,
            "expiration_date": w.expiration_date,
            "name_servers": w.name_servers,
            "emails": w.emails,
            "country": getattr(w, "country", "N/A")
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }