"""
BOPPING — HTTP Helper
Centralises all outbound requests with consistent headers, timeouts, and retries.
"""

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from configs.config import TIMEOUT

_DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

def _session() -> requests.Session:
    s = requests.Session()
    retry = Retry(total=2, backoff_factor=0.3, status_forcelist=[500, 502, 503, 504])
    s.mount("https://", HTTPAdapter(max_retries=retry))
    s.mount("http://",  HTTPAdapter(max_retries=retry))
    s.headers.update(_DEFAULT_HEADERS)
    return s


def get(url: str, headers: dict | None = None, timeout: int = TIMEOUT) -> requests.Response | None:
    try:
        s = _session()
        if headers:
            s.headers.update(headers)
        return s.get(url, timeout=timeout)
    except requests.RequestException:
        return None


def post(url: str, data: dict, headers: dict | None = None, timeout: int = TIMEOUT) -> requests.Response | None:
    try:
        s = _session()
        if headers:
            s.headers.update(headers)
        return s.post(url, json=data, timeout=timeout)
    except requests.RequestException:
        return None


def status_exists(url: str) -> bool:
    """Return True if the URL responds with 200."""
    r = get(url, timeout=8)
    return r is not None and r.status_code == 200
