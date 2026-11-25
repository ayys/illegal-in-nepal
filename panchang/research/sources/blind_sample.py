"""Draw the blind re-reading sample of data/month_starts_verified.csv.

    python3 research/sources/blind_sample.py > sample.csv
    python3 research/sources/blind_sample.py 2 > sample2.csv
    python3 research/sources/blind_sample.py 3 > census.csv

Prints only the book, the BS year and month, the PDF page, the source file and
why the row was drawn. `first_day` and `reading` are dropped before anything is
printed, so a reader can open this list without seeing an answer.

100 rows at random (seeded): one from every book, the rest from all rows left.
Then the book-read months whose sankranti stands nearest the era's boundary,
and 2031 माघ, which margins.py keeps in BOOK_DISAGREES. (The first sample was
drawn at commit e474440; run it there to draw the same rows.)

With 2, the second sample: every row of the oldest and coarsest scans, where a
misreading is likeliest, and 100 more at random from the other books, all not
already in data/month_starts_blind.csv. Rows whose reading the sampler's author
had seen while classifying them are left out: those marked inferred or looked
up, all of SEEN_BOOKS (2016, 2022 and 2028 were read from other copies), SEEN.

With 3, the census: every row in neither sample whose reading gives a गते १,
except the rows the blind reader added. `why` says whether the reader had seen
the row's reading before ("census-seen") or not ("census").
Its rows are in month_starts_blind3.csv (200) and month_starts_blind4.csv (289).
"""

import csv
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEED, RANDOM_ROWS, TIGHT = 20261125, 100, 20

with open(ROOT / "data" / "month_starts_verified.csv") as f:
    rows = [{k: r[k] for k in ("bs_year", "month", "book", "pdf_page", "source")} for r in csv.DictReader(f)]
with open(ROOT / "data" / "month_start_margins.csv") as f:
    margin = {(r["bs_year"], r["month"]): abs(float(r["margin_pala"])) for r in csv.DictReader(f) if r["margin_pala"]}


SEEN_BOOKS = {"2016", "2022", "2028", "2056", "2057", "2074", "2075", "2077", "2078", "2079"}
SEEN = {("2045", 3), ("2046", 1), ("2058", 7), ("2058", 8), ("2059", 1), ("2061", 1), ("2062", 1), ("2062", 9),
        ("2063", 1), ("2064", 1), ("2065", 1), ("2066", 1), ("2067", 1), ("2067", 2), ("2068", 1), ("2069", 1),
        ("2071", 1), ("2072", 1), ("2073", 1), ("2073", 7), ("2076", 1), ("2032", 1), ("2033", 1), ("2038", 1),
        ("2040", 1), ("2044", 1), ("2036", 1), ("2037", 1)}


def second():
    hard = {"1986", "1987", "1991", "1997", "2020", "2025", "2029"}
    with open(ROOT / "data" / "month_starts_blind.csv") as f:
        done = {tuple(r[k] for k in ("book", "bs_year", "month", "source")) for r in csv.DictReader(f)}
    with open(ROOT / "data" / "month_starts_verified.csv") as f:
        seen = {tuple(r[k] for k in ("book", "bs_year", "month", "source")) for r in csv.DictReader(f)
                if r["reading"].startswith(("inferred", "गते १ read, day")) or "looked up" in r["reading"]}
    new = {"https://archive.org/details/patra2022", "https://archive.org/details/JebiPatro2028",
           "https://archive.org/details/nepali-patro-2028", "https://eap.bl.uk/archive-file/EAP1485-1-3-45",
           "https://archive.org/download/2078_20211224/2070.pdf"}
    left = [r for r in rows if (r["book"], r["bs_year"], r["month"], r["source"]) not in done | seen
            and r["source"] not in new and r["book"] not in SEEN_BOOKS and (r["bs_year"], int(r["month"])) not in SEEN]
    out = [dict(r, why="hard") for r in left if r["book"] in hard]
    out += [dict(r, why="random2") for r in random.Random(SEED + 1).sample([r for r in left if r["book"] not in hard], 100)]
    out.sort(key=lambda r: (r["book"], r["source"], int(r["bs_year"]), int(r["month"])))
    w = csv.DictWriter(sys.stdout, ["book", "bs_year", "month", "pdf_page", "why", "source"], lineterminator="\n")
    w.writeheader()
    w.writerows(out)


def census():
    done = set()
    for name in ("month_starts_blind.csv", "month_starts_blind2.csv"):
        with open(ROOT / "data" / name) as f:
            done |= {tuple(r[k] for k in ("book", "bs_year", "month", "source")) for r in csv.DictReader(f)}
    own = {"https://archive.org/details/patra2022", "https://archive.org/details/JebiPatro2028",
           "https://archive.org/details/nepali-patro-2028", "https://eap.bl.uk/archive-file/EAP1485-1-3-45",
           "https://archive.org/download/2078_20211224/2070.pdf"}
    with open(ROOT / "data" / "month_starts_verified.csv") as f:
        out = []
        for r in csv.DictReader(f):
            if tuple(r[k] for k in ("book", "bs_year", "month", "source")) in done or r["source"] in own:
                continue
            if r["reading"].startswith(("inferred", "गते १ read, day")) or r["book"] == "1991":
                continue
            seen = (r["book"] in SEEN_BOOKS or (r["bs_year"], int(r["month"])) in SEEN or "looked up" in r["reading"]
                    or "re-read blind" in r["reading"])
            out.append({**{k: r[k] for k in ("book", "bs_year", "month", "pdf_page", "source")},
                        "why": "census-seen" if seen else "census"})
    out.sort(key=lambda r: (r["book"], r["source"], int(r["bs_year"]), int(r["month"])))
    w = csv.DictWriter(sys.stdout, ["book", "bs_year", "month", "pdf_page", "why", "source"], lineterminator="\n")
    w.writeheader()
    w.writerows(out)


if sys.argv[1:] == ["3"]:
    census()
    sys.exit()

if sys.argv[1:] == ["2"]:
    second()
    sys.exit()

rng = random.Random(SEED)
books = defaultdict(list)
for i, r in enumerate(rows):
    books[r["book"], r["source"]].append(i)
chosen = {rng.choice(v): "random" for v in books.values()}
rest = [i for i in range(len(rows)) if i not in chosen]
chosen.update((i, "random") for i in rng.sample(rest, RANDOM_ROWS - len(chosen)))

# The tightest months: one reading each, the month's own book first.
tight = sorted((i for i, r in enumerate(rows) if (r["bs_year"], r["month"]) in margin),
               key=lambda i: (margin[rows[i]["bs_year"], rows[i]["month"]], rows[i]["book"] != rows[i]["bs_year"]))
seen = set()
for i in tight:
    key = rows[i]["bs_year"], rows[i]["month"]
    if key in seen:
        continue
    if len(seen) == TIGHT:
        break
    seen.add(key)
    chosen[i] = "random+tight" if i in chosen else "tight"

out = [dict(rows[i], why=w) for i, w in chosen.items()]
out.append({"bs_year": "2031", "month": "10", "book": "2031", "pdf_page": "", "why": "disagrees",
            "source": next(r["source"] for r in rows if r["book"] == "2031")})
out.sort(key=lambda r: (r["book"], r["source"], int(r["bs_year"]), int(r["month"])))
w = csv.DictWriter(sys.stdout, ["book", "bs_year", "month", "pdf_page", "why", "source"], lineterminator="\n")
w.writeheader()
w.writerows(out)
