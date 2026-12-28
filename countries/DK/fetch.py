"""DMI bulk triangulated lightning observations; CC BY 4.0.

Usage: python3 countries/DK/fetch.py 2024-05-01 2024-10-01 strokes.csv
End date excluded. DMI's terms apply:
https://www.dmi.dk/friedata/dokumentation/terms-of-use
Set DMI_CACHE to an external cache directory to reuse downloaded ZIPs.
Fetches at most one file at a time; never silently skips a missing date.
"""
import argparse
import csv
import datetime as dt
import json
import math
import os
from pathlib import Path
import shutil
import time
import urllib.request
import zipfile

BASE = "https://opendataapi.dmi.dk/v2/lightningdata/bulk"
COLS = "time_utc,lat,lon,kind,peak_current_ka,error_km".split(",")
# Include adjacent waters and neighbouring land; make_grid.py masks cell centres.
BBOX = (7.5, 54.0, 15.5, 58.0)
KINDS = {0: "ground", 1: "ground", 2: "cloud"}


def archive(year):
    cache = Path(os.environ.get("DMI_CACHE", Path.home() / ".cache/gamify-earth/dmi"))
    cache.mkdir(parents=True, exist_ok=True)
    target = cache / f"{year}.zip"
    if not target.exists():
        partial = target.with_suffix(".part")
        for attempt in range(3):
            try:
                with urllib.request.urlopen(f"{BASE}/{year}/{year}.zip", timeout=120) as response, partial.open("wb") as out:
                    shutil.copyfileobj(response, out)
                with zipfile.ZipFile(partial) as z:
                    bad = z.testzip()
                    if bad:
                        raise ValueError(f"Corrupt archive member: {bad}")
                partial.replace(target)
                break
            except (OSError, zipfile.BadZipFile):
                partial.unlink(missing_ok=True)
                if attempt == 2:
                    raise
                time.sleep(10 * (attempt + 1))
    return target


def day_rows(z, day):
    name = f"{day}.txt"
    # Empty file is a reported zero; a missing file is not.
    if name not in z.namelist():
        raise ValueError(f"Missing archive day: {day}")
    rows = []
    seen = set()
    with z.open(name) as f:
        for line in f:
            if not line.strip():
                continue
            feature = json.loads(line)
            p = feature["properties"]
            lon, lat = feature["geometry"]["coordinates"]
            stamp = dt.datetime.fromisoformat(p["observed"].replace("Z", "+00:00"))
            if stamp.utcoffset() != dt.timedelta(0) or stamp.date() != day:
                raise ValueError(f"Unexpected UTC timestamp {stamp} in {name}")
            if not math.isfinite(lat) or not math.isfinite(lon):
                raise ValueError("Nonfinite coordinate")
            if feature["id"] in seen:
                raise ValueError(f"Duplicate ID on {day}: {feature['id']}")
            seen.add(feature["id"])
            if not BBOX[0] <= lon <= BBOX[2] or not BBOX[1] <= lat <= BBOX[3]:
                continue
            kind = KINDS[p["type"]]
            # One located observation, not p["strokes"] copies at the same point.
            # DMI gives no per-observation location uncertainty.
            rows.append((stamp.strftime("%Y-%m-%dT%H:%M:%SZ"), lat, lon, kind, p["amp"], ""))
    return sorted(rows)


def fetch(start, end, output):
    if start >= end:
        raise ValueError("End must follow start")
    temp = output.with_suffix(output.suffix + ".part")
    count = 0
    try:
        with temp.open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(COLS)
            day = start
            while day < end:
                with zipfile.ZipFile(archive(day.year)) as z:
                    year = day.year
                    while day < end and day.year == year:
                        rows = day_rows(z, day)
                        w.writerows(rows)
                        count += len(rows)
                        day += dt.timedelta(days=1)
        temp.replace(output)
    except Exception:
        temp.unlink(missing_ok=True)
        raise
    print("observations", count)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", type=dt.date.fromisoformat)
    parser.add_argument("end", type=dt.date.fromisoformat)
    parser.add_argument("output", type=Path)
    a = parser.parse_args()
    fetch(a.start, a.end, a.output)
