
import os
import json
from datetime import datetime, timezone
from pathlib import Path
import requests

BASE = "https://api.livetennisapi.com/api/public/v1"
OUT = Path("data")
OUT.mkdir(exist_ok=True)

def get_json(path, params=None):
    key = os.environ["LIVETENNISAPI_KEY"]
    headers = {"X-API-Key": key}
    response = requests.get(
        f"{BASE}{path}",
        headers=headers,
        params=params,
        timeout=25
    )
    response.raise_for_status()
    return response.json()

def main():
    status = os.getenv("RUN_STATUS", "live")

    if status not in ("live", "upcoming"):
        raise ValueError("RUN_STATUS must be live or upcoming")

    payload = get_json("/matches", {"status": status, "limit": 200})

    stamped = {
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": "Live Tennis API",
        "status_requested": status,
        "data": payload
    }

    target = OUT / f"{status}.json"
    target.write_text(
        json.dumps(stamped, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print(f"Saved {target}; retrieved at {stamped['retrieved_at_utc']}")

if __name__ == "__main__":
    main()
