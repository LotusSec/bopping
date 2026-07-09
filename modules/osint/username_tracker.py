"""
BOPPING — Username Tracker
Probes 40+ platforms concurrently and reports where the username exists.
"""

import concurrent.futures
from configs.config import USERNAME_SITES, MAX_THREADS
from core import ui, http_client, logger


def run() -> None:
    ui.section_title("Username Tracker")
    username = ui.ask("Enter username to hunt")
    if not username:
        ui.print_error("No username provided.")
        ui.pause()
        return

    ui.print_info(f"Scanning {len(USERNAME_SITES)} platforms for  '{username}'  ...")
    print()

    found_list: list[dict] = []
    not_found:  list[str]  = []

    def _check(name: str, url_template: str):
        url = url_template.format(username)
        exists = http_client.status_exists(url)
        return name, url, exists

    with concurrent.futures.ThreadPoolExecutor(max_workers=MAX_THREADS) as pool:
        futures = {
            pool.submit(_check, name, tpl): name
            for name, tpl in USERNAME_SITES.items()
        }
        for future in concurrent.futures.as_completed(futures):
            name, url, exists = future.result()
            if exists:
                ui.print_found(name, url)
                found_list.append({"platform": name, "url": url})
            else:
                not_found.append(name)

    print()
    ui.print_info(f"Found on {len(found_list)} / {len(USERNAME_SITES)} platforms.")

    if found_list:
        save = ui.ask("Save results to file? [y/N]").lower()
        if save == "y":
            path = logger.save_result("username_tracker", {"username": username, "found": found_list})
            ui.print_success(f"Saved → {path}")

    logger.log("USERNAME_TRACKER", f"user={username} found={len(found_list)}")
    ui.pause()
