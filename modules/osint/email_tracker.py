"""
BOPPING — Email Tracker
Validates an email address and checks breach databases.
"""

import re
from configs.config import EMAIL_APIS, EMAIL_HEADERS
from core import ui, http_client, logger


_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _validate_format(email: str) -> bool:
    return bool(_EMAIL_RE.match(email))


def _check_emailrep(email: str) -> dict | None:
    r = http_client.get(EMAIL_APIS["EmailRep"].format(email))
    if r and r.status_code == 200:
        try:
            return r.json()
        except Exception:
            pass
    return None


def _check_hibp(email: str) -> list | None:
    headers = EMAIL_HEADERS.get("HaveIBeenPwned", {})
    url = EMAIL_APIS["HaveIBeenPwned"].format(email)
    r = http_client.get(url, headers=headers)
    if r and r.status_code == 200:
        try:
            return r.json()
        except Exception:
            pass
    elif r and r.status_code == 404:
        return []   # no breaches
    return None


def run() -> None:
    ui.section_title("Email Tracker")
    email = ui.ask("Enter email address to investigate")
    if not email:
        ui.print_error("No email provided.")
        ui.pause()
        return

    if not _validate_format(email):
        ui.print_error("Invalid email format.")
        ui.pause()
        return

    results: dict = {"email": email}

    # ── EmailRep ──────────────────────────────
    ui.print_info("Querying EmailRep.io ...")
    rep = _check_emailrep(email)
    if rep:
        ui.print_result("Reputation",    rep.get("reputation", "unknown"))
        ui.print_result("Suspicious",    str(rep.get("suspicious", "?")))
        ui.print_result("References",    str(rep.get("references", "?")))
        details = rep.get("details", {})
        ui.print_result("Blacklisted",   str(details.get("blacklisted", "?")))
        ui.print_result("Spam",          str(details.get("spam", "?")))
        ui.print_result("Malicious",     str(details.get("malicious_activity", "?")))
        ui.print_result("Data Breaches", str(details.get("data_breach", "?")))
        ui.print_result("First Seen",    details.get("first_seen", "unknown"))
        ui.print_result("Last Seen",     details.get("last_seen", "unknown"))
        results["emailrep"] = rep
    else:
        ui.print_error("EmailRep returned no data (API may be rate-limited).")

    # ── HaveIBeenPwned ────────────────────────
    print()
    ui.print_info("Checking HaveIBeenPwned (requires API key in config) ...")
    breaches = _check_hibp(email)
    if breaches is None:
        ui.print_error("HIBP unavailable — add your API key to configs/config.py")
    elif len(breaches) == 0:
        ui.print_success("No breaches found in HIBP database.")
    else:
        ui.print_error(f"Found in {len(breaches)} breach(es)!")
        for b in breaches:
            name    = b.get("Name", "?")
            date    = b.get("BreachDate", "?")
            count   = b.get("PwnCount", "?")
            ui.print_result(f"  {name}", f"Date: {date} | Accounts: {count:,}" if isinstance(count, int) else f"{date}")
        results["breaches"] = breaches

    save = ui.ask("\nSave results to file? [y/N]").lower()
    if save == "y":
        path = logger.save_result("email_tracker", results)
        ui.print_success(f"Saved → {path}")

    logger.log("EMAIL_TRACKER", f"email={email}")
    ui.pause()
