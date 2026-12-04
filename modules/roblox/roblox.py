"""
BOPPING — Roblox OSINT
roblox_user, roblox_place, roblox_friends, roblox_avatar
"""

import re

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

def _extract_place_id(raw: str) -> str | None:
    """Extract a place ID from a raw ID string or a full roblox.com URL.

    Aceita:
      - ID puro:                  920587237
      - Link padrão:              https://www.roblox.com/games/920587237/Adopt-Me
      - Link com locale:          https://www.roblox.com/pt/games/920587237/Adopt-Me
      - Link mobile/sem protocolo: roblox.com/games/920587237
    """
    if not raw:
        return None
    raw = raw.strip()

    if raw.isdigit():
        return raw

    match = re.search(r"/games/(\d+)", raw)
    if match:
        return match.group(1)

    # fallback: qualquer sequência de dígitos longa na string
    match = re.search(r"(\d{5,})", raw)
    if match:
        return match.group(1)

    return None


def _fetch_universe_stats(universe_id) -> tuple:
    """Busca visits e maxPlayers a partir do universeId.
    Retorna (visits, max_players) como strings, ou ('?', '?')."""
    if not universe_id:
        return "?", "?"
    g = http_client.get(ROBLOX_GAMES_API.format(universe_id))
    if not g or g.status_code != 200:
        return "?", "?"
    games_data = g.json().get("data", [])
    if not games_data:
        return "?", "?"
    entry = games_data[0]
    return str(entry.get("visits", "?")), str(entry.get("maxPlayers", "?"))


def roblox_place() -> None:
    ui.section_title("Roblox Place Info")
    raw = ui.ask("Enter Roblox place ID or place link")
    place_id = _extract_place_id(raw)
    if not place_id:
        ui.print_error("Invalid place ID or link.")
        ui.pause()
        return

    r = http_client.get(ROBLOX_PLACE_API.format(place_id))
    if not r or r.status_code != 200:
        ui.print_error("Failed to fetch place data.")
        if r is not None:
            ui.print_error(f"status={r.status_code}")
        else:
            ui.print_error("Request returned None (network/http_client).")
        ui.pause()
        return

    try:
        data = r.json()
    except ValueError:
        ui.print_error("Invalid JSON response from Roblox.")
        ui.pause()
        return

    # O endpoint multiget-place-details retorna uma LISTA.
    # Lista vazia = place privado, deletado ou ID inválido.
    if isinstance(data, list):
        if not data:
            ui.print_error("No data returned for this place ID "
                           "(private, deleted, or invalid).")
            ui.pause()
            return
        place = data[0]
    elif isinstance(data, dict):
        place = data
    else:
        ui.print_error("Unexpected response format.")
        ui.pause()
        return

    universe_id = place.get("universeId")
    visits, max_players = _fetch_universe_stats(universe_id)

    print()
    ui.print_result("Place ID",    str(place.get("placeId", place_id)))
    ui.print_result("Name",        place.get("name", "?"))
    ui.print_result("Description", (place.get("description") or "None")[:80])
    ui.print_result("Universe ID", str(universe_id or "?"))
    ui.print_result("Visits",      str(visits))
    ui.print_result("Max Players", str(max_players))
    ui.print_result("URL",         place.get("url", f"https://www.roblox.com/games/{place_id}"))
    ui.print_result("Builder",     place.get("builder", "?"))

    logger.log("ROBLOX_PLACE", f"place_id={place_id}")
    ui.pause()


# ──────────────────────────────────────────────
#  ROBLOX FRIENDS LOOKUP
# ──────────────────────────────────────────────

"""
BOPPING — Roblox OSINT
roblox_user, roblox_place, roblox_friends, roblox_avatar
"""

import re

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

def _extract_place_id(raw: str) -> str | None:
    """Extract a place ID from a raw ID string or a full roblox.com URL.

    Aceita:
      - ID puro:                 920587237
      - Link padrão:              https://www.roblox.com/games/920587237/Adopt-Me
      - Link com locale:          https://www.roblox.com/pt/games/920587237/Adopt-Me
      - Link mobile/sem protocolo: roblox.com/games/920587237
    """
    if not raw:
        return None
    raw = raw.strip()

    if raw.isdigit():
        return raw

    match = re.search(r"/games/(\d+)", raw)
    if match:
        return match.group(1)

    # fallback: qualquer sequência de dígitos longa na string
    match = re.search(r"(\d{5,})", raw)
    if match:
        return match.group(1)

    return None


def roblox_place() -> None:
    ui.section_title("Roblox Place Info")
    raw = ui.ask("Enter Roblox place ID or place link")
    place_id = _extract_place_id(raw)
    if not place_id:
        ui.print_error("Invalid place ID or link.")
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
    ui.print_result("Place ID",    str(place.get("placeId", place_id)))
    ui.print_result("Name",        place.get("name", "?"))
    ui.print_result("Description", (place.get("description") or "None")[:80])
    ui.print_result("Universe ID", str(universe_id or "?"))
    ui.print_result("Visits",      str(visits))
    ui.print_result("Max Players", str(max_players))
    ui.print_result("URL",         place.get("url", f"https://www.roblox.com/games/{place_id}"))
    ui.print_result("Builder",     place.get("builder", "?"))

    logger.log("ROBLOX_PLACE", f"place_id={place_id}")
    ui.pause()


# ──────────────────────────────────────────────
#  ROBLOX FRIENDS LOOKUP
# ──────────────────────────────────────────────

def _fetch_avatars_bulk(user_ids: list) -> dict:
    """Fetch avatar thumbnail URLs for multiple user IDs in batches of 100."""
    avatars = {}
    for i in range(0, len(user_ids), 100):
        chunk = user_ids[i:i + 100]
        ids_param = ",".join(str(uid) for uid in chunk)
        r = http_client.get(
            f"https://thumbnails.roblox.com/v1/users/avatar"
            f"?userIds={ids_param}&size=420x420&format=Png&isCircular=false"
        )
        if r and r.status_code == 200:
            for entry in r.json().get("data", []):
                avatars[entry.get("targetId")] = entry.get("imageUrl", "?")
    return avatars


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

    shown = friends[:25]
    avatars = _fetch_avatars_bulk([f.get("id") for f in shown]) if shown else {}

    for f in shown:
        name = f.get("name", "?")
        fid  = f.get("id", "?")
        avatar_url = avatars.get(fid, "?")
        ui.print_result(name, f"ID: {fid}")
        ui.print_result("  Avatar", avatar_url)
        print()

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
