from difflib import get_close_matches

KNOWLEDGE_BASE = {
    "sql injection":
        "SQL Injection allows attackers to execute malicious SQL queries. Use parameterized queries and ORM frameworks to prevent it.",

    "xss":
        "Cross-Site Scripting (XSS) allows attackers to inject JavaScript into web pages. Sanitize user input and use Content Security Policy.",

    "csrf":
        "Cross-Site Request Forgery tricks users into performing unwanted actions. Use CSRF tokens to protect forms.",

    "https":
        "HTTPS encrypts communication between the browser and server using TLS.",

    "hsts":
        "HSTS forces browsers to always use HTTPS, preventing protocol downgrade attacks.",

    "csp":
        "Content Security Policy restricts which scripts and resources a browser may load, helping prevent XSS.",

    "dnssec":
        "DNSSEC protects DNS responses from spoofing and cache poisoning using digital signatures.",

    "spf":
        "SPF helps prevent email spoofing by specifying which mail servers can send mail for a domain.",

    "dmarc":
        "DMARC builds on SPF and DKIM to protect against email spoofing and phishing.",

    "dkim":
        "DKIM digitally signs outgoing email so recipients can verify authenticity.",

    "ssl":
        "SSL/TLS encrypts network traffic and protects sensitive data during transmission.",

    "firewall":
        "A firewall filters incoming and outgoing traffic according to security rules.",

    "waf":
        "A Web Application Firewall protects websites against attacks such as SQL Injection and XSS.",

    "malware":
        "Malware includes viruses, ransomware, trojans, spyware, and worms that harm systems.",

    "password":
        "Use passwords with at least 12 characters including uppercase, lowercase, numbers, and symbols.",

    "cve":
        "A CVE (Common Vulnerabilities and Exposures) is a publicly disclosed cybersecurity vulnerability."
}


def ask_ai(question):

    question = question.lower()

    for key in KNOWLEDGE_BASE:

        if key in question:

            return KNOWLEDGE_BASE[key]

    matches = get_close_matches(
        question,
        KNOWLEDGE_BASE.keys(),
        n=1,
        cutoff=0.4
    )

    if matches:

        return KNOWLEDGE_BASE[matches[0]]

    return (
        "I couldn't find an exact answer. "
        "Try asking about SSL, CSP, HSTS, SQL Injection, DNSSEC, "
        "SPF, DKIM, DMARC, WAF, Malware, Passwords, or CVEs."
    )