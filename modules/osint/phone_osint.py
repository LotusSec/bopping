"""BOPPING — Phone OSINT helpers."""

from urllib.parse import quote

try:
    import phonenumbers
    from phonenumbers import geocoder, carrier, timezone as pn_timezone
    HAS_PHONENUMBERS = True
except ImportError:
    HAS_PHONENUMBERS = False

from configs.config import PHONE_API
from core import http_client, logger, ui


def phone_details() -> None:
    ui.section_title("Phone Details")
    if not HAS_PHONENUMBERS:
        ui.print_error("phonenumbers is not installed.")
        ui.print_info("Run: pip install phonenumbers")
        ui.pause()
        return

    raw = ui.ask("Enter phone number with country code, e.g. +55 11 99999-9999")
    if not raw:
        ui.print_error("No phone number provided.")
        ui.pause()
        return

    try:
        parsed = phonenumbers.parse(raw)
    except Exception as exc:
        ui.print_error(f"Could not parse number: {exc}")
        ui.pause()
        return

    valid = phonenumbers.is_valid_number(parsed)
    possible = phonenumbers.is_possible_number(parsed)
    number_type = phonenumbers.number_type(parsed)
    type_names = {
        0: "Fixed line", 1: "Mobile", 2: "Fixed or mobile",
        3: "Toll free", 4: "Premium rate", 5: "Shared cost",
        6: "VOIP", 7: "Personal", 8: "Pager", 9: "UAN",
        10: "Voicemail", 27: "Unknown",
    }

    data = {
        "input": raw,
        "e164": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164),
        "international": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL),
        "national": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL),
        "valid": valid,
        "possible": possible,
        "country_code": parsed.country_code,
        "region": geocoder.description_for_number(parsed, "en") or "Unknown",
        "carrier": carrier.name_for_number(parsed, "en") or "Unknown",
        "timezones": pn_timezone.time_zones_for_number(parsed),
        "number_type": type_names.get(number_type, "Unknown"),
    }

    ui.print_result("E.164", data["e164"])
    ui.print_result("International", data["international"])
    ui.print_result("National", data["national"])
    ui.print_result("Valid", "Yes" if valid else "No")
    ui.print_result("Possible", "Yes" if possible else "No")
    ui.print_result("Country Code", f"+{parsed.country_code}")
    ui.print_result("Region", data["region"])
    ui.print_result("Carrier", data["carrier"])
    ui.print_result("Timezone(s)", ", ".join(data["timezones"]))
    ui.print_result("Number Type", data["number_type"])

    save = ui.ask("\nSave results? [y/N]").lower()
    if save == "y":
        ui.print_success(f"Saved → {logger.save_result('phone_details', data)}")
    logger.log("PHONE_DETAILS", f"number={raw} valid={valid}")
    ui.pause()


def phone_public_search() -> None:
    ui.section_title("Phone Public Search")
    raw = ui.ask("Enter phone number")
    if not raw:
        ui.print_error("No phone number provided.")
        ui.pause()
        return

    encoded = quote(raw)
    queries = {
        "Google Search": f"https://www.google.com/search?q=%22{encoded}%22",
        "Google Maps": f"https://www.google.com/maps/search/{encoded}",
        "DuckDuckGo": f"https://duckduckgo.com/?q=%22{encoded}%22",
        "Truecaller": f"https://www.truecaller.com/search/{encoded}",
    }

    for name, url in queries.items():
        ui.print_found(name, url)

    ui.print_info("Only open publicly indexed sources; do not attempt unauthorized data access.")
    logger.log("PHONE_PUBLIC_SEARCH", f"number={raw}")
    ui.pause()


def phone_validation_api() -> None:
    ui.section_title("Phone Validation API")
    if "YOUR_KEY" in PHONE_API:
        ui.print_error("AbstractAPI key is not configured.")
        ui.print_info("Add your key to configs/config.py: PHONE_API")
        ui.pause()
        return

    raw = ui.ask("Enter phone number")
    if not raw:
        ui.print_error("No phone number provided.")
        ui.pause()
        return

    r = http_client.get(PHONE_API.format(quote(raw, safe="+")))
    if not r or r.status_code != 200:
        ui.print_error("Phone validation API request failed.")
        ui.pause()
        return

    data = r.json()
    ui.print_result("Valid", str(data.get("valid", "?")))
    ui.print_result("Format", str(data.get("format", {}).get("international", "?")))
    ui.print_result("Country", str(data.get("country", {}).get("name", "?")))
    ui.print_result("Location", str(data.get("location", "?")))
    ui.print_result("Carrier", str(data.get("carrier", "?")))
    ui.print_result("Line Type", str(data.get("line_type", "?")))

    save = ui.ask("\nSave results? [y/N]").lower()
    if save == "y":
        ui.print_success(f"Saved → {logger.save_result('phone_validation', data)}")
    logger.log("PHONE_VALIDATION_API", f"number={raw}")
    ui.pause()
