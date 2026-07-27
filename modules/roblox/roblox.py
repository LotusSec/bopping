"""
BOPPING — Roblox OSINT
roblox_user, roblox_place, roblox_friends, roblox_avatar
"""

from configs.config import (
    ROBLOX_USER_API, ROBLOX_GAMES_API, ROBLOX_AVATAR_API,
    ROBLOX_FRIENDS_API, ROBLOX_PLACE_API
)
from core import ui, http_client, logger


def _resolve_user_id(username: str) -> str | None:
    """Convert Roblox username to user ID via API."""
    r = http_client.post(
        "https://users.roblox.com/v1/usernames/users",
        {"usernames": [username], "excludeBannedUsers": False}
    )
    if r and r.status_code == 200:
        data = r.json().get("data", [])
        if data:
            return str(data[0].get("id"))
    return None


# ──────────────────────────────────────────────
#  ROBLOX USER INFO
# ──────────────────────────────────────────────

def roblox_user() -> None:
    ui.section_title("Roblox User Info")
    query = ui.ask("Enter Roblox username or user ID")
    if not query:
        ui.print_error("No input provided.")
        ui.pause()
        return

    user_id = query if query.isdigit() else _resolve_user_id(query)
    if not user_id:
        ui.print_error("Could not resolve username to ID.")
        ui.pause()
        return

    ui.print_info(f"Fetching data for user ID {user_id} ...")

    r = http_client.get(ROBLOX_USER_API.format(user_id))
    if not r or r.status_code != 200:
        ui.print_error("Failed to fetch user data.")
        ui.pause()
        return

    data = r.json()
    print()
    ui.print_result("User ID",          str(data.get("id", "?")))
    ui.print_result("Username",         data.get("name", "?"))
    ui.print_result("Display Name",     data.get("displayName", "?"))
    ui.print_result("Description",      (data.get("description") or "None")[:80])
    ui.print_result("Created",          data.get("created", "?"))
    ui.print_result("Banned",           "Yes" if data.get("isBanned") else "No")

    # Friends count
    fr = http_client.get(ROBLOX_FRIENDS_API.format(user_id))
    if fr and fr.status_code == 200:
        ui.print_result("Friends Count", str(fr.json().get("count", "?")))

    # Avatar
    av = http_client.get(ROBLOX_AVATAR_API.format(user_id))
    if av and av.status_code == 200:
        avatars = av.json().get("data", [])
        if avatars:
            ui.print_result("Avatar URL", avatars[0].get("imageUrl", "?"))

    logger.log("ROBLOX_USER", f"id={user_id}")
    ui.pause()


# ──────────────────────────────────────────────
#  ROBLOX PLACE INFO
# ──────────────────────────────────────────────

def roblox_place() -> None:
    ui.section_title("Roblox Place Info")
    place_id = ui.ask("Enter Roblox place ID")
    if not place_id or not place_id.isdigit():
        ui.print_error("Invalid place ID.")
        ui.pause()
        return

    r = http_client.get(ROBLOX_PLACE_API.format(place_id))
    if not r or r.status_code != 200:
        ui.print_error("Failed to fetch place data.")
        ui.pause()
        return

    data = r.json()
    if not data:
        ui.print_error("No data returned for this place ID.")
        ui.pause()
        return

    place = data[0] if isinstance(data, list) else data

    # visits/maxPlayers não vêm do endpoint de place details —
    # é preciso uma segunda chamada usando o universeId
    visits, max_players = "?", "?"
    universe_id = place.get("universeId")
    if universe_id:
        g = http_client.get(f"https://games.roblox.com/v1/games?universeIds={universe_id}")
        if g and g.status_code == 200:
            games_data = g.json().get("data", [])
            if games_data:
                visits = games_data[0].get("visits", "?")
                max_players = games_data[0].get("maxPlayers", "?")

    print()
    ui.print_result("Place ID",    str(place.get("placeId", "?")))
    ui.print_result("Name",        place.get("name", "?"))
    ui.print_result("Description", (place.get("description") or "None")[:80])
    ui.print_result("Universe ID", str(universe_id or "?"))
    ui.print_result("Visits",      str(visits))
    ui.print_result("Max Players", str(max_players))
    ui.print_result("URL",         place.get("url", "?"))
    ui.print_result("Builder",     place.get("builder", "?"))

    logger.log("ROBLOX_PLACE", f"place_id={place_id}")
    ui.pause()


# ──────────────────────────────────────────────
#  ROBLOX FRIENDS LOOKUP
# ──────────────────────────────────────────────
def _resolve_user_id(username: str):
    """Resolve a Roblox username to a user ID using the current API."""
    r = http_client.post(
        "https://users.roblox.com/v1/usernames/users",
        json={"usernames": [username], "excludeBannedUsers": False},
    )
    if not r or r.status_code != 200:
        return None
    data = r.json().get("data", [])
    if not data:
        return None
    return data[0].get("id")


def roblox_friends() -> None:
    ui.section_title("Roblox Friends Lookup")
    query = ui.ask("Enter Roblox username or user ID")
    if not query:
        ui.print_error("No input provided.")
        ui.pause()
        return

    user_id = query if query.isdigit() else _resolve_user_id(query)
    if not user_id:
        ui.print_error("Could not resolve user.")
        ui.pause()
        return

    r = http_client.get(f"https://friends.roblox.com/v1/users/{user_id}/friends")
    if not r or r.status_code != 200:
        ui.print_error("Failed to fetch friends list.")
        ui.pause()
        return

    friends = r.json().get("data", [])
    print()
    ui.print_info(f"Found {len(friends)} friend(s):")
    print()
    for f in friends[:25]:
        name = f.get("name", "?")
        fid = f.get("id", "?")
        print(f"  {ui.C.CYAN if hasattr(ui, 'C') else ''}{name} (ID: {fid})")
    if len(friends) > 25:
        ui.print_info(f"... and {len(friends) - 25} more.")

    logger.log("ROBLOX_FRIENDS", f"user_id={user_id} count={len(friends)}")
    ui.pause()


# ──────────────────────────────────────────────
#  ROBLOX FRIENDS LOOKUP
# ──────────────────────────────────────────────

def roblox_friends() -> None:
    ui.section_title("Roblox Friends Lookup")
    query = ui.ask("Enter Roblox username or user ID")
    if not query:
        ui.print_error("No input provided.")
        ui.pause()
        return

    user_id = query if query.isdigit() else _resolve_user_id(query)
    if not user_id:
        ui.print_error("Could not resolve user.")
        ui.pause()
        return

    r = http_client.get(f"https://friends.roblox.com/v1/users/{user_id}/friends")
    if not r or r.status_code != 200:
        ui.print_error("Failed to fetch friends list.")
        ui.pause()
        return

    friends = r.json().get("data", [])
    print()
    ui.print_info(f"Found {len(friends)} friend(s):")
    print()
    for f in friends[:25]:
        name = f.get("name", "?")
        fid  = f.get("id", "?")
        print(f"  {ui.C.CYAN if hasattr(ui, 'C') else ''}{name}{''} (ID: {fid})")

    if len(friends) > 25:
        ui.print_info(f"... and {len(friends) - 25} more.")

    logger.log("ROBLOX_FRIENDS", f"user_id={user_id} count={len(friends)}")
    ui.pause()


# ──────────────────────────────────────────────
#  ROBLOX AVATAR GRAB
# ──────────────────────────────────────────────

def roblox_avatar() -> None:
    ui.section_title("Roblox Avatar Grab")
    query = ui.ask("Enter Roblox username or user ID")
    if not query:
        ui.print_error("No input provided.")
        ui.pause()
        return

    user_id = query if query.isdigit() else _resolve_user_id(query)
    if not user_id:
        ui.print_error("Could not resolve user.")
        ui.pause()
        return

    r = http_client.get(ROBLOX_AVATAR_API.format(user_id))
    if not r or r.status_code != 200:
        ui.print_error("Failed to fetch avatar.")
        ui.pause()
        return

    avatars = r.json().get("data", [])
    if not avatars:
        ui.print_error("No avatar data found.")
        ui.pause()
        return

    url = avatars[0].get("imageUrl", "?")
    print()
    ui.print_result("Avatar URL", url)
    ui.print_info("Open the URL in a browser to view the avatar image.")

    logger.log("ROBLOX_AVATAR", f"user_id={user_id}")
    ui.pause()
