"""Drik Panchang's Nepali Patro as a witness for month starts, and the
convention behind it. Writes nothing by default; prints how the convention
fares against Drik's own pages, against every book-read month and on the
months docs/SOURCES.md lists as at risk.

What Drik computes for Kathmandu (geoname-id 1283240), found from its pages
(docs/SOURCES.md, "Drik Panchang"):
  - the sankranti of the Surya Siddhanta Sun, with none of the books' era
    offsets: its 2083 कात्तिक starts on Oct 18, 2026, the SS day (तुला at
    10:31), not Oct 17, the Lahiri one (20:07 the evening before);
  - sunrise and sunset of the Sun's upper limb with refraction, -50': its
    printed times match the Swiss Ephemeris to the minute (06:05 and 17:32
    on Oct 18, 2026), where the books from 2064 count from the centre at
    -34' (surya.HORIZON; CALIBRATION.md §3.1);
  - Nepal's day rules, as panchanga._month_start: the night midpoint, Karka
    at sunrise, Makara at sunset.
convention_start() is that model. It reproduces every Drik reading in
data/drik_month_starts.csv.

Old years are behind a reCAPTCHA (in October 2026 anything before about
BS 2077), so Drik can't be read in bulk, and its pages for those years
would show the convention, not a book. Readings are added by hand from
saved pages:

    python3 research/sources/drik.py add PAGE.html ...

where PAGE.html is a saved nepali-patro.html?solar-date=01/MM/YYYY&geoname-id=1283240.
Each page gives its own month and, through the grid's leading and trailing
cells, the months on either side.

Run from the panchang directory: python3 research/sources/drik.py
"""

import csv
import re
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import margins  # noqa: E402
import panchanga  # noqa: E402
import surya  # noqa: E402

DATA = ROOT / "data"
READINGS = DATA / "drik_month_starts.csv"
URL = "https://www.drikpanchang.com/nepali/calendar/nepali-patro.html?solar-date=01/{month:02d}/{year}&geoname-id=1283240"
# The Sun's upper limb on the horizon, with refraction.
UPPER_LIMB = -50 / 60
CELL = re.compile(r'data-url="[^"]*solar-date=(\d+)/(\d+)/(\d+)" data-cell-date="(\d+)/(\d+)/(\d+)"')


def convention_start(sign: int, jd: float) -> tuple[date, float]:
    """The day Drik's convention gives a plain-SS sankranti at `jd`, and its
    signed distance in pala from the deciding boundary."""
    day = surya.from_julian_day(jd).date()
    rise = surya.sunrise(day, UPPER_LIMB)
    if jd < rise:
        day -= timedelta(days=1)
        rise = surya.sunrise(day, UPPER_LIMB)
    if sign == panchanga.KARKA:
        return day, (jd - rise) * 3600
    dinamana = surya.day_length(day, UPPER_LIMB) / 1440
    boundary = rise + (dinamana if sign == panchanga.MAKARA else 0.5 + dinamana / 2)
    return (day if jd <= boundary else day + timedelta(days=1)), (jd - boundary) * 3600


def convention(bs_year: int) -> list[tuple[date, float]]:
    """(first day, margin) of each month of `bs_year` under Drik's convention."""
    return [convention_start(sign, jd) for sign, jd in margins.crossings(bs_year)]


def readings() -> dict:
    """(year, month) -> Drik's first day, ISO."""
    return {(int(r["bs_year"]), int(r["month"])): r["first_day"] for r in margins.read_csv(READINGS)}


def parse(page: str) -> dict:
    """(year, month) -> first day, from every grid cell of a saved month page."""
    out = {}
    for d, m, y, gd, gm, gy in CELL.findall(page):
        first = (date(int(gy), int(gm), int(gd)) - timedelta(days=int(d) - 1)).isoformat()
        if out.setdefault((int(y), int(m)), first) != first:
            raise ValueError(f"{y}/{m}: cells disagree ({out[(int(y), int(m))]}, {first})")
    return out


def add(paths: list[str]) -> None:
    rows = margins.read_csv(READINGS)
    have = {(int(r["bs_year"]), int(r["month"])): r for r in rows}
    for path in paths:
        page = Path(path).read_text(errors="ignore")
        if "Kathmandu" not in page:
            raise ValueError(f"{path}: not a Kathmandu page")
        for (y, m), first in parse(page).items():
            if (y, m) in have:
                if have[(y, m)]["first_day"] != first:
                    raise ValueError(f"{y}/{m}: {path} says {first}, the file {have[(y, m)]['first_day']}")
                continue
            have[(y, m)] = {"bs_year": y, "month": m, "first_day": first, "url": URL.format(year=y, month=m),
                            "note": f"read {date.today().isoformat()}"}
    with open(READINGS, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["bs_year", "month", "first_day", "url", "note"])
        w.writeheader()
        w.writerows(sorted(have.values(), key=lambda r: (int(r["bs_year"]), int(r["month"]))))


def book_months() -> list[tuple[int, int, str]]:
    """Every month start read from a book, the one that contradicts the model included."""
    out = [(int(r["bs_year"]), int(r["month"]), r["first_day"]) for r in margins.read_csv(DATA / "month_starts_verified.csv")]
    return out + [(y, m, first) for (y, m), (first, _) in margins.BOOK_DISAGREES.items()]


def report() -> None:
    years = {}

    def at(y, m):
        if y not in years:
            years[y] = convention(y)
        return years[y][m - 1]

    seen = readings()
    misses = [(y, m, first, at(y, m)[0]) for (y, m), first in seen.items() if at(y, m)[0].isoformat() != first]
    print(f"Drik's pages: {len(seen)} months read; the convention misses {len(misses)}: {misses}")
    books = book_months()
    against = [(y, m, first, *at(y, m)) for y, m, first in books if at(y, m)[0].isoformat() != first]
    print(f"Books: {len(books)} months; the convention disagrees with {len(against)}:")
    for y, m, first, day, pala in against:
        print(f"  {y} {panchanga.BS_MONTHS[m - 1]:8} book {first}  Drik {day}  {pala:+.1f} pala from its boundary  "
              f"ours {panchanga.month_starts(y)[m - 1]}")
    print("At risk (data/month_start_margins.csv):")
    for r in margins.read_csv(DATA / "month_start_margins.csv"):
        if r["status"] == "at_risk":
            y, m = int(r["bs_year"]), int(r["month"])
            day, pala = at(y, m)
            print(f"  {y} {r['month_name']:8} ours {r['first_day']} ({r['margin_pala']} pala)  "
                  f"Drik convention {day} ({pala:+.1f})  Drik page {seen.get((y, m), '-')}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["add"]:
        add(sys.argv[2:])
    else:
        report()
