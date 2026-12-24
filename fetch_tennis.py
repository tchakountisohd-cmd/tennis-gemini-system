
import os
import json
import html
from datetime import datetime, timezone
from pathlib import Path
import requests

BASE = "https://api.livetennisapi.com/api/public/v1"
KEY = os.environ["LIVETENNISAPI_KEY"]
HEADERS = {"X-API-Key": KEY}
OUT = Path("data")
OUT.mkdir(exist_ok=True)


def get_json(path, params=None):
    response = requests.get(
        f"{BASE}{path}",
        headers=HEADERS,
        params=params,
        timeout=25
    )
    if response.status_code == 403:
        raise RuntimeError(
            "API returned 403. Check your free-plan access and daily quota."
        )
    response.raise_for_status()
    return response.json()


def create_html(stamped, status):
    title = "Live Tennis Matches" if status == "live" else "Upcoming Tennis Matches"
    json_text = json.dumps(stamped, ensure_ascii=False, indent=2)
    safe_json = html.escape(json_text)

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
</head>
<body>
<h1>{title}</h1>
<p>Last updated (UTC): {html.escape(stamped["retrieved_at_utc"])}</p>
<p>Source: Live Tennis API</p>
<h2>Complete tennis data</h2>
<pre>{safe_json}</pre>
</body>
</html>"""

    target = OUT / f"{status}.html"
    target.write_text(page, encoding="utf-8")
    print(f"Saved {target}")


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

    json_target = OUT / f"{status}.json"
    json_target.write_text(
        json.dumps(stamped, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    create_html(stamped, status)

    print(f"Saved {json_target}")


if __name__ == "__main__":
    main()
