"""Draw the blind re-reading sample of data/month_starts_verified.csv.

    python3 research/sources/blind_sample.py > data/month_starts_blind_sample.csv

Prints only the book, the BS year and month, the PDF page, the source file and
why the row was drawn. `first_day` and `reading` are dropped before anything is
printed, so a reader can open this list without seeing an answer.

100 rows at random (seeded): one from every book, the rest from all rows left.
Then the book-read months whose sankranti stands nearest the era's boundary,
and 2031 माघ, which margins.py keeps in BOOK_DISAGREES.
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
