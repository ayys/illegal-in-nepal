"""How safe is each month start? For every BS month of 1975-2100, how far its
sankranti sits from the boundary that decides its day (panchanga._month_start),
compared with how far our sankranti can be from the book's. Writes
data/month_start_margins.csv; the summary and the at-risk list are in
docs/SOURCES.md ("Month-start margins"), and test_month_start_margins holds
the generator to it.

The error bound (BOUND_PALA) comes from every printed sankranti we have:
  - the 237 readings in data/book_sankrantis.csv (books 1986-2076): ours
    minus book is at most 4.0 pala (2031 मकर), rms 1.1;
  - the 2083 committee book's five sign entries (test_panchanga.SUN_PADAS),
    printed to the minute: within 0.4 minutes (1 pala).
To that add how far the boundary itself can be off: the books' दिनमान
differs from ours by up to 3.2 pala (CALIBRATION.md §3.1), which moves
sunset by as much and the night midpoint by half. 4.0 + 3.2 = 7.2 pala,
times 1.5 for safety: 11 pala, 4.4 minutes.

That bound holds where a book fixes the era. A year between two books of
different eras (1988-2015, 2017-2019, 2021) could follow either, so each
month there is also computed with both eras' offsets; a month whose day
depends on that is at risk whatever its margin. Books read for their
sankrantis but not modelled by any era (data/book_sankrantis_other.csv: the
1997 book, its own table, up to 39 pala off the 1975 era) count as a
neighbour too, with their own offsets. So is a month a book contradicts,
or one every witness puts on another day.

The 1997 book shows that a book of those years could follow a table of its
own. So in every year before 2022 with no book of known era, a month no book
was read for is also at risk ("table") if its day moves under any table seen
before the 2021 one (the 1975, 2005 and 2017 eras, the 1997 book), or under
one with every sign up to SLACK_PALA from any of them. 2021's own table is
left out: the 2020 and 2022 books bracket it.

The drik column is Drik Panchang's Nepali Patro for Kathmandu
(data/drik_month_starts.csv). It is listed but not counted as a witness:
Drik computes plain Surya Siddhanta with an upper-limb sunrise, so it
departs from the books wherever their era offsets or their horizon decide
the day (research/sources/drik.py; docs/SOURCES.md, "Drik Panchang").

Run from the panchang directory: python3 research/sources/margins.py
"""

import csv
import json
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import panchanga  # noqa: E402
import surya  # noqa: E402

DATA = ROOT / "data"
HERE = Path(__file__).resolve().parent
FIRST, LAST = 1975, 2100
BOUND_PALA = 11
# The most the 1997 book differs from the 1975 era in any sign (CALIBRATION.md §3.5).
SLACK_PALA = 39
# Read from a book and contradicted by it (docs/VERIFICATION.md, "A book
# against the model: 2031 माघ"); not in month_starts_verified.csv. Six Supreme
# Court judgments of that month have the generator's Jan 14 (SOURCES.md,
# "Court judgments"), so the book is the outlier.
BOOK_DISAGREES = {(2031, 10): ("1975-01-15", "2031 book p22: पौष गते ३० on Jan 14, माघ 1 on Jan 15")}


def read_csv(path: Path) -> list[dict]:
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def other_tables() -> dict:
    """Book year -> its own per-sign offsets, for the books in
    book_sankrantis_other.csv. A sign the book doesn't print takes its
    year's era offset."""
    out = {}
    for r in read_csv(DATA / "book_sankrantis_other.csv"):
        y, sign = int(r["bs_year"]), int(r["sign"])
        g = y - 57
        start = panchanga._gregorian_jd(g, 4, 1)
        _, jd = surya.crossings(surya.true_sun, panchanga.SIGN_WIDTH, start, start + 370)[sign]
        day = date.fromisoformat(r["sunrise_day"])
        printed = (int(r["ghati"]) * 60 + int(r["pala"])) / 3600
        table = out.setdefault(f"{y} book", list(offsets(era_of(y))))
        table[sign] = (surya.sunrise(day, panchanga.book_horizon(y)) + printed - jd) * 60
    return {k: tuple(v) for k, v in out.items()}


def era_of(bs_year: int) -> int:
    starts = [e[0] for e in panchanga.SANKRANTI_ERAS]
    return max([y for y in starts if y <= bs_year] or starts[:1])


def offsets(era) -> tuple:
    """An era's offsets, or an unmodelled book's ("1997 book")."""
    if isinstance(era, str):
        return OTHER[era]
    return dict(panchanga.SANKRANTI_ERAS)[era]


def sankranti_books() -> set[int]:
    """Years whose book's sankrantis we have read, so whose era is known."""
    return {int(r["book"]) for r in read_csv(DATA / "book_sankrantis.csv")} | {2082, 2083}


def candidate_eras(bs_year: int, books: set[int]) -> list:
    """The eras a year could follow: those of the nearest read books on
    either side, an unmodelled book standing for its own table. One era
    unless they differ."""
    if bs_year in books:
        return [era_of(bs_year)]
    other = {int(k.split()[0]) for k in OTHER}
    near = []
    for side in ([y for y in books | other if y < bs_year], [y for y in books | other if y > bs_year]):
        if side:
            near.append(max(side) if side[0] < bs_year else min(side))
    eras = {f"{y} book" if y in other else era_of(y) for y in near}
    return sorted(eras | {era_of(bs_year)}, key=str)


def crossings(bs_year: int) -> list[tuple[int, float]]:
    """(sign entered, unshifted jd) for the 12 sankrantis that open the months
    of `bs_year`, as panchanga.month_starts finds them."""
    g = bs_year - 57
    found = surya.crossings(surya.true_sun, panchanga.SIGN_WIDTH,
                            panchanga._gregorian_jd(g, 4, 1), panchanga._gregorian_jd(g + 1, 4, 30))[:12]
    return [((ended + 1) % 12, jd) for ended, jd in found]


def day_and_margin(bs_year: int, sign: int, jd: float, era: int) -> tuple[date, str, float]:
    """The day `_month_start` gives the sankranti under `era`'s offsets, the
    nearer of the two boundaries around it, and the signed distance in pala
    (negative: before the boundary, so the earlier day)."""
    horizon = panchanga.book_horizon(bs_year)
    jd += offsets(era)[sign] / 60
    day = surya.from_julian_day(jd).date()
    if jd < surya.sunrise(day, horizon):
        day -= timedelta(days=1)

    def edge(d: date) -> float:
        rise = surya.sunrise(d, horizon)
        if sign == panchanga.KARKA:
            return rise
        dinamana = surya.day_length(d, horizon) / 1440
        return rise + (dinamana if sign == panchanga.MAKARA else 0.5 + dinamana / 2)

    if sign == panchanga.KARKA:
        kind, edges = "sunrise", [edge(day), edge(day + timedelta(days=1))]
        start = day
    else:
        kind = "sunset" if sign == panchanga.MAKARA else "night midpoint"
        edges = [edge(day - timedelta(days=1)), edge(day)]
        start = day if jd <= edges[1] else day + timedelta(days=1)
    nearest = min(edges, key=lambda e: abs(jd - e))
    return start, kind, (jd - nearest) * 3600


OTHER = {}


def any_table(bs_year: int, sign: int, jd: float) -> set[date]:
    """The days the sankranti falls on under every table seen before the 2021
    one, as read and with the sign moved SLACK_PALA either way."""
    tables = [1975, 2005, 2017] + sorted(OTHER)
    return {panchanga._month_start(bs_year, sign, jd + (offsets(e)[sign] - offsets(era_of(bs_year))[sign]
                                                        + s * SLACK_PALA / 60) / 60)
            for e in tables for s in (-1, 0, 1)}


def witnesses() -> dict:
    """(year, month) -> every source's first day, as ISO strings."""
    out = {}

    def put(key, name, value):
        out.setdefault(key, {})[name] = value

    for r in read_csv(DATA / "month_starts_verified.csv"):
        key = (int(r["bs_year"]), int(r["month"]))
        put(key, "book", f"{r['first_day']} ({r['book']} p{r['pdf_page']})")
    for key, (first, reading) in BOOK_DISAGREES.items():
        put(key, "book", f"{first} ({reading})")
    for r in read_csv(DATA / "month_starts.csv"):
        put((int(r["bs_year"]), int(r["month"])), "documented", r["first_day"])
    for r in read_csv(HERE / "online.csv"):
        key = (int(r["bs_year"]), int(r["month"]))
        sites = {r["ncal_first"], r["ashesh_first"]}
        put(key, "online", "/".join(sorted(sites)))
    tables = json.load(open(ROOT / "research" / "bscmp" / "starts.json"))
    for y, t in tables.items():
        for name, key in (("nepali_datetime", "nd"), ("py_nepali", "pn")):
            for m, first in enumerate(t[key] or [], 1):
                if m <= 12:
                    put((int(y), m), name, first)
    return out


def books_to_read() -> dict:
    """Year -> the books of that year we know of but have not read for month starts."""
    out = {}
    for r in read_csv(DATA / "sources.csv"):
        if r["kind"] in ("committee", "printed", "handwritten"):
            out.setdefault(int(r["bs_year"]), []).append(r["url"])
    return out


def evidence(first: str, seen: dict) -> str:
    """What the sources say about a month generated as `first`."""
    if "book" in seen:
        return "book confirms" if seen["book"].startswith(first) else "book disagrees"
    others = [v for k, v in seen.items() if k != "book"]
    dates = {d for v in others for d in v.split("/")}
    if not others:
        return "none"
    if dates == {first}:
        return "witnesses agree"
    if first in dates:
        return "witnesses split"
    return "witnesses disagree"


def judgments() -> dict:
    """(year, month) -> "agree/dated": of the Supreme Court and Pradhan
    Nyayalaya judgments dated in that month by गते and weekday
    (data/month_judgments.csv, research/sources/judgments.py), how many give
    our weekday. Listed, not graded: about 1 in 20 is misprinted."""
    out = {}
    for r in read_csv(DATA / "month_judgments.csv"):
        key = (int(r["bs_year"]), int(r["month"]))
        agree, total = out.get(key, (0, 0))
        out[key] = (agree + (r["days_after_ours"] == "0"), total + 1)
    return {k: f"{a}/{n}" for k, (a, n) in out.items()}


def rows() -> list[dict]:
    OTHER.update(other_tables())
    court = judgments()
    books = sankranti_books()
    seen_all = witnesses()
    drik = {(int(r["bs_year"]), int(r["month"])): r["first_day"] for r in read_csv(DATA / "drik_month_starts.csv")}
    sources = books_to_read()
    out = []
    for y in range(FIRST, LAST + 1):
        generated = panchanga.month_starts(y)
        for m, (sign, jd) in enumerate(crossings(y), 1):
            era = era_of(y)
            first, kind, pala = day_and_margin(y, sign, jd, era)
            assert first == generated[m - 1], (y, m, first, generated[m - 1])
            others = {e: day_and_margin(y, sign, jd, e)[0] for e in candidate_eras(y, books)}
            reasons = []
            if abs(pala) <= BOUND_PALA:
                reasons.append("margin")
            if len(set(others.values())) > 1:
                reasons.append("era")
            if (y, m) in BOOK_DISAGREES:
                reasons.append("book")
            seen = seen_all.get((y, m), {})
            if y < 2022 and y not in books and "book" not in seen and any_table(y, sign, jd) != {first}:
                reasons.append("table")
            if evidence(first.isoformat(), seen) == "witnesses disagree":
                reasons.append("witnesses")
            settle = ""
            if reasons and "book" not in seen:
                settle = " ".join(sources.get(y, [])) or ("the committee's book" if y > 2083 else "no book found")
            out.append({
                "bs_year": y, "month": m, "month_name": panchanga.BS_MONTHS[m - 1],
                "sign": panchanga.SIGNS[sign], "first_day": first.isoformat(), "era": era,
                "boundary": kind, "margin_pala": f"{pala:+.1f}", "margin_min": f"{pala / 2.5:+.1f}",
                "era_dates": "" if len(others) == 1 else " ".join(f"{e}:{d.isoformat()}" for e, d in others.items()),
                "status": "at_risk" if reasons else "certain", "reason": ";".join(reasons),
                "evidence": evidence(first.isoformat(), seen) if reasons else "",
                "book": seen.get("book", ""), "online": seen.get("online", ""),
                "nepali_datetime": seen.get("nepali_datetime", ""), "py_nepali": seen.get("py_nepali", ""),
                "documented": seen.get("documented", ""), "drik": drik.get((y, m), ""),
                "judgments": court.get((y, m), ""), "settle_with": settle,
            })
    return out


if __name__ == "__main__":
    table = rows()
    with open(DATA / "month_start_margins.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(table[0]))
        writer.writeheader()
        writer.writerows(table)
    risky = [r for r in table if r["status"] == "at_risk"]
    print(f"{len(table) - len(risky)} of {len(table)} certain (bound {BOUND_PALA} pala); {len(risky)} at risk")
    for r in risky:
        print(f"{r['bs_year']} {r['month_name']:8} {r['first_day']} {r['sign']:7} {r['margin_pala']:>7} pala "
              f"from {r['boundary']:15} {r['reason']:12} {r['evidence']:18} {r['era_dates']}")
