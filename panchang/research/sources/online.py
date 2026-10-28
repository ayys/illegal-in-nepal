"""Read the month starts that nepali-calendar.com and ashesh.com.np print for
the years with no book, and write research/sources/online.csv.

Phase 3 of the month-start verification (docs/SOURCES.md). Pages are cached
in research/sources/cache/ (not in git); missing ones are downloaded.

Both sites draw each month as a week grid. The last days of a long month wrap
round into the first row, before the blank cells, so a month's first day is
the cell whose गते is 1, not the first cell on the page.

Run from the panchang directory: python3 research/sources/online.py
"""

import csv
import re
import sys
import time
import urllib.request
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import panchanga  # noqa: E402

CACHE = Path(__file__).resolve().parent / "cache"
OUT = Path(__file__).resolve().parent / "online.csv"
MONTHS = "Baishakh Jestha Ashadh Shrawan Bhadra Ashwin Kartik Mangsir Poush Magh Falgun Chaitra".split()
URLS = {
    "ncal": "https://nepali-calendar.com/{y}/{m}",
    "ashesh": "https://www.ashesh.com.np/nepali-calendar/?year={y}&month={m}",
}
BOOK_KINDS = {"committee", "printed", "handwritten"}


def no_book_years() -> list[int]:
    kinds: dict[int, set] = {}
    for r in csv.DictReader(open(ROOT / "data" / "sources.csv")):
        kinds.setdefault(int(r["bs_year"]), set()).add(r["kind"])
    return [y for y in range(1975, 2084) if not kinds.get(y, set()) & BOOK_KINDS]


def page(site: str, y: int, m: int) -> str:
    path = CACHE / site / f"{y}-{MONTHS[m - 1]}.html"
    if not path.exists() or not path.stat().st_size:
        path.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(URLS[site].format(y=y, m=MONTHS[m - 1]), timeout=30) as r:
            path.write_bytes(r.read())
        time.sleep(0.2)
    return path.read_text(errors="replace")


def ncal_cells(html: str) -> dict[int, int]:
    """गते → Gregorian day of month. A cell is the Devanagari गते, then the
    day in a <sub>."""
    cells = {}
    for dev, day in re.findall(r">((?:&#24\d\d;?){1,2})<font[^>]*><sub>(?:\s|&nbsp;)*(\d+)</sub>", html):
        cells[int("".join(str(int(c) - 2406) for c in re.findall(r"&#(\d+)", dev)))] = int(day)
    return cells


def ashesh_cells(html: str) -> dict[int, int]:
    """गते → Gregorian day, from each cell's date_np and date_en divs."""
    found = re.findall(r"class='date_np'[^>]*>\s*(\d+)\s*<.*?class='date_en'[^>]*>\s*(\d+)\s*<", html, re.S)
    return {int(g): int(d) for g, d in found}


def first_day(cells: dict[int, int], near: date) -> date:
    return next(near + timedelta(days=k) for k in range(-5, 6) if (near + timedelta(days=k)).day == cells[1])


def main() -> None:
    rows = []
    for y in no_book_years():
        ours = panchanga.month_starts(y)
        for m in range(1, 13):
            row = {"bs_year": y, "month": m}
            for site, parse in (("ncal", ncal_cells), ("ashesh", ashesh_cells)):
                cells = parse(page(site, y, m))
                assert sorted(cells) == list(range(1, len(cells) + 1)), (site, y, m, sorted(cells))
                row[f"{site}_first"] = first_day(cells, ours[m - 1])
                row[f"{site}_days"] = len(cells)
            rows.append(row)
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} months of {len(rows) // 12} years -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
