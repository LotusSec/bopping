"""
BOPPING — Discord Webhook Tools
webhook_info, webhook_spammer, webhook_delete, webhook_generator
"""

import re
import uuid
import time
from configs.config import DISCORD_WEBHOOK_REGEX
from core import ui, http_client, logger


def _validate_webhook(url: str) -> bool:
    return bool(re.match(DISCORD_WEBHOOK_REGEX, url))


# ──────────────────────────────────────────────
#  WEBHOOK INFO
# ──────────────────────────────────────────────

def webhook_info() -> None:
    ui.section_title("Webhook Info")
    url = ui.ask("Enter Discord webhook URL")
    if not url or not _validate_webhook(url):
        ui.print_error("Invalid Discord webhook URL.")
        ui.pause()
        return

    r = http_client.get(url)
    if not r or r.status_code != 200:
        ui.print_error(f"Webhook returned status {r.status_code if r else 'N/A'}")
        ui.pause()
        return

    data = r.json()
    print()
    ui.print_result("Webhook ID",   data.get("id", "?"))
    ui.print_result("Name",         data.get("name", "?"))
    ui.print_result("Channel ID",   data.get("channel_id", "?"))
    ui.print_result("Guild ID",     data.get("guild_id", "?"))
    ui.print_result("Type",         str(data.get("type", "?")))
    avatar = data.get("avatar")
    if avatar:
        wid = data.get("id", "")
        ui.print_result("Avatar URL", f"https://cdn.discordapp.com/avatars/{wid}/{avatar}.png")

    logger.log("WEBHOOK_INFO", f"id={data.get('id')}")
    ui.pause()


# ──────────────────────────────────────────────
#  WEBHOOK SPAMMER
# ──────────────────────────────────────────────

def webhook_spammer() -> None:
    ui.section_title("Webhook Spammer")
    ui.print_info("⚠  Spamming webhooks may violate Discord ToS. Use only on your own webhooks.")
    url = ui.ask("Enter Discord webhook URL")
    if not url or not _validate_webhook(url):
        ui.print_error("Invalid webhook URL.")
        ui.pause()
        return

    message = ui.ask("Message content")
    count_raw = ui.ask("How many times? [default: 5]")
    count = int(count_raw) if count_raw.isdigit() else 5
    delay_raw = ui.ask("Delay between messages in seconds? [default: 1]")
    delay = float(delay_raw) if delay_raw.replace(".", "").isdigit() else 1.0

    ui.print_info(f"Sending {count} message(s) ...")

    for i in range(count):
        r = http_client.post(url, {"content": message})
        if r and r.status_code in (200, 204):
            ui.print_success(f"[{i+1}/{count}] Sent")
        else:
            ui.print_error(f"[{i+1}/{count}] Failed (status {r.status_code if r else 'N/A'})")
        if i < count - 1:
            time.sleep(delay)

    logger.log("WEBHOOK_SPAMMER", f"count={count}")
    ui.pause()


# ──────────────────────────────────────────────
#  WEBHOOK DELETE
# ──────────────────────────────────────────────

def webhook_delete() -> None:
    ui.section_title("Webhook Delete")
    url = ui.ask("Enter Discord webhook URL to delete")
    if not url or not _validate_webhook(url):
        ui.print_error("Invalid webhook URL.")
        ui.pause()
        return

    confirm = ui.ask(f"Confirm deletion of {url}? [y/N]").lower()
    if confirm != "y":
        ui.print_info("Cancelled.")
        ui.pause()
        return

    import requests as _req
    try:
        r = _req.delete(url, timeout=10)
        if r.status_code == 204:
            ui.print_success("Webhook deleted successfully.")
        else:
            ui.print_error(f"Deletion failed (status {r.status_code}).")
    except Exception as e:
        ui.print_error(str(e))

    logger.log("WEBHOOK_DELETE", f"url={url}")
    ui.pause()


# ──────────────────────────────────────────────
#  WEBHOOK GENERATOR  (fake / placeholder)
# ──────────────────────────────────────────────

def webhook_generator() -> None:
    ui.section_title("Webhook Generator")
    ui.print_info("Generates a realistic-looking webhook URL structure (non-functional).")
    print()

    wh_id    = str(random.randint(10**17, 10**18 - 1))
    wh_token = uuid.uuid4().hex + uuid.uuid4().hex
    fake_url = f"https://discord.com/api/webhooks/{wh_id}/{wh_token}"

    ui.print_result("Generated URL", fake_url)
    ui.print_info("This URL is NOT real — use it as a template or for testing parsers.")

    logger.log("WEBHOOK_GENERATOR", "fake url generated")
    ui.pause()


import random  # noqa: E402 — imported here to avoid top-level side effects
