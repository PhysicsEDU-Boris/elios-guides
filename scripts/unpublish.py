#!/usr/bin/env python3
"""Take published issues off the site: drop their manifest entries and delete their folders.

Usage: unpublish.py SITE YYYY-MM-DD [YYYY-MM-DD ...]

publish.yml runs this for an issue whose folder was deleted from main, so a guide comes off the
site the same way it goes on: by merging a pull request.
"""
import json
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

WIB = timezone(timedelta(hours=7))


def unpublish(site, dates, now=None):
    site = Path(site)
    for date in dates:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            raise SystemExit(f"bad date {date!r}")
    path = site / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    before = manifest.get("guides") or []
    manifest["guides"] = [g for g in before if g.get("date") not in dates]
    removed = sorted({g.get("date") for g in before} & set(dates))
    for date in dates:
        folder = site / "issues" / date
        if folder.is_dir():
            shutil.rmtree(folder)
    if removed:
        manifest["updated"] = (now or datetime.now(WIB)).astimezone(WIB).isoformat(timespec="seconds")
        path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return removed


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("usage: unpublish.py SITE YYYY-MM-DD [YYYY-MM-DD ...]")
    for date in unpublish(sys.argv[1], sys.argv[2:]):
        print(f"Removed ELIOS Guide {date} from the site.")
