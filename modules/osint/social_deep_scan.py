"""
BOPPING — Social Deep Scan
Combines username + email + IP in one sweep for a comprehensive profile.
"""

from modules.osint import username_tracker, email_tracker, ip_lookup
from core import ui


def run() -> None:
    ui.section_title("Social Deep Scan")
    ui.print_info("This module chains Username → Email → IP in sequence.")
    confirm = ui.ask("Continue? [y/N]").lower()
    if confirm != "y":
        return

    username_tracker.run()
    email_tracker.run()
    ip_lookup.run()
