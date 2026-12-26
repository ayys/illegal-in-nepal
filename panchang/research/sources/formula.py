"""How far can the sankranti eras be replaced by formulas?

    python3 research/sources/formula.py

`panchanga.SANKRANTI_ERAS` holds 61 numbers measured from books (docs/ROADMAP.md,
phase 1). This scores calendars that use fewer: each is run over 1975-2100 and
compared with the months read from books, the months with two or more court
judgments on our day, the lookup tables to 2083, and today's generator.
"""

import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "research" / "sources"), str(ROOT)]
import crossval  # noqa: E402
import panchanga  # noqa: E402

AYANAMSA = 22.7  # degrees, mid 20th century: sidereal to tropical longitude


def udayantara(constant: float, amplitude: float) -> tuple:
    """A constant plus the obliquity part of the equation of time, in ghati."""
    return tuple((constant + amplitude * math.sin(math.radians(2 * (30 * s + AYANAMSA)))) / 60 for s in range(12))


def harmonic(constant: float, x: float, y: float) -> tuple:
    return tuple((constant + x * math.cos(math.radians(30 * s)) + y * math.sin(math.radians(30 * s))) / 60
                 for s in range(12))


def clock(minutes: float, obliquity: float = 24) -> tuple:
    """Nothing fitted: a clock `minutes` behind, and the obliquity part of the
    equation of time from the textbook 24 degrees (10 pala to a degree)."""
    out = []
    for s in range(12):
        lon = math.radians(30 * s + AYANAMSA)
        ra = math.atan2(math.sin(lon) * math.cos(math.radians(obliquity)), math.cos(lon))
        out.append((-2.5 * minutes + 10 * math.degrees((ra - lon + math.pi) % (2 * math.pi) - math.pi)) / 60)
    return tuple(out)


def apogee(degrees: float, constant: float) -> tuple:
    """The SS Sun with its apogee moved from 77 deg 17' to `degrees`, plus a
    constant in pala: how much later each sankranti falls, in ghati."""
    def mean(lon, apsis):
        m = lon
        for _ in range(40):
            sine = math.sin(math.radians(apsis - m))
            m = lon - math.degrees(math.asin((14 - abs(sine) / 3) / 360 * sine))
        return m
    return tuple((constant + (mean(30 * s, degrees) - mean(30 * s, 77.28)) / 0.98560265 * 3600) / 60 for s in range(12))


def add(*terms: tuple) -> tuple:
    return tuple(sum(t) for t in zip(*terms))


NONE = (0.0,) * 12
MODELS = {
    "0 numbers: no offsets": [(1975, NONE)],
    "1 number: -26.8 pala to 2059": [(1975, udayantara(-26.8, 0)), (2060, NONE)],
    "2 numbers: constant and udayantara to 2020, none 2021-2044, constant 2045-2059":
        [(1975, udayantara(-26.9, -25.4)), (2021, NONE), (2045, udayantara(-26.9, 0)), (2060, NONE)],
    "5 numbers: the same, and a first harmonic 2021-2044":
        [(1975, udayantara(-26.9, -25.4)), (2021, harmonic(-45.7, -11.8, -108.8)),
         (2045, udayantara(-26.9, 0)), (2060, NONE)],
    "derived, nothing fitted: 10-minute clock and obliquity 1975-2044, apogee 78 from 2021, clock alone 2045-2059":
        [(1975, clock(10)), (2021, add(apogee(78, 0), clock(10))), (2045, udayantara(-25, 0)), (2060, NONE)],
}


# Months with at least three documents of the time on our day (SOURCES.md).
DOCUMENTED = [(1977, 2), (1977, 7), (1977, 10), (1981, 12), (1989, 8), (2004, 2), (2004, 7)]


def read(name: str) -> list:
    with open(ROOT / "data" / name) as f:
        return list(csv.DictReader(f))


def calendar(eras: list) -> dict:
    kept, panchanga.SANKRANTI_ERAS = panchanga.SANKRANTI_ERAS, eras
    caches = [c for c in vars(panchanga).values() if hasattr(c, "cache_clear")]
    try:
        for c in caches:
            c.cache_clear()
        return {(y, m): d.isoformat() for y in range(1975, 2101)
                for m, d in enumerate(panchanga.month_starts(y)[:12], 1)}
    finally:
        panchanga.SANKRANTI_ERAS = kept
        for c in caches:
            c.cache_clear()


def main() -> None:
    printed = crossval.readings()  # (era, sign) -> [(book, ghati)]
    def key(r):
        return int(r["bs_year"]), int(r["month"])
    margins = {key(r): r for r in read("month_start_margins.csv")}
    book = {key(r): r["first_day"] for r in read("month_starts_verified.csv")}
    agree = {}
    for r in read("month_judgments.csv"):
        agree[key(r)] = agree.get(key(r), 0) + (r["days_after_ours"] == "0")
    now = calendar(panchanga.SANKRANTI_ERAS)
    assert all(now[k] == r["first_day"] for k, r in margins.items())
    for name, eras in {"today": panchanga.SANKRANTI_ERAS, **MODELS}.items():
        got = calendar(eras)
        tables = {c: sum(got[k] not in r[c].split("/") for k, r in margins.items() if r[c] and k[0] < 2084)
                  for c in ("nepali_datetime", "py_nepali")}
        print(name)
        off = [60 * (ghati - next(e[1][sign] for e in reversed(eras) if e[0] <= era))
               for (era, sign), values in printed.items() for _, ghati in values]
        print(f"  printed sankrantis: rms {crossval.rms(off):.1f} pala, worst {max(off, key=abs):+.0f}")
        print("  books missed:", [k for k in book if got[k] != book[k]] or 0, " tables to 2083:", tables)
        print("  judged months lost:", [k for k, n in agree.items() if n >= 2 and got[k] != now[k]] or 0)
        print("  documented months lost:", [k for k in DOCUMENTED if got[k] != now[k]] or 0)
        print("  differs from today:", [k for k in got if got[k] != now[k]] or 0)


if __name__ == "__main__":
    main()
