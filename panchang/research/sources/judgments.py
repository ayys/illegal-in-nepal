"""Month starts from Supreme Court judgments.

    python3 -I research/sources/judgments.py fetch DIR [FROM [TO]]
    python3 -I research/sources/judgments.py pradhan DIR
    python3 research/sources/judgments.py DIR [DIR ...]

Nepal Kanoon Patrika (<https://nkp.gov.np>) prints the Supreme Court's
judgments in full, from 2014 on, and the Supreme Court's site those of the
Pradhan Nyayalaya, its predecessor, of 2009-2012
(<https://supremecourt.gov.np/pradhanNayalaye/>). A judgment closes "इति सम्वत् २०२७ साल बैशाख
२९ गते रोज ३ शुभम्": रोज is the weekday, 1 for Sunday. A गते and a weekday
fix the weekday of गते १, so each closing line says which day its month began.

`pradhan` saves the Pradhan Nyayalaya's judgments, numbered 1 to about 2,600.
`fetch` saves the index of judgments of each month (the site's search by date
of judgment) and the judgments, one request every 1.5 seconds and stopping if
the site refuses. The second form reads the saved pages and writes
data/month_judgments.csv: one row per distinct (judgment, date), `kind` "closing"
for the line that ends the judgment (with शुभम्) and "quoted" for any other
date with a रोज in its text, and `days_after_ours` the weekday printed less
the one our month start gives, modulo 7.
"""

import csv
import html
import os
import re
import subprocess
import sys
import time
from pathlib import Path

SITE = "https://nkp.gov.np"
ROOT = Path(__file__).resolve().parents[2]
DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
MONTHS = {1: "बैशाख वैशाख वैसाख बैसाख", 2: "जेठ जेष्ठ ज्येष्ठ जेष्ट ज्येष्ट", 3: "असार आषाढ अषाढ आषाढ़ असाढ आसाढ",
          4: "साउन श्रावण श्रावन स्रावण सावन", 5: "भदौ भाद्र भाद्रपद भाद", 6: "असोज आश्विन आश्वीन अश्विन आस्विन आश्विीन आसोज",
          7: "कात्तिक कार्तिक कार्तीक कातिक", 8: "मंसिर मङ्सिर मार्ग मार्गशीर्ष मंसीर मंगसिर", 9: "पुस पूस पुष पौष पौस पूष",
          10: "माघ", 11: "फागुन फाल्गुन फाल्गुण फागुण", 12: "चैत चैत्र"}
NAME = {name: month for month, names in MONTHS.items() for name in names.split()}
N = "[०-९0-9]"
DATE = re.compile(rf"(?<![०-९0-9/।.])((?:२०|20|१९|19)?{N}{{2}}|[०0]{N}{{2}})\s*साल(?:को)?\s*(" + "|".join(sorted(NAME, key=len, reverse=True)) +
                  rf")\s*(?:महिना)?\s*(?:का|को)?\s*({N}{{1,2}})\s*(?:गते|ग\.)?\s*रोज\s*({N})(?!{N})\s*(?:[।.\-–]\s*)?(श[ुू]भ|स[ुू]भ)?")


def get(url: str, out: Path, *args: str) -> str:
    for attempt in range(4):
        code = subprocess.run(["curl", "-s", "-m", "60", "-o", str(out), "-w", "%{http_code}", *args, url],
                              capture_output=True, text=True).stdout
        time.sleep(1.5)
        text = out.read_text("utf8", "replace") if out.exists() else ""
        if "Request Rejected" in text:
            out.unlink()
            sys.exit(f"refused: {url}")
        if code == "200" and len(text) > 5000:
            return text
        time.sleep(5 * (attempt + 1))
    print("failed:", url, code, flush=True)
    return ""


def fetch(directory: Path, first: int, last: int) -> None:
    (directory / "idx").mkdir(parents=True, exist_ok=True)
    (directory / "doc").mkdir(exist_ok=True)
    wanted = set()
    for year in range(first, last + 1):
        for month in range(1, 13):
            out = directory / "idx" / f"{year}_{month:02d}.html"
            text = out.read_text("utf8", "replace") if out.exists() else get(
                f"{SITE}/advance_search/", out, "-G",
                "--data-urlencode", f"faisala_date_from={year}/{month:02d}/01",
                "--data-urlencode", f"faisala_date_to={year}/{month:02d}/32",
                "--data-urlencode", "Submit=खोज्‍नुहोस्")
            wanted |= set(re.findall(r"full_detail/(\d+)", text))
    for ident in sorted(wanted, key=int):
        out = directory / "doc" / f"{ident}.html"
        if not out.exists():
            get(f"{SITE}/full_detail/{ident}", out)


def fetch_pradhan(directory: Path) -> None:
    (directory / "doc").mkdir(parents=True, exist_ok=True)
    for ident in range(1, 2600):
        out = directory / "doc" / f"{ident}.html"
        if not out.exists():
            get(f"https://supremecourt.gov.np/pradhanNayalaye/full_detail/{ident}", out)


def plain(page: str) -> str:
    page = re.sub(r"(?s)<script.*?</script>|<style.*?</style>", "", page)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)).replace("‍", "").replace("‌", ""))


def dates(text: str) -> list:
    """(kind, bs_year, month, gate, weekday as printed) of each date with a रोज."""
    out = []
    for m in DATE.finditer(text):
        digits = m[1].translate(DIGITS)
        year = int(digits) if len(digits) == 4 else int(digits) % 100 + 2000
        gate, day = int(m[3].translate(DIGITS)), int(m[4].translate(DIGITS))
        if 1 <= gate <= 32 and 1 <= day <= 7:
            out.append(("closing" if m[5] else "quoted", year, NAME[m[2]], gate, day))
    return out


def main(directories: list) -> None:
    sys.path.insert(0, str(ROOT))
    import panchanga
    rows = {}
    for directory in directories:
      court = "pradhan" if "pradhan" in directory.name.lower() or directory.name == "pn" else "supreme"
      for path in sorted((directory / "doc").glob("*.html"), key=lambda p: int(p.stem)):
        text = plain(path.read_text("utf8", "replace"))
        for kind, year, month, gate, day in dates(text):
            if not 1975 <= year <= 2083:
                continue
            first = panchanga.month_starts(year)[month - 1]
            ours = ((first.weekday() + 1) + gate - 1) % 7 + 1
            key = court, int(path.stem), year, month, gate, day
            if rows.get(key, ("quoted",))[0] != "closing":
                rows[key] = kind, (day - ours) % 7
    with open(ROOT / "data" / "month_judgments.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow("bs_year month gate weekday days_after_ours kind court judgment".split())
        for (court, ident, year, month, gate, day), (kind, off) in sorted(rows.items(), key=lambda r: (r[0][2:], r[0][:2])):
            w.writerow([year, month, gate, day, off, kind, court, ident])
    print(len(rows), "dates")


if __name__ == "__main__":
    if sys.argv[1] == "pradhan":
        fetch_pradhan(Path(sys.argv[2]))
    elif sys.argv[1] == "fetch":
        fetch(Path(sys.argv[2]), *[int(a) for a in (sys.argv[3:5] or ["2014", "2036"])])
    else:
        main([Path(a) for a in sys.argv[1:]])
