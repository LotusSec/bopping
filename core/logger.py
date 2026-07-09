"""
BOPPING — Logger
Writes activity to logs/bopping.log with timestamps
"""

import os
import json
import logging
from datetime import datetime
from configs.config import LOG_FILE, LOG_DIR, DATA_DIR

os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s — %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

_logger = logging.getLogger("bopping")


def log(action: str, detail: str = "") -> None:
    _logger.info(f"{action} | {detail}")


def save_result(module: str, data: dict | list) -> str:
    """Persist a JSON result to data/ and return the filepath."""
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(DATA_DIR, f"{module}_{ts}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return path
