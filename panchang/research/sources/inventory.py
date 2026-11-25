"""Build data/sources.csv: every source found for the month starts of BS
1975-2083, one row per (year, source), and print the coverage by year.

Phase 1 of the month-start verification (docs/SOURCES.md, "Month-start
coverage"). Kinds, best first:
  committee  the Nepal Panchang Nirnayak Vikas Samiti's own book (from 2077)
  printed    a printed almanac (archive.org, EAP, other uploads)
  handwritten  a handwritten almanac (EAP1485)
  online     a website that prints each month with its Gregorian dates
  table      a hand-maintained lookup table (Python libraries)
A book is the evidence that counts; online calendars and tables are
witnesses of unknown provenance, and several copy one another.

Run from the panchang directory: python3 research/sources/inventory.py
"""

import csv
import os
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# The scans are gitignored and may live only in the main checkout: set OLDBOOKS there.
OLDBOOKS = Path(os.environ.get("OLDBOOKS", ROOT / "research" / "oldbooks"))
OUT = ROOT / "data" / "sources.csv"
FIRST, LAST = 1975, 2083

rows = []


def add(year, kind, source, url, status, readable, note=""):
    rows.append({"bs_year": year, "kind": kind, "source": source, "url": url,
                 "status": status, "readable": readable, "note": note})


# ---- The committee's books ----------------------------------------------------
add(2082, "committee", "राष्ट्रिय पञ्चाङ्ग 2082", "https://giwmscdnone.gov.np/media/pages/files/npnbs_2082_ussfian.pdf",
    "local", "yes", "read in detail (test_panchanga); month starts read")
add(2083, "committee", "राष्ट्रिय पञ्चाङ्ग 2083 (FORMAT-2083-A)",
    "https://giwmscdnone.gov.np/media/pages/files/FORMAT-2083-A_7f75xmb.pdf", "local", "yes", "read in detail; month starts read")

# ---- archive.org "Nepali patro collection" (item 2081_20240828) ---------------
COLLECTION = [2016, 2020, 2022, 2025, 2028, 2029, 2031, 2032, 2033] + list(range(2035, 2070)) + list(range(2071, 2080))
# Scans too coarse to read pala (docs/SOURCES.md); गते and dates may still read.
COARSE = {2016, 2020, 2022, 2025, 2028, 2029}
SANKRANTIS_READ = {2031, 2032, 2033, 2035, 2038, 2039, 2040, 2041, 2042, 2043, 2044, 2045, 2046, 2051, 2058, 2059,
                   2060, 2061, 2062, 2063, 2065, 2066, 2067, 2068, 2069, 2071, 2072, 2073, 2076}
for y in COLLECTION:
    local = (OLDBOOKS / f"{y}.pdf").exists()
    readable = "coarse" if y in COARSE else ("yes" if y in SANKRANTIS_READ or y == 2064 else "unchecked")
    note = "sankrantis read" if y in SANKRANTIS_READ else ""
    add(y, "printed", "archive.org Nepali patro collection", f"https://archive.org/download/2081_20240828/{y}.pdf",
        "local" if local else "online", readable, note)
add(2081, "printed", "archive.org: सूर्य पञ्चाङ्ग सजिलो पात्रो 2081",
    "https://archive.org/download/2081_20240828/सूर्य_पञ्चाङ्ग_विक्रम_संवत्_2081२०८१_सजिलो_पात्रो.pdf",
    "local", "yes", "private almanac; month starts read")

# The same uploader's other item: 2070, which the collection lacks; its copies of
# the other years are byte for byte the same files.
add(2070, "printed", "archive.org: पञ्चाङ्ग (item 2078_20211224)", "https://archive.org/download/2078_20211224/2070.pdf",
    "local", "yes", "sankrantis and month starts read")

# ---- Other archive.org uploads ------------------------------------------------
OTHER_IA = [
    (1997, "BikramSamvat1997", "Bikram Samvat 1997"),
    (2016, "2016_20260123", "Himal panchanga 2016"),
    (2020, "2020_20260123", "nepali 2020"),
    (2022, "patra2022", "जेबी पात्रो 2022"),
    (2028, "nepali-patro-2028", "Nepali Patro 2028 Panchanga"),
    (2028, "JebiPatro2028", "जेबी पात्रो 2028"),
    (2028, "JebiPatroBS2028", "जेबी पात्रो 2028 (second copy)"),
    (2073, "Nepali-Panchanga-2073", "तोयनाथ पञ्चाङ्ग 2073"),
    (2075, "surya-panchanga-bs-2075", "सूर्य पञ्चाङ्ग 2075"),
    (2075, "toyanath-panchanga-2075", "तोयनाथ पञ्चाङ्ग 2075"),
    (2076, "surya-panchanga-bs-2076", "सूर्य पञ्चाङ्ग 2076"),
    (2077, "surya-panchanga-bs-2077", "सूर्य पञ्चाङ्ग 2077"),
    (2077, "patro_2077", "patro 2077"),
    (2078, "surya-panchanga-bs-2078", "सूर्य पञ्चाङ्ग 2078"),
    (2078, "nsu-calendar-patro-2078-nepal-sanskrit-university", "Nepal Sanskrit University calendar 2078"),
    (2078, "2078_20211224", "पञ्चाङ्ग 2078"),
    (2079, "surya-panchang-2079", "सूर्य पञ्चाङ्ग 2079"),
    (2079, "Toyanath-Panchanga-2079", "तोयनाथ पञ्चाङ्ग 2079"),
    (2080, "surya-panchanga-2080-vs", "तोयनाथ/सूर्य/हिमाल पञ्चाङ्ग 2080"),
    (2081, "Nepali-panchanga-2081-vs", "तोयनाथ/सूर्य/हिमाल पञ्चाङ्ग 2081"),
    (2082, "NepaliPanchanga2082", "Nepali Panchanga 2082 collection"),
]
# Downloaded to research/oldbooks/ia<YEAR> and their month starts read.
IA_READ = {"patra2022": "month starts read",
           "JebiPatro2028": "month starts read",
           "nepali-patro-2028": "sankrantis and month starts read",
           "BikramSamvat1997": "month starts read (to फाल्गुन; the scan ends there)",
           "surya-panchanga-2080-vs": "month starts read from the सूर्य पञ्चाङ्ग",
           "Nepali-panchanga-2081-vs": "month starts read from the तोयनाथ पञ्चाङ्ग"}
for y, ident, title in OTHER_IA:
    note = "; ".join(n for n in ("private almanac" if y >= 2073 else "", IA_READ.get(ident, "")) if n)
    add(y, "printed", f"archive.org: {title}", f"https://archive.org/details/{ident}",
        "local" if ident in IA_READ else "online", "yes" if ident in IA_READ else "unchecked", note)

# ---- British Library EAP1485 ---------------------------------------------------
# Catalogue from research/oldbooks/eap1485.txt (a crawl of the IIIF manifests).
# eap.bl.uk now answers scripts with a bot challenge, so files not already on
# disk need downloading by hand in a browser.
EAP = [
    (1975, "EAP1485-1-3-8", "विसं १९७५ को पात्रो", "handwritten"),
    (1976, "EAP1485-1-3-76", "विसं १९७६ को पात्रो (शाके १८४१, प्रजापति)", "handwritten"),
    (1978, "EAP1485-1-3-72", "विसं १९७८ को पात्रो (शाके १८४३, श्रीमुख)", "handwritten"),
    (1982, "EAP1485-1-11-35", "विसं १९८२ को पात्रो (शाके १८४७, ईश्वर)", "handwritten"),
    (1983, "EAP1485-1-8-12", "विसं १९८३ को पात्रो", "handwritten"),
    (1986, "EAP1485-1-3-127", "पात्रो (छापा)", "printed"),
    (1986, "EAP1485-1-3-87", "विसं १९८६ को पात्रो, with a horoscope (Muradabad)", "handwritten"),
    (1987, "EAP1485-1-6-123", "पात्रो (छापा)", "printed"),
    (1988, "EAP1485-1-3-83", "विसं १९८८ को पात्रो (शाके १८५३, स्वभानु)", "handwritten"),
    (1989, "EAP1485-1-4-16", "विसं १९८९ को पात्रो (शाके १८५४, तारण)", "handwritten"),
    (1990, "EAP1485-1-8-9", "विसं १९९० को पात्रो", "handwritten"),
    (1991, "EAP1485-1-1-95", "पात्रो (cover: श्रीशाके १८५६ श्रीसम्वत् १९९१)", "handwritten"),
    (1994, "EAP1485-1-3-90", "विसं १९९४ को पात्रो (शाके १८५९, विरोधी)", "handwritten"),
    (1995, "EAP1485-1-3-77", "पात्रो", "printed"),
    (1995, "EAP1485-1-11-34", "विसं १९९५ को पात्रो (fragment)", "handwritten"),
    (1998, "EAP1485-1-5-185", "विसं १९९८ को पात्रो (शाके १८६३, जय)", "handwritten"),
    (1999, "EAP1485-1-3-13", "विसं १९९९ को पात्रो", "handwritten"),
    (2001, "EAP1485-1-3-9", "विसं २००१ को पात्रो", "handwritten"),
    (2009, "EAP1485-1-6-122", "विसं २००९ को छापा पात्रो (front matter only)", "printed"),
    (2016, "EAP1485-1-3-45", "विसं २०१६ को छाया पात्रो", "printed"),
]
FAR_WEST = "far-western Nepal (about 81° E), not Kathmandu: docs/SOURCES.md"
EAP_NOTES = {"EAP1485-1-3-127": "sankrantis and month starts read; दिनमान fits Kathmandu",
             "EAP1485-1-6-123": "sankrantis and month starts read; दिनमान fits Kathmandu",
             "EAP1485-1-3-77": "computed for far-western Nepal (~81° E), not Kathmandu",
             "EAP1485-1-3-45": "sankrantis read; दिनमान fits Kathmandu",
             "EAP1485-1-1-95": "booklet, भदौ to चैत; month starts read; दिनमान fits Kathmandu's latitude; no sankranti times",
             "EAP1485-1-6-122": "मकर, कुम्भ, मीन read from the year's forecast; they fit Kathmandu and the 2005 era; no day tables",
             "EAP1485-1-3-9": "दिनमान far-western; its sankrantis are up to 10 ghati off every era: another reckoning",
             "EAP1485-1-5-185": "all 12 month starts read; " + FAR_WEST,
             "EAP1485-1-4-16": "मंसिर and पुस read, 1989 मंसिर a day before Kathmandu's; " + FAR_WEST,
             "EAP1485-1-11-35": "prints 1981 चैत from गते १३, a day before Kathmandu's; " + FAR_WEST,
             "EAP1485-1-3-83": "मिथुन, कर्क read; " + FAR_WEST,
             "EAP1485-1-8-9": "मिथुन read; " + FAR_WEST,
             "EAP1485-1-3-76": "कर्क read; " + FAR_WEST}
# Roll tippanis in the same hand and format whose कर्क, or one page's दिनमान, was checked but not read through.
EAP_NOTES.update({p: "dated; not read through; " + FAR_WEST for p in
                  ("EAP1485-1-3-8", "EAP1485-1-3-72", "EAP1485-1-8-12", "EAP1485-1-3-90", "EAP1485-1-11-34", "EAP1485-1-3-13")})
for y, pid, title, kind in EAP:
    short = pid.replace("EAP1485-", "")
    local = (OLDBOOKS / "eap" / short).exists() or pid in ("EAP1485-1-3-127", "EAP1485-1-3-77", "EAP1485-1-3-45")
    note = EAP_NOTES.get(pid, "")
    readable = "yes" if note and "far-western" not in note and "another reckoning" not in note else (
        "other place" if note else "unchecked")
    if pid == "EAP1485-1-6-122":
        readable = "no day tables"
    add(y, kind, f"EAP1485: {title}", f"https://eap.bl.uk/archive-file/{pid}", "local" if local else "listed", readable, note)

# Dated by their title lines and the British Library's catalogue, outside 1975-2083:
# 1-11-23 (1970, शाके १८३५, क्रोधन) and 1-3-86 (1973, शाके १८३८), on disk; 1-3-73 (1936),
# 1-3-74 and 1-5-117 (1965), 1-3-75 and 1-3-88 (1960), 1-3-84 (1939), 1-3-89 and 1-4-12
# (1963), 1-4-14 (1968) and 1-5-197 (1945), listed. Undated still, listed only:
UNDATED_LOCAL = []
UNDATED_LISTED = ["1-1-91", "1-3-82", "1-3-85", "1-5-39", "1-9-125"]
undated = [(p, "local") for p in UNDATED_LOCAL] + [(p, "listed") for p in UNDATED_LISTED]

# ---- Online calendars and tables ---------------------------------------------------
for y in range(FIRST, LAST + 1):
    add(y, "online", "nepali-calendar.com", f"https://nepali-calendar.com/{y}/Baishakh", "online", "yes",
        "same data as ashesh.com.np (identical tithis)")
    add(y, "online", "ashesh.com.np", f"https://www.ashesh.com.np/nepali-calendar/?year={y}&month=Baishakh",
        "online", "yes", "same data as nepali-calendar.com")
    add(y, "table", "nepali-datetime (Python)", "https://pypi.org/project/nepali-datetime/", "local", "yes")
    if y >= 2000:
        add(y, "table", "py-nepali (Python)", "https://pypi.org/project/nepali/", "local", "yes")

# Drik Panchang computes every year (plain Surya Siddhanta, upper-limb sunrise;
# research/sources/drik.py), so it is a witness to a convention, not to a book.
# Its older years sit behind a reCAPTCHA (before about 2077, October 2026).
drik_read = {int(r["bs_year"]) for r in csv.DictReader(open(ROOT / "data" / "drik_month_starts.csv"))}
for y in range(FIRST, LAST + 1):
    add(y, "online", "drikpanchang.com (Kathmandu)",
        f"https://www.drikpanchang.com/nepali/calendar/nepali-patro.html?solar-date=01/01/{y}&geoname-id=1283240",
        "online", "yes" if y in drik_read or y >= 2078 else "reCAPTCHA",
        "computed: plain SS, upper-limb sunrise (drik.py)" + ("; read, data/drik_month_starts.csv" if y in drik_read else ""))

# ---- Write and summarise ------------------------------------------------------------
rows.sort(key=lambda r: (r["bs_year"], ["committee", "printed", "handwritten", "online", "table"].index(r["kind"]), r["source"]))
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["bs_year", "kind", "source", "url", "status", "readable", "note"])
    w.writeheader()
    w.writerows(rows)

by_year = defaultdict(list)
for r in rows:
    by_year[r["bs_year"]].append(r)
grades = {}
for y in range(FIRST, LAST + 1):
    kinds = {r["kind"] for r in by_year[y]}
    if "committee" in kinds:
        grades[y] = "committee book"
    elif "printed" in kinds:
        grades[y] = "printed book"
    elif "handwritten" in kinds:
        grades[y] = "handwritten only"
    else:
        grades[y] = "online/table only"
summary = defaultdict(list)
for y, g in grades.items():
    summary[g].append(y)


def spans(years):
    out, start = [], None
    for y in years + [None]:
        if start is None:
            start = prev = y
        elif y is not None and y == prev + 1:
            prev = y
        else:
            out.append(f"{start}" if start == prev else f"{start}-{prev}")
            start = prev = y
    return ", ".join(o for o in out if o != "None")


print(f"{len(rows)} rows -> {OUT.relative_to(ROOT)}")
for g in ("committee book", "printed book", "handwritten only", "online/table only"):
    print(f"{g:18s} {len(summary[g]):3d} years: {spans(summary[g])}")
print(f"undated EAP1485 almanacs: {len(UNDATED_LOCAL)} on disk, {len(UNDATED_LISTED)} listed only")
