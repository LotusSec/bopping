"""
BOPPING — SQL Vulnerability Scanner
Tests a URL's query parameters for common SQL injection signatures.
Educational use only — only test systems you own or have permission to test.
"""

import urllib.parse
from configs.config import SQL_PAYLOADS
from core import ui, http_client, logger

SQL_ERRORS = [
    "you have an error in your sql syntax",
    "warning: mysql",
    "unclosed quotation mark",
    "quoted string not properly terminated",
    "sqlexception",
    "sql syntax",
    "odbc drivers error",
    "ora-",
    "microsoft ole db provider",
    "syntax error",
    "pg_query()",
    "supplied argument is not a valid",
    "unexpected token",
]


def _inject_param(base_url: str, param: str, payload: str) -> str:
    parsed = urllib.parse.urlparse(base_url)
    qs = urllib.parse.parse_qs(parsed.query)
    qs[param] = [payload]
    new_query = urllib.parse.urlencode(qs, doseq=True)
    return urllib.parse.urlunparse(parsed._replace(query=new_query))


def _is_vulnerable(response_text: str) -> bool:
    lower = response_text.lower()
    return any(err in lower for err in SQL_ERRORS)


def run() -> None:
    ui.section_title("SQL Vulnerability Scanner")
    ui.print_info("⚠  Only test URLs you own or have written authorisation to test.")
    print()

    url = ui.ask("Enter target URL (with ?param=value)")
    if not url or "?" not in url:
        ui.print_error("URL must contain query parameters (e.g. http://site.com/page?id=1)")
        ui.pause()
        return

    parsed = urllib.parse.urlparse(url)
    params = list(urllib.parse.parse_qs(parsed.query).keys())

    if not params:
        ui.print_error("No parameters found in URL.")
        ui.pause()
        return

    ui.print_info(f"Testing {len(params)} parameter(s) with {len(SQL_PAYLOADS)} payloads ...")
    print()

    findings: list[dict] = []

    for param in params:
        for payload in SQL_PAYLOADS:
            test_url = _inject_param(url, param, payload)
            r = http_client.get(test_url)
            if r and _is_vulnerable(r.text):
                ui.print_found(f"VULN  param={param}", f"payload: {payload[:40]}")
                findings.append({"param": param, "payload": payload, "url": test_url})
                break  # one hit per param is enough
        else:
            ui.print_not_found(f"param={param} — no SQLi detected")

    print()
    if findings:
        ui.print_error(f"{len(findings)} potential SQLi vulnerability(ies) found!")
        save = ui.ask("Save report? [y/N]").lower()
        if save == "y":
            path = logger.save_result("sql_scan", {"target": url, "findings": findings})
            ui.print_success(f"Saved → {path}")
    else:
        ui.print_success("No SQL injection signatures detected.")

    logger.log("SQL_SCANNER", f"url={url} findings={len(findings)}")
    ui.pause()
