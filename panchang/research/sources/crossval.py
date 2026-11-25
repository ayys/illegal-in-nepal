"""Does the month-start model predict books it was not fitted to? margins.py's
error bound and the era offsets come from the same printed sankrantis, so
each book is left out in turn, its era's offsets are refitted from the era's
other books alone (the mean reading per sign, as
test_era_offsets_are_the_books_mean has it), and the book's sankrantis and
month starts are predicted. 2045-2062 is one shape with one step of
SHAPE_STEP between its eras, so their books predict each other. From 2063
nothing is fitted, so nothing is refitted. A sign no other book of the era
prints can't be predicted and is counted apart. The era boundaries and the
day rules are not refitted.

What it found is in docs/SOURCES.md, "Held-out books".

Run from the panchang directory: python3 research/sources/crossval.py
"""

import math
from collections import Counter, defaultdict
from datetime import date

import margins
import panchanga
import surya

# 2045-2059 is the 2060-2062 shape less this many ghati (CALIBRATION.md §3.2).
SHAPE_STEP = 0.43


def raw(row: dict) -> float:
    """A printed sankranti less our unshifted one, in ghati."""
    y, sign = int(row["bs_year"]), int(row["sign"])
    jd = dict(margins.crossings(y))[sign]
    day = date.fromisoformat(row["sunrise_day"])
    printed = (int(row["ghati"]) * 60 + int(row["pala"])) / 3600
    return (surya.sunrise(day, panchanga.book_horizon(y)) + printed - jd) * 60


def readings() -> dict:
    """(era, sign) -> [(book, ghati)] for every sankranti a book prints."""
    out = defaultdict(list)
    for r in margins.read_csv(margins.DATA / "book_sankrantis.csv"):
        out[margins.era_of(int(r["bs_year"])), int(r["sign"])].append((int(r["book"]), raw(r)))
    return out


def refitted(era: int, sign: int, book: int, seen: dict) -> float | None:
    """The era's offset for `sign` without `book`; None if no other book prints it."""
    if era >= 2063:
        return 0.0
    others = [v for b, v in seen.get((era, sign), []) if b != book]
    if era in (2045, 2060):
        twin, step = (2060, -SHAPE_STEP) if era == 2045 else (2045, SHAPE_STEP)
        others += [v + step for b, v in seen.get((twin, sign), []) if b != book]
    return sum(others) / len(others) if others else None


def start(bs_year: int, sign: int, jd: float, ghati: float) -> date:
    """The day `_month_start` gives under an offset of `ghati`."""
    return panchanga._month_start(bs_year, sign, jd + (ghati - offset(bs_year, sign)) / 60)


def offset(bs_year: int, sign: int) -> float:
    return panchanga._sankranti_shift(bs_year, sign) * 60


def book_months() -> dict:
    """(bs_year, month) -> (book, first day), 2031 माघ included."""
    out = {}
    for r in margins.read_csv(margins.DATA / "month_starts_verified.csv"):
        out[int(r["bs_year"]), int(r["month"])] = (int(r["book"]), r["first_day"])
    for (y, m), (first, _) in margins.BOOK_DISAGREES.items():
        out[y, m] = (y, first)
    return out


def held_out() -> tuple[list, list, list]:
    """(sankranti residuals, months, months not predictable)."""
    seen = readings()
    residuals = []
    for (era, sign), values in seen.items():
        for book, value in values:
            fit = refitted(era, sign, book, seen)
            if fit is not None:
                residuals.append((era, book, sign, (fit - value) * 60))
    months, blank = [], []
    for (y, m), (book, first) in sorted(book_months().items()):
        sign, jd = margins.crossings(y)[m - 1]
        fit = refitted(margins.era_of(y), sign, book, seen)
        if fit is None:
            blank.append((y, m))
            continue
        _, _, pala = margins.day_and_margin(y, sign, jd, margins.era_of(y))
        months.append((y, m, start(y, sign, jd, fit).isoformat(), first, pala, book))
    return residuals, months, blank


def rms(values: list) -> float:
    return math.sqrt(sum(v * v for v in values) / len(values))


if __name__ == "__main__":
    residuals, months, blank = held_out()
    fitted = [r for r in residuals if r[0] < 2063]
    print(f"held-out sankrantis: {len(residuals)}; of fitted eras {len(fitted)}, rms {rms([r[3] for r in fitted]):.2f}, "
          f"worst {max(fitted, key=lambda r: abs(r[3]))}")
    for era in sorted({r[0] for r in residuals}):
        v = [r[3] for r in residuals if r[0] == era]
        print(f"  era {era}: n={len(v)} rms {rms(v):.2f} worst {max(v, key=abs):+.1f} pala")
    wrong = [r for r in months if r[2] != r[3]]
    print(f"held-out months: {len(months)} predicted, {len(wrong)} wrong; {len(blank)} not predictable")
    for r in wrong:
        print("  ", r)
    for limit in (11, 20, 40, 60, 120):
        near = [r for r in months if abs(r[4]) <= limit]
        print(f"  within {limit:3} pala of the boundary: {len(near)}, wrong {sum(r[2] != r[3] for r in near)}")
    print("  not predictable, by year:", dict(Counter(y for y, _ in blank)))
