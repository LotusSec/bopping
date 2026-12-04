"""
BOPPING — Discord OSINT
Public Discord invite, widget and snowflake lookups.
"""

from datetime import datetime, timezone

from core import http_client, logger, ui


DISCORD_EPOCH = 1420070400000


def parse_snowflake(snowflake: str) -> dict:
    value = int(snowflake)
    timestamp_ms = (value >> 22) + DISCORD_EPOCH
    internal_worker = (value & 0x3E0000) >> 17
    internal_process = (value & 0x1F000) >> 12
    increment = value & 0xFFF

    return {
        "snowflake": snowflake,
        "timestamp_ms": timestamp_ms,
        "created_at": datetime.fromtimestamp(timestamp_ms / 1000, timezone.utc).isoformat(),
        "worker_id": internal_worker,
        "process_id": internal_process,
        "increment": increment,
    }


def discord_snowflake() -> None:
    ui.section_title("Discord Snowflake ID")
    snowflake = ui.ask("Enter Discord Snowflake ID")
    if not snowflake or not snowflake.isdigit():
        ui.print_error("Invalid Snowflake: use a numeric Discord ID.")
        ui.pause()
        return

    try:
        data = parse_snowflake(snowflake)
    except (ValueError, OverflowError, OSError):
        ui.print_error("Could not decode this Snowflake ID.")
        ui.pause()
        return

    ui.print_result("Snowflake", data["snowflake"])
    ui.print_result("Created (UTC)", data["created_at"])
    ui.print_result("Timestamp (ms)", str(data["timestamp_ms"]))
    ui.print_result("Worker ID", str(data["worker_id"]))
    ui.print_result("Process ID", str(data["process_id"]))
    ui.print_result("Increment", str(data["increment"]))

    save = ui.ask("\nSave results? [y/N]").lower()
    if save == "y":
        ui.print_success(f"Saved → {logger.save_result('discord_snowflake', data)}")
    logger.log("DISCORD_SNOWFLAKE", f"id={snowflake}")
    ui.pause()


def discord_invite() -> None:
    ui.section_title("Discord Invite Lookup")
    value = ui.ask("Enter invite code or URL")
    if not value:
        ui.print_error("No invite provided.")
        ui.pause()
        return

    code = value.rstrip("/").split("/")[-1].split("?")[0]
    r = http_client.get(
        f"https://discord.com/api/v10/invites/{code}?with_counts=true&with_expiration=true"
    )
    if not r or r.status_code != 200:
        ui.print_error("Invite not found or lookup unavailable.")
        ui.pause()
        return

    data = r.json()
    guild = data.get("guild") or {}
    channel = data.get("channel") or {}
    inviter = data.get("inviter") or {}

    print()
    ui.print_result("Invite Code", code)
    ui.print_result("Guild Name", guild.get("name", "?"))
    ui.print_result("Guild ID", str(guild.get("id", "?")))
    ui.print_result("Description", guild.get("description") or "None")
    ui.print_result("Channel", channel.get("name", "?"))
    ui.print_result("Channel ID", str(channel.get("id", "?")))
    ui.print_result("Approx. Members", str(data.get("approximate_member_count", "?")))
    ui.print_result("Online Members", str(data.get("approximate_presence_count", "?")))
    ui.print_result("Expires", data.get("expires_at") or "Never")
    if inviter:
        ui.print_result("Inviter", f"{inviter.get('username', '?')} ({inviter.get('id', '?')})")

    save = ui.ask("\nSave results? [y/N]").lower()
    if save == "y":
        ui.print_success(f"Saved → {logger.save_result('discord_invite', data)}")
    logger.log("DISCORD_INVITE", f"code={code}")
    ui.pause()


def discord_widget() -> None:
    ui.section_title("Discord Widget Lookup")
    guild_id = ui.ask("Enter Discord guild/server ID")
    if not guild_id or not guild_id.isdigit():
        ui.print_error("Invalid guild/server ID.")
        ui.pause()
        return

    r = http_client.get(f"https://discord.com/api/v10/guilds/{guild_id}/widget.json")
    if not r or r.status_code != 200:
        ui.print_error("Widget unavailable. The server may have widgets disabled.")
        ui.pause()
        return

    data = r.json()
    print()
    ui.print_result("Guild Name", data.get("name", "?"))
    ui.print_result("Guild ID", str(data.get("id", guild_id)))
    ui.print_result("Invite", data.get("instant_invite") or "None")
    ui.print_result("Members Online", str(data.get("presence_count", "?")))

    members = data.get("members") or []
    if members:
        ui.print_info(f"Visible members: {len(members)}")
        for member in members[:20]:
            name = member.get("username") or member.get("nick") or "Unknown"
            ui.print_result("Member", name)

    save = ui.ask("\nSave results? [y/N]").lower()
    if save == "y":
        ui.print_success(f"Saved → {logger.save_result('discord_widget', data)}")
    logger.log("DISCORD_WIDGET", f"guild_id={guild_id}")
    ui.pause()


def discord_timestamp() -> None:
    ui.section_title("Discord ID Timestamp")
    snowflake = ui.ask("Enter Discord user, guild, channel or message ID")
    if not snowflake or not snowflake.isdigit():
        ui.print_error("Invalid Discord ID.")
        ui.pause()
        return

    try:
        data = parse_snowflake(snowflake)
    except (ValueError, OverflowError, OSError):
        ui.print_error("Could not extract timestamp.")
        ui.pause()
        return

    ui.print_result("Discord ID", snowflake)
    ui.print_result("Created (UTC)", data["created_at"])
    ui.print_result("Unix Timestamp", str(int(data["timestamp_ms"] / 1000)))
    ui.print_result("Unix Timestamp (ms)", str(data["timestamp_ms"]))

    logger.log("DISCORD_TIMESTAMP", f"id={snowflake}")
    ui.pause()
