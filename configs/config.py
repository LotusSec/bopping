"""
BOPPING - Configuration File
All settings, endpoints, and site lists used across modules
"""

# ──────────────────────────────────────────────
#  GENERAL
# ──────────────────────────────────────────────
VERSION = "1.0.0"
TOOL_NAME = "BOPPING"
AUTHOR = "Kerch"
GITHUB = "github.com/custodio-osint/bopping"

TIMEOUT = 10  # seconds for HTTP requests
MAX_THREADS = 20  # parallel workers


# ──────────────────────────────────────────────
#  COLORS  (ANSI escape codes)
# ──────────────────────────────────────────────
class Color:
    RED = "\033[91m"
    DARK_RED = "\033[31m"
    WHITE = "\033[97m"
    GRAY = "\033[90m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    MAGENTA = "\033[95m"
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"


# ──────────────────────────────────────────────
#  USERNAME TRACKER  — sites to probe
# ──────────────────────────────────────────────
USERNAME_SITES: dict[str, str] = {
    "GitHub": "https://github.com/{}",
    "Twitter/X": "https://twitter.com/{}",
    "Instagram": "https://www.instagram.com/{}",
    "TikTok": "https://www.tiktok.com/@{}",
    "Reddit": "https://www.reddit.com/user/{}",
    "Pinterest": "https://www.pinterest.com/{}/",
    "Twitch": "https://www.twitch.tv/{}",
    "YouTube": "https://www.youtube.com/@{}",
    "LinkedIn": "https://www.linkedin.com/in/{}",
    "Telegram": "https://t.me/{}",
    "Steam": "https://steamcommunity.com/id/{}",
    "Spotify": "https://open.spotify.com/user/{}",
    "Snapchat": "https://www.snapchat.com/add/{}",
    "Tumblr": "https://{}.tumblr.com",
    "DeviantArt": "https://www.deviantart.com/{}",
    "Flickr": "https://www.flickr.com/people/{}",
    "GitLab": "https://gitlab.com/{}",
    "Bitbucket": "https://bitbucket.org/{}",
    "Pastebin": "https://pastebin.com/u/{}",
    "HackerNews": "https://news.ycombinator.com/user?id={}",
    "ProductHunt": "https://www.producthunt.com/@{}",
    "Replit": "https://replit.com/@{}",
    "Codecademy": "https://www.codecademy.com/profiles/{}",
    "Keybase": "https://keybase.io/{}",
    "Cashapp": "https://cash.app/${}",
    "VK": "https://vk.com/{}",
    "Behance": "https://www.behance.net/{}",
    "Dribbble": "https://dribbble.com/{}",
    "Medium": "https://medium.com/@{}",
    "Substack": "https://{}.substack.com",
    "SoundCloud": "https://soundcloud.com/{}",
    "Bandcamp": "https://{}.bandcamp.com",
    "Mixcloud": "https://www.mixcloud.com/{}/",
    "Last.fm": "https://www.last.fm/user/{}",
    "Chess.com": "https://www.chess.com/member/{}",
    "Roblox": "https://www.roblox.com/user.aspx?username={}",
    "Minecraft": "https://namemc.com/profile/{}",
    "DockerHub": "https://hub.docker.com/u/{}",
    "NPM": "https://www.npmjs.com/~{}",
    "PyPI": "https://pypi.org/user/{}/",
}

# ──────────────────────────────────────────────
#  EMAIL TRACKER  — breach & lookup APIs
# ──────────────────────────────────────────────
EMAIL_APIS: dict[str, str] = {
    "HaveIBeenPwned": "https://haveibeenpwned.com/api/v3/breachedaccount/{}",
    "HunterIO": "https://api.hunter.io/v2/email-verifier?email={}&api_key=YOUR_KEY",
    "EmailRep": "https://emailrep.io/{}",
}

# Extra headers needed by some email APIs
EMAIL_HEADERS: dict[str, dict] = {
    "HaveIBeenPwned": {"hibp-api-key": "YOUR_HIBP_KEY", "user-agent": "Bopping-OSINT"},
}

# ──────────────────────────────────────────────
#  IP / GEO  — lookup providers
# ──────────────────────────────────────────────
IP_APIS: list[str] = [
    "http://ip-api.com/json/{}?fields=66846719",
    "https://ipinfo.io/{}/json",
    "https://ipwho.is/{}",
]

# ──────────────────────────────────────────────
#  PHONE  — number lookup
# ──────────────────────────────────────────────
PHONE_API = "https://phonevalidation.abstractapi.com/v1/?api_key=YOUR_KEY&phone={}"

# ──────────────────────────────────────────────
#  NETWORK SCANNING
# ──────────────────────────────────────────────
COMMON_PORTS: list[int] = [
    21,
    22,
    23,
    25,
    53,
    80,
    110,
    119,
    123,
    143,
    161,
    194,
    443,
    445,
    500,
    993,
    995,
    1723,
    3306,
    3389,
    5900,
    8080,
    8443,
    8888,
    27017,
]

SQL_PAYLOADS: list[str] = [
    "'",
    "''",
    "`",
    "``",
    ",",
    '"',
    '""',
    "/",
    "//",
    "\\",
    "//\\//",
    "//*",
    "*/*",
    "' OR '1'='1",
    "' OR 1=1--",
    '" OR ""="',
    "1' ORDER BY 1--",
    "1' ORDER BY 2--",
    "1' ORDER BY 3--",
    "1' UNION SELECT null--",
    "1' UNION SELECT null,null--",
    "admin'--",
    "' OR 'x'='x",
    "'; DROP TABLE users--",
]

XSS_PAYLOADS: list[str] = [
    "<script>alert(1)</script>",
    "<img src=x onerror=alert(1)>",
    "javascript:alert(1)",
    "'><script>alert(1)</script>",
    "<svg onload=alert(1)>",
]

# ──────────────────────────────────────────────
#  ROBLOX  — endpoints
# ──────────────────────────────────────────────
ROBLOX_USER_API = "https://users.roblox.com/v1/users/{}"
ROBLOX_GAMES_API = "https://games.roblox.com/v1/games?universeIds={}"
ROBLOX_AVATAR_API = (
    "https://thumbnails.roblox.com/v1/users/avatar?userIds={}&size=420x420&format=Png"
)
ROBLOX_FRIENDS_API = "https://friends.roblox.com/v1/users/{}/friends/count"
ROBLOX_PLACE_API = (
    "https://games.roblox.com/v1/games/multiget-place-details?placeIds={}"
)

# ──────────────────────────────────────────────
#  DISCORD WEBHOOK
# ──────────────────────────────────────────────
DISCORD_WEBHOOK_REGEX = (
    r"https://discord(app)?\.com/api/webhooks/[0-9]+/[A-Za-z0-9\-_]+"
)

# ──────────────────────────────────────────────
#  DARK WEB  — onion link categories
# ──────────────────────────────────────────────
DARKWEB_LINKS: dict[str, list[dict]] = {
    "Search Engines": [
        {
            "name": "DuckDuckGo Onion",
            "url": "https://duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion",
        },
        {
            "name": "Ahmia",
            "url": "http://juhanurmihxlp77nkq76byazcldy2hlmovfu2epvl5ankdibsot4csyd.onion",
        },
        {
            "name": "Torch",
            "url": "http://xmh57jrknzkhv6y3ls3ubitzfqnkrwxhopf5aygthi7d6rplyvk3noyd.onion",
        },
        {
            "name": "Haystack",
            "url": "http://haystakvxad7wbk5.onion",
        },
        {
            "name": "Not Evil",
            "url": "http://hss3uro2hsxfogfq.onion",
        },
    ],
    "Privacy Tools": [
        {
            "name": "ProtonMail Onion",
            "url": "https://protonmailrmez3lotccipshtkleegetolb73fuirgj7r4o4vfu7ozyd.onion",
        },
        {
            "name": "Tor Project",
            "url": "http://2gzyxa5ihm7nsggfxnu52rck2vv4rvmdlkiu3zzui5du4xyclen53wid.onion",
        },
    ],
    "News & Media": [
        {
            "name": "BBC Onion",
            "url": "https://www.bbcnewsd73hkzno2ini43t4gblxvycyac5aw4gnv7t2rccijh7745uqd.onion",
        },
        {
            "name": "The New York Times",
            "url": "https://www.nytimesn7cgmftshazwhfgzm37qxb44r64ytbb2dj3x62d2lljsciiyd.onion",
        },
        {
            "name": "Deutsche Welle",
            "url": "https://www.dwnewsgngmhlplxy6o2twtfgjnrnjxbegbwqx6wnotdhkzt562tszfid.onion",
        },
    ],
    "Security Research": [
        {
            "name": "SecureDrop",
            "url": "http://sdolvtfhatvsysc6l34d65ymdwxcujausv7k5jk4cy5ttzhjoi6fzvyd.onion",
        },
        {"name": "Exploit DB Mirror", "url": "http://expyuzz4wqqyqhjn.onion"},
        {
            "name": "Have I Been Pwned (referência clearnet)",
            "url": "https://haveibeenpwned.com",
        },
    ],
}

# ──────────────────────────────────────────────
#  LOGGING
# ──────────────────────────────────────────────
LOG_DIR = "logs"
DATA_DIR = "data"
LOG_FILE = "logs/bopping.log"
