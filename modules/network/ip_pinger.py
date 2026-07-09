"""
BOPPING — IP Pinger
Sends ICMP pings and measures round-trip time.
"""

import subprocess
import platform
from core import ui, logger


def _ping(host: str, count: int = 4) -> list[str]:
    param = "-n" if platform.system().lower() == "windows" else "-c"
    cmd = ["ping", param, str(count), host]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        return result.stdout.splitlines()
    except Exception as e:
        return [str(e)]


def run() -> None:
    ui.section_title("IP Pinger")
    host = ui.ask("Enter IP or hostname")
    if not host:
        ui.print_error("No host provided.")
        ui.pause()
        return

    count_raw = ui.ask("Number of pings [default: 4]")
    count = int(count_raw) if count_raw.isdigit() else 4

    ui.print_info(f"Pinging {host} ({count}x) ...")
    print()

    lines = _ping(host, count)
    for line in lines:
        if line.strip():
            print(f"  {line}")

    logger.log("IP_PINGER", f"host={host} count={count}")
    ui.pause()
