"""Reading sheets for checking a book's month starts by eye.

    python3 research/sources/sheets.py [--blind] YEAR [OUTDIR [WIDTH [PER_SHEET]]]

Takes the page images of research/oldbooks/h<YEAR>/ (fetch_ocr.sh extracts
them) and stacks the left half of each page, the day table with its गते
column first and its ता. column (Gregorian day, Latin digits) last, three
pages to a sheet. It also prints our predicted month starts, so a reader
looks for the row where गते returns to १ and notes its ता.

With --blind it prints no predictions and never computes them. Use it for any
reading meant to test the generator: a reader who knows the expected day can
see it on a faint page.

Automatic OCR was tried and fails on these scans (photographs with skew,
ruled lines and Devanagari beside Latin digits), so the readings are made
by eye and recorded in data/month_starts_verified.csv with the PDF page.
"""

import os
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

args = [a for a in sys.argv[1:] if a != "--blind"]
blind = "--blind" in sys.argv[1:]
year = int(args[0])
out = Path(args[1] if len(args) > 1 else f"sheets{year}")
# Fraction of the page width to keep: the day table's ता. column is at about
# half the width in most books, at the right edge in some (2060), so pass
# e.g. 1.0 as a third argument for those.
width = float(args[2]) if len(args) > 2 else .52
# Pages to a sheet. The coarse scans (inventory.COARSE: 2016-2029, pages of
# about 700 px) need fewer to a sheet, e.g. 2, and a width of .6 for the
# skewed ones, to keep their digits legible.
per_sheet = int(args[3]) if len(args) > 3 else 3
out.mkdir(parents=True, exist_ok=True)
pages = ROOT / "research" / "oldbooks" / f"h{year}"
files = sorted(f for f in os.listdir(pages) if re.fullmatch(r"i-\d{3}\.(jpg|png)", f))

if not blind:
    import panchanga
    print("predicted:", ", ".join(d.isoformat() for d in panchanga.month_starts(year)))
for k in range(0, len(files), per_sheet):
    crops = []
    for f in files[k:k + per_sheet]:
        im = Image.open(pages / f).convert("RGB")
        w, h = im.size
        if w < h:  # a portrait page: a cover or text, not a fortnight
            continue
        c = im.crop((0, 0, int(w * width), int(h * .82)))
        c = c.resize((1040, int(c.size[1] * 1040 / c.size[0])))
        # PDF page = image index + 1 (pdfimages numbers from 0).
        label = f"{f}  PDF p{int(f.split('-')[1].split('.')[0]) + 1}"
        ImageDraw.Draw(c).rectangle((0, 0, 200, 18), fill="yellow")
        ImageDraw.Draw(c).text((3, 3), label, fill="black")
        crops.append(c)
    if not crops:
        continue
    sheet = Image.new("RGB", (1040, sum(c.size[1] for c in crops)), "white")
    y = 0
    for c in crops:
        sheet.paste(c, (0, y))
        y += c.size[1]
    sheet.save(out / f"{year}_{k:02d}.jpg", quality=90)
print("sheets in", out)
