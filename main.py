#!/usr/bin/env python3
"""
██████   ██████  ██████  ██████  ██ ███    ██  ██████
██   ██ ██    ██ ██   ██ ██   ██ ██ ████   ██ ██
██████  ██    ██ ██████  ██████  ██ ██ ██  ██ ██   ███
██   ██ ██    ██ ██      ██      ██ ██  ██ ██ ██    ██
██████   ██████  ██      ██      ██ ██   ████  ██████

BOPPING — OSINT & Network Intelligence Panel
"""

import sys
import os

# ── Ensure project root is importable ──────────────────────────────────────
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core import ui
from core.ui import (
    print_banner, print_menu, print_footer,
    prompt, cprint, separator, clear
)
from core.logger import log
from configs.config import Color as C, VERSION, TOOL_NAME
from core.ui import OPTION_MAP


def _about() -> None:
    ui.section_title("About")
    ui.print_result("Tool",    TOOL_NAME)
    ui.print_result("Version", VERSION)
    ui.print_result("Stack",   "Python 3.11+ / TypeScript")
    ui.print_result("Modules", "26 active modules")
    ui.print_result("Purpose", "Educational OSINT & network recon")
    print()
    cprint("  Always obtain proper authorisation before testing any system.", C.YELLOW)
    ui.pause()


def _help() -> None:
    ui.section_title("Help")
    cprint("  Enter the two-digit option number shown in the menu.", C.WHITE)
    cprint("  Examples:", C.GRAY)
    cprint("    01  →  Username Tracker", C.WHITE)
    cprint("    07  →  SQL Vulnerability Scanner", C.WHITE)
    cprint("    00  →  Exit", C.WHITE)
    cprint("    99  →  About", C.WHITE)
    cprint("    ?   →  This help screen", C.WHITE)
    print()
    cprint("  Results can be saved to  data/  as JSON files.", C.GRAY)
    cprint("  All activity is logged to  logs/bopping.log.", C.GRAY)
    ui.pause()


def main() -> None:
    log("STARTUP", f"Bopping v{VERSION} launched")

    # ── Lazy import dispatcher (avoids circular import at module level) ──
    from modules.dispatcher import DISPATCH

    while True:
        print_banner()
        print_menu()
        print_footer()

        choice = prompt(TOOL_NAME, "~/main")

        if choice in ("00", "exit", "quit", "q"):
            clear()
            cprint(f"\n  {C.RED}Goodbye.{C.RESET}\n", C.RESET)
            log("SHUTDOWN", "User exited")
            sys.exit(0)

        if choice in ("99", "about"):
            _about()
            continue

        if choice in ("?", "help"):
            _help()
            continue

        if choice.lower() in ("a", "left", "<-", "l"):
            ui.navigate_menu(-1)
            continue

        if choice.lower() in ("d", "right", "->", "r"):
            ui.navigate_menu(1)
            continue

        # ── Numeric option lookup ──────────────────────────────────────
        padded = choice.zfill(2)
        module_key = OPTION_MAP.get(padded)

        if module_key and module_key in DISPATCH:
            try:
                DISPATCH[module_key]()
            except KeyboardInterrupt:
                print()
                ui.print_info("Interrupted — returning to menu.")
            except Exception as exc:
                ui.print_error(f"Module error: {exc}")
                log("ERROR", str(exc))
                ui.pause()
        else:
            ui.print_error(f"Unknown option: '{choice}'. Type ? for help.")
            import time; time.sleep(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        clear()
        print(f"\n{C.RED}  Interrupted.{C.RESET}\n")
        sys.exit(0)
