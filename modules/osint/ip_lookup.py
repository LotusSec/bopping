"""
BOPPING — IP Lookup
Geo-locates an IP using multiple providers with automatic fallback.
"""

from configs.config import IP_APIS
from core import ui, http_client, logger


def _query_ip(ip: str) -> dict | None:
    for endpoint in IP_APIS:
        r = http_client.get(endpoint.format(ip))
        if r and r.status_code == 200:
            try:
                data = r.json()
                # Normalise across providers
                return {
                    "ip":           data.get("ip") or data.get("query") or ip,
                    "city":         data.get("city", "?"),
                    "region":       data.get("region", "?"),
                    "country":      data.get("country") or data.get("country_name", "?"),
                    "country_code": data.get("countryCode") or data.get("country_code", "?"),
                    "latitude":     data.get("lat") or data.get("latitude", "?"),
                    "longitude":    data.get("lon") or data.get("longitude", "?"),
                    "timezone":     data.get("timezone", "?"),
                    "isp":          data.get("isp") or data.get("org", "?"),
                    "org":          data.get("org", "?"),
                    "asn":          data.get("as") or data.get("asn", "?"),
                    "hostname":     data.get("hostname", "?"),
                    "proxy":        data.get("proxy", False),
                    "mobile":       data.get("mobile", False),
                    "hosting":      data.get("hosting", False),
                }
            except Exception:
                continue
    return None


def run() -> None:
    ui.section_title("IP Lookup")
    ip = ui.ask("Enter IP address (leave blank for your own)")
    if not ip:
        r = http_client.get("https://api.ipify.org?format=json")
        if r:
            ip = r.json().get("ip", "")
            ui.print_info(f"Your public IP: {ip}")
        else:
            ui.print_error("Could not detect your IP.")
            ui.pause()
            return

    ui.print_info(f"Geolocating {ip} ...")

    data = _query_ip(ip)
    if not data:
        ui.print_error("All lookup providers failed. Check your connection.")
        ui.pause()
        return

    print()
    ui.print_result("IP Address",   data["ip"])
    ui.print_result("City",         data["city"])
    ui.print_result("Region",       data["region"])
    ui.print_result("Country",      f"{data['country']} ({data['country_code']})")
    ui.print_result("Latitude",     str(data["latitude"]))
    ui.print_result("Longitude",    str(data["longitude"]))
    ui.print_result("Timezone",     data["timezone"])
    ui.print_result("ISP",          data["isp"])
    ui.print_result("Organisation", data["org"])
    ui.print_result("ASN",          data["asn"])
    ui.print_result("Hostname",     data["hostname"])
    ui.print_result("Proxy/VPN",    "Yes" if data["proxy"]   else "No")
    ui.print_result("Mobile",       "Yes" if data["mobile"]  else "No")
    ui.print_result("Hosting",      "Yes" if data["hosting"] else "No")

    save = ui.ask("\nSave results? [y/N]").lower()
    if save == "y":
        path = logger.save_result("ip_lookup", data)
        ui.print_success(f"Saved → {path}")

    logger.log("IP_LOOKUP", f"ip={ip} country={data['country']}")
    ui.pause()
