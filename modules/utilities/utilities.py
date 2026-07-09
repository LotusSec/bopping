"""
BOPPING — Utilities
password_encrypt, password_decrypt, ip_generator,
hash_generator, whois_lookup, darkweb_links
"""

import hashlib
import base64
import random
import socket
from configs.config import DARKWEB_LINKS, Color as C
from core import ui, logger


# ──────────────────────────────────────────────
#  PASSWORD ENCRYPT
# ──────────────────────────────────────────────

def password_encrypt() -> None:
    ui.section_title("Password Encrypted")
    password = ui.ask("Enter password to hash")
    if not password:
        ui.print_error("No password provided.")
        ui.pause()
        return

    encoded = password.encode()
    print()
    ui.print_result("MD5",      hashlib.md5(encoded).hexdigest())
    ui.print_result("SHA-1",    hashlib.sha1(encoded).hexdigest())
    ui.print_result("SHA-256",  hashlib.sha256(encoded).hexdigest())
    ui.print_result("SHA-512",  hashlib.sha512(encoded).hexdigest())
    ui.print_result("SHA-3-256",hashlib.sha3_256(encoded).hexdigest())
    ui.print_result("Base64",   base64.b64encode(encoded).decode())

    logger.log("PASSWORD_ENCRYPT", "hash generated")
    ui.pause()


# ──────────────────────────────────────────────
#  PASSWORD DECRYPT (dictionary attack)
# ──────────────────────────────────────────────

def password_decrypt() -> None:
    ui.section_title("Password Decrypted")
    ui.print_info("Dictionary attack against a hash.")
    hash_input = ui.ask("Enter hash to crack")
    if not hash_input:
        ui.print_error("No hash provided.")
        ui.pause()
        return

    algo_choice = ui.ask("Algorithm? [md5 / sha1 / sha256]").lower().strip()
    algo_map = {"md5": hashlib.md5, "sha1": hashlib.sha1, "sha256": hashlib.sha256}
    if algo_choice not in algo_map:
        ui.print_error("Unsupported algorithm.")
        ui.pause()
        return

    wordlist_path = ui.ask("Path to wordlist file (leave blank for built-in mini list)")

    if wordlist_path:
        try:
            with open(wordlist_path, "r", errors="ignore") as f:
                words = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            ui.print_error("File not found.")
            ui.pause()
            return
    else:
        words = [
            "password", "123456", "password1", "12345678", "qwerty",
            "abc123", "monkey", "1234567", "letmein", "trustno1",
            "dragon", "baseball", "iloveyou", "master", "sunshine",
            "ashley", "bailey", "passw0rd", "shadow", "123123",
            "654321", "superman", "qazwsx", "michael", "football",
        ]

    ui.print_info(f"Testing {len(words)} word(s) ...")
    fn = algo_map[algo_choice]

    for word in words:
        if fn(word.encode()).hexdigest() == hash_input.lower():
            ui.print_success(f"CRACKED! Plain text: {word}")
            logger.log("PASSWORD_DECRYPT", f"cracked algo={algo_choice}")
            ui.pause()
            return

    ui.print_error("Not found in wordlist.")
    logger.log("PASSWORD_DECRYPT", f"failed algo={algo_choice}")
    ui.pause()


# ──────────────────────────────────────────────
#  IP GENERATOR
# ──────────────────────────────────────────────

def ip_generator() -> None:
    ui.section_title("IP Generator")
    count_raw = ui.ask("How many IPs to generate? [default: 10]")
    count = int(count_raw) if count_raw.isdigit() else 10

    ui.print_info(f"Generating {count} random public IPs ...")
    print()

    _PRIVATE = [
        (10, 0, 0, 0, 10, 255, 255, 255),
        (172, 16, 0, 0, 172, 31, 255, 255),
        (192, 168, 0, 0, 192, 168, 255, 255),
    ]

    def _is_private(a, b, c, d):
        return (
            a == 10 or
            (a == 172 and 16 <= b <= 31) or
            (a == 192 and b == 168) or
            a == 127 or a == 0
        )

    ips: list[str] = []
    while len(ips) < count:
        a, b, c, d = (random.randint(1, 254) for _ in range(4))
        if not _is_private(a, b, c, d):
            ips.append(f"{a}.{b}.{c}.{d}")

    for ip in ips:
        print(f"  {C.CYAN}{ip}{C.RESET}")

    save = ui.ask("\nSave to file? [y/N]").lower()
    if save == "y":
        path = logger.save_result("ip_generator", {"ips": ips})
        ui.print_success(f"Saved → {path}")

    logger.log("IP_GENERATOR", f"count={count}")
    ui.pause()


# ──────────────────────────────────────────────
#  HASH GENERATOR
# ──────────────────────────────────────────────

def hash_generator() -> None:
    ui.section_title("Hash Generator")
    text = ui.ask("Enter text to hash")
    if not text:
        ui.print_error("No text provided.")
        ui.pause()
        return

    encoded = text.encode()
    print()
    ui.print_result("MD5",       hashlib.md5(encoded).hexdigest())
    ui.print_result("SHA-1",     hashlib.sha1(encoded).hexdigest())
    ui.print_result("SHA-224",   hashlib.sha224(encoded).hexdigest())
    ui.print_result("SHA-256",   hashlib.sha256(encoded).hexdigest())
    ui.print_result("SHA-384",   hashlib.sha384(encoded).hexdigest())
    ui.print_result("SHA-512",   hashlib.sha512(encoded).hexdigest())
    ui.print_result("SHA-3-256", hashlib.sha3_256(encoded).hexdigest())
    ui.print_result("SHA-3-512", hashlib.sha3_512(encoded).hexdigest())
    ui.print_result("BLAKE2b",   hashlib.blake2b(encoded).hexdigest())

    logger.log("HASH_GENERATOR", "hashes generated")
    ui.pause()


# ──────────────────────────────────────────────
#  WHOIS LOOKUP
# ──────────────────────────────────────────────

def whois_lookup() -> None:
    ui.section_title("Whois Lookup")
    domain = ui.ask("Enter domain (e.g. example.com)")
    if not domain:
        ui.print_error("No domain provided.")
        ui.pause()
        return

    try:
        import whois as _whois  # pip install python-whois
        data = _whois.whois(domain)
        print()
        ui.print_result("Domain",      str(data.domain_name or "?"))
        ui.print_result("Registrar",   str(data.registrar or "?"))
        ui.print_result("Created",     str(data.creation_date or "?"))
        ui.print_result("Expires",     str(data.expiration_date or "?"))
        ui.print_result("Updated",     str(data.updated_date or "?"))
        ui.print_result("Status",      str(data.status or "?"))
        ns = data.name_servers
        ui.print_result("Nameservers", ", ".join(ns) if isinstance(ns, list) else str(ns or "?"))
        ui.print_result("Country",     str(data.country or "?"))
        ui.print_result("Org",         str(data.org or "?"))
    except ImportError:
        ui.print_error("python-whois not installed. Run: pip install python-whois")
    except Exception as e:
        ui.print_error(f"Whois failed: {e}")

    logger.log("WHOIS", f"domain={domain}")
    ui.pause()


# ──────────────────────────────────────────────
#  DARK WEB LINKS
# ──────────────────────────────────────────────

def darkweb_links() -> None:
    ui.section_title("Dark Web Links")
    ui.print_info("Curated .onion links for research. Requires Tor Browser.")
    print()

    for category, links in DARKWEB_LINKS.items():
        print(f"  {C.RED}{C.BOLD}━━ {category} ━━{C.RESET}")
        for link in links:
            ui.print_result(link["name"], link["url"])
        print()

    ui.pause()
