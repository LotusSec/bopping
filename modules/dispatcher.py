"""
BOPPING — Module Dispatcher
Maps OPTION_MAP keys to callable runner functions.
"""

from modules.osint.username_tracker  import run  as username_tracker
from modules.osint.email_tracker     import run  as email_tracker
from modules.osint.number_info       import run  as number_info
from modules.osint.ip_lookup         import run  as ip_lookup
from modules.osint.dox_assistant     import run  as dox_assistant
from modules.osint.social_deep_scan  import run  as social_deep_scan
from modules.osint.discord_osint import (
    discord_snowflake,
    discord_invite,
    discord_widget,
    discord_timestamp,
)
from modules.osint.social_osint import (
    tiktok_profile,
    tiktok_video,
    twitter_profile,
    tweet_lookup,
)
from modules.osint.phone_osint import (
    phone_details,
    phone_public_search,
    phone_validation_api,
)

from modules.network.sql_scanner     import run  as sql_scanner
from modules.network.xss_scanner     import run  as xss_scanner
from modules.network.website_info    import run  as website_info
from modules.network.website_info    import dns_lookup_run as dns_lookup
from modules.network.port_scanner    import run  as port_scanner
from modules.network.ip_pinger       import run  as ip_pinger

from modules.utilities.utilities import (
    password_encrypt,
    password_decrypt,
    ip_generator,
    hash_generator,
    whois_lookup,
    darkweb_links,
)

from modules.webhook.webhook import (
    webhook_info,
    webhook_spammer,
    webhook_delete,
    webhook_generator,
)

from modules.roblox.roblox import (
    roblox_user,
    roblox_place,
    roblox_friends,
    roblox_avatar,
)

DISPATCH: dict[str, callable] = {
    "username_tracker":  username_tracker,
    "email_tracker":     email_tracker,
    "number_info":       number_info,
    "ip_lookup":         ip_lookup,
    "dox_assistant":     dox_assistant,
    "social_deep_scan":  social_deep_scan,

    "sql_scanner":       sql_scanner,
    "xss_scanner":       xss_scanner,
    "website_info":      website_info,
    "port_scanner":      port_scanner,
    "ip_pinger":         ip_pinger,
    "dns_lookup":        dns_lookup,

    "darkweb_links":     darkweb_links,
    "password_encrypt":  password_encrypt,
    "password_decrypt":  password_decrypt,
    "ip_generator":      ip_generator,
    "hash_generator":    hash_generator,
    "whois_lookup":      whois_lookup,

    "webhook_info":      webhook_info,
    "webhook_spammer":   webhook_spammer,
    "webhook_delete":    webhook_delete,
    "webhook_generator": webhook_generator,

    "roblox_user":       roblox_user,
    "roblox_place":      roblox_place,
    "roblox_friends":    roblox_friends,
    "roblox_avatar":     roblox_avatar,

    "discord_snowflake":  discord_snowflake,
    "discord_invite":     discord_invite,
    "discord_widget":     discord_widget,
    "discord_timestamp":  discord_timestamp,

    "tiktok_profile":     tiktok_profile,
    "tiktok_video":       tiktok_video,
    "twitter_profile":    twitter_profile,
    "tweet_lookup":       tweet_lookup,
    "phone_details":      phone_details,
    "phone_public_search": phone_public_search,
    "phone_validation_api": phone_validation_api,
}
