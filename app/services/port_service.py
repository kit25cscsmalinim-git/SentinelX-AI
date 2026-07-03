import socket
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor


COMMON_PORTS = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP Alt"
}


def check_port(ip, port, service):

    sock = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    sock.settimeout(0.5)

    status = sock.connect_ex(
        (ip, port)
    )

    sock.close()

    return {
        "port": port,
        "service": service,
        "status": "Open" if status == 0 else "Closed"
    }


def scan_ports(host):

    try:

        # Accept both URLs and plain domains
        if not host.startswith(
            ("http://", "https://")
        ):
            host = "http://" + host

        hostname = urlparse(
            host
        ).hostname

        if not hostname:
            return {
                "success": False,
                "error": "Invalid domain."
            }

        try:
            ip = socket.gethostbyname(
                hostname
            )

        except Exception:
            return {
                "success": False,
                "error": "Invalid domain."
            }

        with ThreadPoolExecutor(
            max_workers=25
        ) as executor:

            futures = []

            for port, service in COMMON_PORTS.items():

                futures.append(
                    executor.submit(
                        check_port,
                        ip,
                        port,
                        service
                    )
                )

            results = [
                future.result()
                for future in futures
            ]

        return {
            "success": True,
            "host": hostname,
            "ip": ip,
            "results": sorted(
                results,
                key=lambda x: x["port"]
            )
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }