"""
BOPPING — IP Port Scanner
Scans common ports on a target host concurrently.
"""

import socket
import concurrent.futures
from configs.config import COMMON_PORTS, MAX_THREADS
from core import ui, logger


def _scan_port(host: str, port: int, timeout: float = 1.0) -> tuple[int, bool, str]:
    try:
        with socket.create_connection((host, port), timeout=timeout) as _:
            try:
                svc = socket.getservbyport(port)
            except Exception:
                svc = "unknown"
            return port, True, svc
    except Exception:
        return port, False, ""


def run() -> None:
    ui.section_title("IP Port Scanner")
    target = ui.ask("Enter IP or hostname")
    if not target:
        ui.print_error("No target provided.")
        ui.pause()
        return

    custom = ui.ask("Custom port range? (e.g. 1-1024, leave blank for common ports)")
    ports_to_scan: list[int]

    if custom:
        try:
            parts = custom.split("-")
            start, end = int(parts[0]), int(parts[1])
            ports_to_scan = list(range(start, end + 1))
        except Exception:
            ui.print_error("Invalid range — using common ports.")
            ports_to_scan = COMMON_PORTS
    else:
        ports_to_scan = COMMON_PORTS

    ui.print_info(f"Scanning {len(ports_to_scan)} ports on {target} ...")
    print()

    open_ports: list[dict] = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as pool:
        futures = {pool.submit(_scan_port, target, p): p for p in ports_to_scan}
        for future in concurrent.futures.as_completed(futures):
            port, is_open, svc = future.result()
            if is_open:
                ui.print_found(f"Port {port}/{svc}", f"{target}:{port}")
                open_ports.append({"port": port, "service": svc})

    print()
    if open_ports:
        ui.print_info(f"{len(open_ports)} open port(s) found.")
        save = ui.ask("Save results? [y/N]").lower()
        if save == "y":
            path = logger.save_result("port_scan", {"target": target, "open_ports": open_ports})
            ui.print_success(f"Saved → {path}")
    else:
        ui.print_success("No open ports found.")

    logger.log("PORT_SCANNER", f"target={target} open={len(open_ports)}")
    ui.pause()
