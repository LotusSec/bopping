"""
BOPPING — Number Info
Validates and gathers carrier/location info for a phone number.
Uses phonenumbers lib (no API key needed for basic info).
"""

try:
    import phonenumbers
    from phonenumbers import geocoder, carrier, timezone as pn_tz
    HAS_LIB = True
except ImportError:
    HAS_LIB = False

from core import ui, logger


def run() -> None:
    ui.section_title("Number Info")

    if not HAS_LIB:
        ui.print_error("phonenumbers library not installed.")
        ui.print_info("Run:  pip install phonenumbers")
        ui.pause()
        return

    number_raw = ui.ask("Enter phone number (with country code, e.g. +55 11 99999-9999)")
    if not number_raw:
        ui.print_error("No number provided.")
        ui.pause()
        return

    try:
        parsed = phonenumbers.parse(number_raw)
    except Exception as e:
        ui.print_error(f"Could not parse number: {e}")
        ui.pause()
        return

    valid   = phonenumbers.is_valid_number(parsed)
    possible = phonenumbers.is_possible_number(parsed)

    print()
    ui.print_result("Input",           number_raw)
    ui.print_result("E.164 Format",    phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164))
    ui.print_result("International",   phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL))
    ui.print_result("National",        phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.NATIONAL))
    ui.print_result("Valid",           "✔ Yes" if valid    else "✘ No")
    ui.print_result("Possible",        "✔ Yes" if possible else "✘ No")
    ui.print_result("Country Code",    f"+{parsed.country_code}")
    ui.print_result("Region",          geocoder.description_for_number(parsed, "en") or "Unknown")
    ui.print_result("Carrier",         carrier.name_for_number(parsed, "en") or "Unknown")
    timezones = pn_tz.time_zones_for_number(parsed)
    ui.print_result("Timezone(s)",     ", ".join(timezones) if timezones else "Unknown")
    ntype = phonenumbers.number_type(parsed)
    type_map = {
        0:  "Fixed line", 1: "Mobile", 2: "Fixed line or mobile",
        3:  "Toll free", 4: "Premium rate", 5: "Shared cost",
        6:  "VOIP", 7: "Personal", 8: "Pager", 9: "UAN",
        10: "Voicemail", 27: "Unknown",
    }
    ui.print_result("Number Type",     type_map.get(ntype, "Unknown"))

    logger.log("NUMBER_INFO", f"number={number_raw} valid={valid}")
    ui.pause()
