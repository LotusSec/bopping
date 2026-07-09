"""
BOPPING — XSS Scanner
Tests URL parameters for reflected XSS signatures.
Educational use only.
"""

import urllib.parse
from configs.config import XSS_PAYLOADS
from core import ui, http_client, logger


def _inject(base_url: str, param: str, payload: str) -> str:
    parsed = urllib.parse.urlparse(base_url)
    qs = urllib.parse.parse_qs(parsed.query)
    qs[param] = [payload]
    return urllib.parse.urlunparse(parsed._replace(query=urllib.parse.urlencode(qs, doseq=True)))


def run() -> None:
    ui.section_title("XSS Scanner")
    ui.print_info("⚠  Only test URLs you own or have written authorisation to test.")
    print()

    url = ui.ask("Enter target URL (with ?param=value)")
    if not url or "?" not in url:
        ui.print_error("URL must contain query parameters.")
        ui.pause()
        return

    parsed = urllib.parse.urlparse(url)
    params = list(urllib.parse.parse_qs(parsed.query).keys())

    findings: list[dict] = []

    for param in params:
        for payload in XSS_PAYLOADS:
            test_url = _inject(url, param, payload)
            r = http_client.get(test_url)
            if r and payload in r.text:
                ui.print_found(f"XSS  param={param}", f"payload reflected: {payload[:40]}")
                findings.append({"param": param, "payload": payload})
                break
        else:
            ui.print_not_found(f"param={param} — not vulnerable")

    print()
    if findings:
        ui.print_error(f"{len(findings)} reflected XSS candidate(s) found!")
    else:
        ui.print_success("No XSS signatures reflected.")

    logger.log("XSS_SCANNER", f"url={url} findings={len(findings)}")
    ui.pause()
