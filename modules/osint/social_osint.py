"""
BOPPING — TikTok & Twitter/X OSINT
Public profile checks and public oEmbed metadata lookups.
"""

from urllib.parse import quote

from core import http_client, logger, ui


def tiktok_profile() -> None:
    ui.section_title("TikTok Profile Lookup")
    username = ui.ask("Enter TikTok username (without @)").strip().lstrip("@")
    if not username:
        ui.print_error("No username provided.")
        ui.pause()
        return

    profile_url = f"https://www.tiktok.com/@{quote(username)}"
    r = http_client.get(profile_url)
    if r and r.status_code == 200:
        ui.print_result("Username", username)
        ui.print_result("Profile URL", profile_url)
        ui.print_success("Public profile page responded successfully.")
        ui.print_info("Availability does not guarantee that the account is public or active.")
    else:
        ui.print_not_found("TikTok profile")

    logger.log("TIKTOK_PROFILE", f"username={username} status={r.status_code if r else 'none'}")
    ui.pause()


def tiktok_video() -> None:
    ui.section_title("TikTok Video Lookup")
    url = ui.ask("Enter TikTok video URL")
    if not url:
        ui.print_error("No URL provided.")
        ui.pause()
        return

    endpoint = f"https://www.tiktok.com/oembed?url={quote(url, safe='')}"
    r = http_client.get(endpoint)
    if not r or r.status_code != 200:
        ui.print_error("No public metadata returned for this video.")
        ui.pause()
        return

    data = r.json()
    ui.print_result("Author", data.get("author_name", "?"))
    ui.print_result("Author URL", data.get("author_url", "?"))
    ui.print_result("Title", data.get("title", "?"))
    ui.print_result("Provider", data.get("provider_name", "?"))
    ui.print_result("Thumbnail", data.get("thumbnail_url", "None"))

    save = ui.ask("\nSave results? [y/N]").lower()
    if save == "y":
        ui.print_success(f"Saved → {logger.save_result('tiktok_video', data)}")
    logger.log("TIKTOK_VIDEO", f"url={url}")
    ui.pause()


def twitter_profile() -> None:
    ui.section_title("Twitter/X Profile Lookup")
    username = ui.ask("Enter Twitter/X username (without @)").strip().lstrip("@")
    if not username:
        ui.print_error("No username provided.")
        ui.pause()
        return

    profile_url = f"https://x.com/{quote(username)}"
    r = http_client.get(profile_url)
    if r and r.status_code == 200:
        ui.print_result("Username", username)
        ui.print_result("Profile URL", profile_url)
        ui.print_success("Public profile page responded successfully.")
        ui.print_info("X may use redirects or require login for account details.")
    else:
        ui.print_not_found("Twitter/X profile")

    logger.log("TWITTER_PROFILE", f"username={username} status={r.status_code if r else 'none'}")
    ui.pause()


def tweet_lookup() -> None:
    ui.section_title("Tweet Lookup")
    url = ui.ask("Enter Tweet/X post URL")
    if not url:
        ui.print_error("No URL provided.")
        ui.pause()
        return

    endpoint = f"https://publish.twitter.com/oembed?omit_script=true&url={quote(url, safe='')}"
    r = http_client.get(endpoint)
    if not r or r.status_code != 200:
        ui.print_error("No public metadata returned for this post.")
        ui.pause()
        return

    data = r.json()
    ui.print_result("Author", data.get("author_name", "?"))
    ui.print_result("Author URL", data.get("author_url", "?"))
    ui.print_result("Post URL", data.get("url", url))
    ui.print_result("Provider", data.get("provider_name", "?"))
    ui.print_result("Width", str(data.get("width", "?")))

    save = ui.ask("\nSave results? [y/N]").lower()
    if save == "y":
        ui.print_success(f"Saved → {logger.save_result('tweet_lookup', data)}")
    logger.log("TWEET_LOOKUP", f"url={url}")
    ui.pause()
