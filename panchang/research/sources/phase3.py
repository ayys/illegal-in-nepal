"""Phase 3 of the month-start verification (docs/SOURCES.md): for the years
with no book, compare panchanga.month_starts with the online calendars
(research/sources/online.csv, from online.py) and the two Python tables
(research/bscmp/starts.json), and print every disagreement. Then print how
far each sankranti of the table misses sits from its day boundary.

Run from the panchang directory: python3 research/sources/phase3.py
"""

import csv
import json
import sys
from datetime import date, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import panchanga  # noqa: E402
import surya  # noqa: E402

HERE = Path(__file__).resolve().parent
TABLES = json.load(open(ROOT / "research" / "bscmp" / "starts.json"))
MISSES = [(1977, 7), (1989, 8), (2018, 9)]


def online() -> dict:
    return {(int(r["bs_year"]), int(r["month"])): r for r in csv.DictReader(open(HERE / "online.csv"))}


def disagreements() -> None:
    sites = online()
    years = sorted({y for y, _ in sites})
    print(f"{len(years)} years, {len(sites)} months")
    print("year/m   ours        ncal        ashesh      nepali-dt   py-nepali   "
          "prev page ends (ncal, ashesh)   pala from the deciding boundary")
    for (y, m), r in sorted(sites.items()):
        ours = panchanga.month_starts(y)[m - 1]
        nd = date.fromisoformat(TABLES[str(y)]["nd"][m - 1])
        pn = TABLES[str(y)]["pn"] and date.fromisoformat(TABLES[str(y)]["pn"][m - 1])
        ncal, ashesh = date.fromisoformat(r["ncal_first"]), date.fromisoformat(r["ashesh_first"])
        if len({ours, ncal, ashesh, nd} | ({pn} if pn else set())) == 1:
            continue
        # The day after the last गते of each site's previous page: where that page says this month starts.
        prev = sites.get((y, m - 1))
        implied = [str(date.fromisoformat(prev[f"{s}_first"]) + timedelta(days=int(prev[f"{s}_days"])))
                   if prev else "-" for s in ("ncal", "ashesh")]
        print(f"{y}/{m:<2}  {ours}  {ncal}  {ashesh}  {nd}  {str(pn or '-'):10}  "
              f"{implied[0]}  {implied[1]}   {margin(y, *crossing(y, m))}")


def crossing(y: int, m: int) -> tuple[int, float]:
    g = y - 57
    ended, jd = surya.crossings(surya.true_sun, panchanga.SIGN_WIDTH, panchanga._gregorian_jd(g, 4, 1),
                                panchanga._gregorian_jd(g + 1, 4, 30))[m - 1]
    return (ended + 1) % 12, jd


def past_midpoint(y: int, sign: int, jd: float, offsets: tuple) -> tuple[date, float]:
    """Sunrise day holding the shifted sankranti, and pala past that night's
    midpoint. The midpoint is sunrise + 30 ghati + half the dinamana, which
    is the same for any horizon: a lower horizon moves sunrise earlier by as
    much as it lengthens half the day."""
    jd += offsets[sign] / 60
    day = surya.from_julian_day(jd).date()
    rise = surya.sunrise(day, panchanga.book_horizon(y))
    if jd < rise:
        day -= timedelta(days=1)
        rise = surya.sunrise(day, panchanga.book_horizon(y))
    dinamana = surya.day_length(day, panchanga.book_horizon(y)) / 1440
    return day, (jd - rise - 0.5 - dinamana / 2) * 3600


def margin(y: int, sign: int, jd: float) -> str:
    """Pala from the boundary that decides the month (panchanga._month_start):
    sunrise for कर्कट, sunset for मकर, the night midpoint for the rest."""
    offsets = [e for e in panchanga.SANKRANTI_ERAS if e[0] <= y][-1][1]
    if sign not in (panchanga.KARKA, panchanga.MAKARA):
        return f"{past_midpoint(y, sign, jd, offsets)[1]:+.1f} past the midpoint"
    jd += offsets[sign] / 60
    horizon = panchanga.book_horizon(y)
    day = surya.from_julian_day(jd).date()
    rise = surya.sunrise(day, horizon)
    if jd < rise:
        day -= timedelta(days=1)
        rise = surya.sunrise(day, horizon)
    if sign == panchanga.KARKA:
        to_next = surya.sunrise(day + timedelta(days=1), horizon) - jd
        return f"{min(jd - rise, to_next) * 3600:.1f} from sunrise (कर्कट)"
    return f"{(jd - rise - surya.day_length(day, horizon) / 1440) * 3600:+.1f} past sunset (मकर)"


def margins() -> None:
    for y, m in MISSES:
        sign, jd = crossing(y, m)
        era = [e for e in panchanga.SANKRANTI_ERAS if e[0] <= y][-1]
        day, pala = past_midpoint(y, sign, jd, era[1])
        shifted = surya.from_julian_day(jd + era[1][sign] / 60)
        print(f"\n{y}/{m} ({panchanga.SIGNS[sign]}): ours "
              f"{panchanga.month_starts(y)[m - 1]}, era {era[0]} offset {era[1][sign]:+.3f} ghati")
        print(f"  SS sankranti {surya.from_julian_day(jd).astimezone(surya.NST):%Y-%m-%d %H:%M} NST, "
              f"shifted {shifted.astimezone(surya.NST):%H:%M} NST "
              f"({shifted.astimezone(timezone(timedelta(hours=5.5))):%H:%M} IST)")
        print(f"  {pala:+.1f} pala past the night midpoint of {day}; "
              f"the offset would have to be {era[1][sign] - pala / 60:+.3f} ghati or less to flip it")
        for start, offsets in panchanga.SANKRANTI_ERAS:
            _, p = past_midpoint(y, sign, jd, offsets)
            print(f"    with era {start}'s offset {offsets[sign]:+.3f}: {p:+6.1f} pala -> "
                  f"{'next day' if p > 0 else 'same day'}")


if __name__ == "__main__":
    disagreements()
    margins()
