# 🐯 BOPPING — OSINT & Network Intelligence Panel

```
  ██████   ██████  ██████  ██████  ██ ███    ██  ██████  
  ██   ██ ██    ██ ██   ██ ██   ██ ██ ████   ██ ██       
  ██████  ██    ██ ██████  ██████  ██ ██ ██  ██ ██   ███ 
  ██   ██ ██    ██ ██      ██      ██ ██  ██ ██ ██    ██ 
  ██████   ██████  ██      ██      ██ ██   ████  ██████  
```

> **Educational purpose only. Always obtain written authorisation before scanning any system you do not own.**

---

## 📁 Project Structure

```
bopping/
├── main.py                    ← Entry point / main loop
├── requirements.txt
├── tsconfig.json
│
├── configs/
│   ├── __init__.py
│   └── config.py              ← All settings, endpoints, payloads
│
├── core/
│   ├── __init__.py
│   ├── ui.py                  ← Banner, menus, spinners, prompts
│   ├── logger.py              ← File logging + JSON result saver
│   └── http_client.py         ← Centralised HTTP with retries
│
├── modules/
│   ├── dispatcher.py          ← Maps option numbers → runner functions
│   │
│   ├── osint/
│   │   ├── username_tracker.py   [01] — 40+ platforms concurrently
│   │   ├── email_tracker.py      [02] — EmailRep + HaveIBeenPwned
│   │   ├── number_info.py        [03] — Carrier, region, type
│   │   ├── ip_lookup.py          [04] — Multi-provider geo lookup
│   │   ├── dox_assistant.py      [05] — Structured intel form
│   │   └── social_deep_scan.py   [06] — Chains all OSINT modules
│   │
│   ├── network/
│   │   ├── sql_scanner.py        [07] — SQLi error signature detection
│   │   ├── xss_scanner.py        [08] — Reflected XSS scanner
│   │   ├── website_info.py       [09] — Headers, tech stack, SSL, DNS
│   │   ├── port_scanner.py       [10] — Concurrent port scanner
│   │   ├── ip_pinger.py          [11] — ICMP ping with RTT
│   │   └── (dns via website_info) [12]
│   │
│   ├── utilities/
│   │   └── utilities.py
│   │       ├── password_encrypt  [13] — MD5/SHA/Base64
│   │       ├── password_decrypt  [14] — Dictionary attack
│   │       ├── ip_generator      [15] — Random public IPs
│   │       ├── hash_generator    [16] — All major hash algos
│   │       ├── whois_lookup      [17] — Domain registration info
│   │       └── darkweb_links     [18] — Curated .onion directory
│   │
│   ├── webhook/
│   │   └── webhook.py
│   │       ├── webhook_info      [19] — Fetch webhook metadata
│   │       ├── webhook_spammer   [20] — Controlled message sending
│   │       ├── webhook_delete    [21] — Delete a webhook
│   │       └── webhook_generator [22] — Generate placeholder URL
│   │
│   └── roblox/
│       └── roblox.py
│           ├── roblox_user       [23] — Full user profile
│           ├── roblox_place      [24] — Game/place details
│           ├── roblox_friends    [25] — Friends list
│           └── roblox_avatar     [26] — Avatar image URL
│
├── types/
│   └── bopping.d.ts           ← TypeScript type definitions
│
├── logs/
│   └── bopping.log            ← Auto-generated activity log
│
└── data/
    └── *.json                 ← Saved scan results
```

---

## 🚀 Installation

### Requirements
- Python 3.11+
- pip

### Setup

```bash
<<<<<<< HEAD
git clone https://github.com/youruser/bopping
=======
git clone https://github.com/custodio-osint/bopping
>>>>>>> 93bd599ac7f751624981fab2bb69fc54f5944fc0
cd bopping

# Install dependencies
pip install -r requirements.txt

# Run
python main.py
```

### Optional dependencies

| Feature         | Library             | Install                     |
|-----------------|---------------------|-----------------------------|
| Phone info      | phonenumbers        | `pip install phonenumbers`  |
| Whois lookup    | python-whois        | `pip install python-whois`  |
| All at once     | requirements.txt    | `pip install -r requirements.txt` |

---

## 🔑 API Keys (optional but recommended)

Edit `configs/config.py` and fill in:

| Key                     | Where to get it                              |
|-------------------------|----------------------------------------------|
| `YOUR_HIBP_KEY`         | https://haveibeenpwned.com/API/Key           |
| `YOUR_KEY` (Hunter.io)  | https://hunter.io/api-keys                   |
| `YOUR_KEY` (AbstractAPI)| https://app.abstractapi.com/api/phone-validation |

Without API keys, EmailRep (free, no key) and phone parsing (local) still work fully.

---

## 📖 Usage

```
[01] Username Tracker     — Search 40+ platforms for a username
[02] Email Tracker        — Reputation + breach check
[03] Number Info          — Phone number carrier & location
[04] IP Lookup            — Geolocation with proxy detection
[05] Dox Assistant        — Structured intel collector
[06] Social Deep Scan     — Chains 01 → 02 → 04

[07] SQL Scanner          — SQLi error detection
[08] XSS Scanner          — Reflected XSS detection
[09] Website Info         — Headers, SSL, tech stack
[10] Port Scanner         — Common or custom range
[11] IP Pinger            — ICMP with RTT
[12] DNS Lookup           — A records

[13] Dark Web Links       — Curated .onion directory
[14] Password Encrypted   — Hash a password (all algos)
[15] Password Decrypted   — Dictionary crack a hash
[16] IP Generator         — Random public IPs
[17] Hash Generator       — All major hash algorithms
[18] Whois Lookup         — Domain registration info

[19] Webhook Info         — Discord webhook metadata
[20] Webhook Spammer      — Send controlled messages
[21] Webhook Delete       — Delete a webhook
[22] Webhook Generator    — Generate placeholder URL

[23] Roblox User Info     — Full profile by username/ID
[24] Roblox Place Info    — Game details by place ID
[25] Roblox Friends       — Friends list
[26] Roblox Avatar        — Avatar image URL
```

---

## ⚖️ Legal Disclaimer

This tool is intended solely for **educational and authorised security research** purposes.

- Do **not** use against systems you do not own or have explicit written permission to test.
- The authors accept no liability for misuse.
- Respect applicable laws in your jurisdiction.

---

## 🛠️ Tech Stack

| Layer      | Technology            |
|------------|-----------------------|
| Core       | Python 3.11+          |
| Types/SDK  | TypeScript 5+         |
| HTTP       | requests + urllib3    |
| Concurrency| concurrent.futures    |
| Logging    | Python logging module |
| Output     | ANSI terminal (no deps)|
