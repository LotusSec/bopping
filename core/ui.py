"""
BOPPING — Banner & UI Core
Handles all terminal rendering: banner, menus, spinners, prompts
"""

import os
import shutil
import sys
import threading
import time

from configs.config import GITHUB, TOOL_NAME, VERSION
from configs.config import Color as C

# ──────────────────────────────────────────────
#  HELPERS
# ──────────────────────────────────────────────


def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def terminal_width() -> int:
    return shutil.get_terminal_size((80, 24)).columns


def center(text: str, width: int | None = None) -> str:
    w = width or terminal_width()
    # Strip ANSI for length calc
    import re

    clean = re.sub(r"\033\[[0-9;]*m", "", text)
    pad = max((w - len(clean)) // 2, 0)
    return " " * pad + text


def cprint(text: str, color: str = C.WHITE, bold: bool = False) -> None:
    b = C.BOLD if bold else ""
    print(f"{b}{color}{text}{C.RESET}")


def separator(char: str = "─", color: str = C.DARK_RED) -> None:
    w = min(terminal_width(), 100)
    print(f"{color}{'─' * w}{C.RESET}")


# ──────────────────────────────────────────────
#  SPINNER
# ──────────────────────────────────────────────


class Spinner:
    FRAMES = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]

    def __init__(self, message: str = "Loading"):
        self.message = message
        self._stop = threading.Event()
        self._thread = threading.Thread(target=self._spin, daemon=True)

    def _spin(self) -> None:
        i = 0
        while not self._stop.is_set():
            frame = self.FRAMES[i % len(self.FRAMES)]
            sys.stdout.write(
                f"\r{C.RED}{frame}{C.RESET} {C.WHITE}{self.message}...{C.RESET}"
            )
            sys.stdout.flush()
            time.sleep(0.08)
            i += 1

    def __enter__(self):
        self._thread.start()
        return self

    def __exit__(self, *_):
        self._stop.set()
        self._thread.join()
        sys.stdout.write("\r" + " " * (len(self.message) + 10) + "\r")
        sys.stdout.flush()


# ──────────────────────────────────────────────
#  BANNER
# ──────────────────────────────────────────────

BANNER = r"""
  ██████   ██████  ██████  ██████  ██ ███    ██  ██████
  ██   ██ ██    ██ ██   ██ ██   ██ ██ ████   ██ ██
  ██████  ██    ██ ██████  ██████  ██ ██ ██  ██ ██   ███
  ██   ██ ██    ██ ██      ██      ██ ██  ██ ██ ██    ██
  ██████   ██████  ██      ██      ██ ██   ████  ██████
"""


def print_banner() -> None:
    clear()
    w = terminal_width()
    for line in BANNER.strip("\n").splitlines():
        print(center(f"{C.RED}{C.BOLD}{line}{C.RESET}", w))

    print()
    print(center(f"{C.GRAY}v{VERSION}  •  {GITHUB}{C.RESET}", w))
    print(center(f"{C.DARK_RED}OSINT & Network Intelligence Panel{C.RESET}", w))
    print()
    separator()


# ──────────────────────────────────────────────
#  MENU RENDERER
# ──────────────────────────────────────────────

MENU: dict[str, list[tuple[str, str]]] = {
    "OSINT": [
        ("01", "Username Tracker"),
        ("02", "Email Tracker"),
        ("03", "Number Info"),
        ("04", "IP Lookup"),
        ("05", "Dox Assistant"),
        ("06", "Social Deep Scan"),
    ],
    "NETWORK SCANNING": [
        ("07", "SQL Vulnerability Scanner"),
        ("08", "XSS Scanner"),
        ("09", "Website Info Scanner"),
        ("10", "IP Port Scanner"),
        ("11", "IP Pinger"),
        ("12", "DNS Lookup"),
    ],
    "UTILITIES": [
        ("13", "Dark Web Links"),
        ("14", "Password Encrypted"),
        ("15", "Password Decrypted"),
        ("16", "IP Generator"),
        ("17", "Hash Generator"),
        ("18", "Whois Lookup"),
    ],
    "DISCORD WEBHOOK": [
        ("19", "Webhook Info"),
        ("20", "Webhook Spammer"),
        ("21", "Webhook Delete"),
        ("22", "Webhook Generator"),
    ],
    "ROBLOX OSINT": [
        ("23", "Roblox User Info"),
        ("24", "Roblox Place Info"),
        ("25", "Roblox Friends Lookup"),
        ("26", "Roblox Avatar Grab"),
    ],
    "DISCORD OSINT": [
        ("27", "Discord Snowflake ID"),
        ("28", "Discord Invite Lookup"),
        ("29", "Discord Widget Lookup"),
        ("30", "Discord ID Timestamp"),
    ],
    "TIKTOK OSINT": [
        ("31", "TikTok Profile Lookup"),
        ("32", "TikTok Video Lookup"),
    ],
    "TWITTER/X OSINT": [
        ("33", "X Profile Lookup"),
        ("34", "Tweet Lookup"),
    ],
    "PHONE OSINT": [
        ("35", "Phone Details"),
        ("36", "Phone Public Search"),
        ("37", "Phone Validation API"),
    ],
}

# Maps option number string → module function key
OPTION_MAP: dict[str, str] = {
    "01": "username_tracker",
    "02": "email_tracker",
    "03": "number_info",
    "04": "ip_lookup",
    "05": "dox_assistant",
    "06": "social_deep_scan",
    "07": "sql_scanner",
    "08": "xss_scanner",
    "09": "website_info",
    "10": "port_scanner",
    "11": "ip_pinger",
    "12": "dns_lookup",
    "13": "darkweb_links",
    "14": "password_encrypt",
    "15": "password_decrypt",
    "16": "ip_generator",
    "17": "hash_generator",
    "18": "whois_lookup",
    "19": "webhook_info",
    "20": "webhook_spammer",
    "21": "webhook_delete",
    "22": "webhook_generator",
    "23": "roblox_user",
    "24": "roblox_place",
    "25": "roblox_friends",
    "26": "roblox_avatar",
    "27": "discord_snowflake",
    "28": "discord_invite",
    "29": "discord_widget",
    "30": "discord_timestamp",
    "31": "tiktok_profile",
    "32": "tiktok_video",
    "33": "twitter_profile",
    "34": "tweet_lookup",
    "35": "phone_details",
    "36": "phone_public_search",
    "37": "phone_validation_api",
}

_CATEGORY_COLORS = {
    "OSINT": C.RED,
    "NETWORK SCANNING": C.CYAN,
    "UTILITIES": C.MAGENTA,
    "DISCORD WEBHOOK": C.YELLOW,
    "ROBLOX OSINT": C.GREEN,
    "DISCORD OSINT": C.CYAN,
    "TIKTOK OSINT": C.MAGENTA,
    "TWITTER/X OSINT": C.CYAN,
    "PHONE OSINT": C.GREEN,
}

MENU_PAGE = 0


def navigate_menu(direction: int) -> None:
    """Move the menu sideways by one page."""
    global MENU_PAGE
    total_pages = max(1, (len(MENU) + 2) // 3)
    MENU_PAGE = (MENU_PAGE + direction) % total_pages


def print_menu() -> None:
    """Render a sideways-paginated, multi-column category menu."""
    categories = list(MENU.items())
    col_width = 32
    cols = 3
    total_pages = max(1, (len(categories) + cols - 1) // cols)
    global MENU_PAGE
    MENU_PAGE %= total_pages

    start = MENU_PAGE * cols
    row = categories[start:start + cols]

    header_line = ""
    for cat, _ in row:
        color = _CATEGORY_COLORS.get(cat, C.WHITE)
        label = f"  {color}{C.BOLD}┌─ {cat}{C.RESET}"
        import re

        clean = re.sub(r"\033\[[0-9;]*m", "", label)
        header_line += label + " " * max(col_width - len(clean), 2)
    print(header_line)

    max_items = max(len(items) for _, items in row)
    for i in range(max_items):
        item_line = ""
        for cat, items in row:
            color = _CATEGORY_COLORS.get(cat, C.WHITE)
            if i < len(items):
                num, label = items[i]
                entry = f"  {C.GRAY}│{C.RESET}  {color}[{num}]{C.RESET} {C.WHITE}{label}{C.RESET}"
            else:
                entry = ""
            import re

            clean = re.sub(r"\033\[[0-9;]*m", "", entry)
            item_line += entry + " " * max(col_width - len(clean), 2)
        print(item_line)
    print()


def print_footer() -> None:
    total_pages = max(1, (len(MENU) + 2) // 3)
    separator()
    print(
        f"  {C.GRAY}[00]{C.RESET} {C.WHITE}Exit{C.RESET}"
        f"   {C.GRAY}[99]{C.RESET} {C.WHITE}About{C.RESET}"
        f"   {C.GRAY}[?]{C.RESET}  {C.WHITE}Help{C.RESET}"
        f"   {C.GRAY}[A/D]{C.RESET} {C.WHITE}Sections ← →{C.RESET}"
        f"   {C.DARK_RED}Page {MENU_PAGE + 1}/{total_pages}{C.RESET}"
    )
    print()


# ──────────────────────────────────────────────
#  INPUT PROMPT
# ──────────────────────────────────────────────


def prompt(label: str = "bopping", sub: str = "~") -> str:
    try:
        return input(
            f"\n{C.DARK_RED}┌──({C.RED}{label}{C.DARK_RED})-[{C.WHITE}{sub}{C.DARK_RED}]\n└─{C.RED}${C.RESET} "
        ).strip()
    except (KeyboardInterrupt, EOFError):
        print()
        return "00"


def ask(question: str) -> str:
    try:
        return input(f"  {C.RED}>{C.RESET} {C.WHITE}{question}{C.RESET} ").strip()
    except (KeyboardInterrupt, EOFError):
        return ""


# ──────────────────────────────────────────────
#  RESULT PRINTERS
# ──────────────────────────────────────────────


def print_result(key: str, value: str, found: bool = True) -> None:
    icon = f"{C.GREEN}✔{C.RESET}" if found else f"{C.DARK_RED}✘{C.RESET}"
    print(f"  {icon}  {C.GRAY}{key:<22}{C.RESET}  {C.WHITE}{value}{C.RESET}")


def print_found(label: str, url: str) -> None:
    print(
        f"  {C.GREEN}[+]{C.RESET} {C.WHITE}{label:<20}{C.RESET}  {C.CYAN}{url}{C.RESET}"
    )


def print_not_found(label: str) -> None:
    print(f"  {C.DARK_RED}[-]{C.RESET} {C.GRAY}{label}{C.RESET}")


def print_error(msg: str) -> None:
    print(f"  {C.RED}[ERR]{C.RESET} {C.WHITE}{msg}{C.RESET}")


def print_info(msg: str) -> None:
    print(f"  {C.CYAN}[*]{C.RESET} {C.WHITE}{msg}{C.RESET}")


def print_success(msg: str) -> None:
    print(f"  {C.GREEN}[✔]{C.RESET} {C.WHITE}{msg}{C.RESET}")


def section_title(title: str) -> None:
    print()
    print(f"  {C.RED}{C.BOLD}━━ {title.upper()} ━━{C.RESET}")
    print()


def pause() -> None:
    input(f"\n  {C.GRAY}Press ENTER to return to menu...{C.RESET}")
