import socket
import ssl
from datetime import datetime


def analyze_ssl(hostname):

    try:

        context = ssl.create_default_context()

        with socket.create_connection((hostname, 443), timeout=5) as sock:

            with context.wrap_socket(
                sock,
                server_hostname=hostname
            ) as ssock:

                cert = ssock.getpeercert()

        issuer = dict(x[0] for x in cert["issuer"])
        subject = dict(x[0] for x in cert["subject"])

        expiry = datetime.strptime(
            cert["notAfter"],
            "%b %d %H:%M:%S %Y %Z"
        )

        days_left = (expiry - datetime.utcnow()).days

        return {

            "valid": True,

            "subject": subject.get("commonName"),

            "issuer": issuer.get("commonName"),

            "version": cert.get("version"),

            "serial": cert.get("serialNumber"),

            "expires": expiry.strftime("%d-%m-%Y"),

            "days_left": days_left

        }

    except Exception as e:

        return {

            "valid": False,

            "error": str(e)

        }