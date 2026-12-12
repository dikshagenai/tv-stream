#!/usr/bin/env python3
"""Generate movies.m3u from movies.json preserving exact file order."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOVIES_JSON = ROOT / "movies.json"
MOVIES_M3U = ROOT / "movies.m3u"


def main() -> None:
    movies = json.loads(MOVIES_JSON.read_text(encoding="utf-8"))
    lines = ["#EXTM3U", ""]
    for item in movies:
        title = item["title"].replace(",", " ")
        poster = item.get("poster", "").replace('"', "")
        category = item.get("category", "Movies").replace('"', "")
        url = item["url"].strip()
        lines.append(f'#EXTINF:-1 tvg-logo="{poster}" group-title="{category}",{title}')
        lines.append(url)
        lines.append("")
    MOVIES_M3U.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(movies)} entries to {MOVIES_M3U}")


if __name__ == "__main__":
    main()
