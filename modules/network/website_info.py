"""
BOPPING — Website Info & DNS Lookup
Pulls headers, tech stack hints, and DNS records for a domain.
"""

import socket
import ssl
import datetime
from core import ui, http_client, logger


def _get_headers(url: str) -> dict:
    r = http_client.get(url)
    if r:
        return dict(r.headers)
    return {}


def _detect_tech(headers: dict, body: str) -> list[str]:
    tech: list[str] = []
    server = headers.get("Server", "")
    if server:
        tech.append(f"Server: {server}")
    powered = headers.get("X-Powered-By", "")
    if powered:
        tech.append(f"Powered-By: {powered}")
    framework_hints = {
        "wp-content":   "WordPress",
        "drupal":       "Drupal",
        "joomla":       "Joomla",
        "laravel":      "Laravel",
        "django":       "Django",
        "next.js":      "Next.js",
        "react":        "React",
        "vue":          "Vue.js",
    }
    lower_body = body.lower()
    for hint, name in framework_hints.items():
        if hint in lower_body:
            tech.append(name)
    return tech


def _get_dns(domain: str) -> dict:
    results: dict = {}
    try:
        results["A"] = socket.gethostbyname(domain)
    except Exception:
        results["A"] = "N/A"
    return results


def _get_ssl(domain: str) -> dict | None:
    try:
        ctx = ssl.create_default_context()
        with ctx.wrap_socket(socket.socket(), server_hostname=domain) as s:
            s.settimeout(5)
            s.connect((domain, 443))
            cert = s.getpeercert()
            expiry = datetime.datetime.strptime(cert["notAfter"], "%b %d %H:%M:%S %Y %Z")
            issuer = dict(x[0] for x in cert.get("issuer", []))
            return {
                "issuer":      issuer.get("organizationName", "?"),
                "expires":     expiry.strftime("%Y-%m-%d"),
                "days_left":   (expiry - datetime.datetime.utcnow()).days,
                "subject":     dict(x[0] for x in cert.get("subject", [])).get("commonName", "?"),
            }
    except Exception:
        return None


def run() -> None:
    ui.section_title("Website Info Scanner")
    url = ui.ask("Enter URL (e.g. https://example.com)")
    if not url:
        ui.print_error("No URL provided.")
        ui.pause()
        return

    if not url.startswith("http"):
        url = "https://" + url

    from urllib.parse import urlparse
    domain = urlparse(url).netloc or url

    ui.print_info(f"Scanning {url} ...")
    print()

    # HTTP Info
    r = http_client.get(url)
    if r:
        ui.print_result("Status Code",   str(r.status_code))
        ui.print_result("Response Time", f"{r.elapsed.total_seconds():.2f}s")
        ui.print_result("Content-Type",  r.headers.get("Content-Type", "?"))
        ui.print_result("Content-Length",r.headers.get("Content-Length", "?"))
        tech = _detect_tech(dict(r.headers), r.text)
        ui.print_result("Technologies",  ", ".join(tech) if tech else "Not detected")

    # DNS
    print()
    ui.section_title("DNS Records")
    dns = _get_dns(domain)
    for rtype, val in dns.items():
        ui.print_result(rtype, val)

    # SSL
    print()
    ui.section_title("SSL Certificate")
    ssl_info = _get_ssl(domain)
    if ssl_info:
        ui.print_result("Issuer",     ssl_info["issuer"])
        ui.print_result("Subject",    ssl_info["subject"])
        ui.print_result("Expires",    ssl_info["expires"])
        days = ssl_info["days_left"]
        color_fn = ui.print_success if days > 30 else ui.print_error
        color_fn(f"  Days remaining: {days}")
    else:
        ui.print_error("SSL info unavailable.")

    logger.log("WEBSITE_INFO", f"url={url}")
    ui.pause()


# Alias for DNS-only
def dns_lookup_run() -> None:
    ui.section_title("DNS Lookup")
    domain = ui.ask("Enter domain (e.g. example.com)")
    if not domain:
        ui.print_error("No domain provided.")
        ui.pause()
        return
    dns = _get_dns(domain)
    print()
    for rtype, val in dns.items():
        ui.print_result(rtype, val)
    ui.pause()
