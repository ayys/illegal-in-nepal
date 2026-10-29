"""The ग्रहचार rail and the राशि प्रवेश box against the 2083 book.

data/book_rail.csv: every planet line of the rail, read off 2083 pp2-27
(PDF page = book page; the Sun's lines are in test_panchanga):
  https://giwmscdnone.gov.np/media/pages/files/FORMAT-2083-A_7f75xmb.pdf
`kind` is pada (Mars, Jupiter, Saturn, Rahu), nakshatra or sign (Mercury,
Venus), abhijit, station (वक्री/मार्गी) or heliacal (उदय/अस्त, not computed
yet); `detail` is what the line names, `again` the पुनः of a re-entry.
"""

import csv
import unittest
from datetime import date, datetime, timedelta
from pathlib import Path

import ketaki
import panchanga
import render
import surya

DATA = Path(__file__).resolve().parent / "data" / "book_rail.csv"
DATA_2082 = Path(__file__).resolve().parent / "data" / "book_heliacal_2082.csv"

# The rail's times follow the स्पष्ट ग्रह values, so a planet off by a few
# arc-seconds is off by (arc-seconds / its speed) in time: Mars near its
# January 2027 station moves 3′ a day. Allowed: POSITION arc-seconds at the
# planet's speed that day, and at least MINUTES (2 for Mars to Saturn: the
# book rounds its own way, 155 of 164 lines are within one minute). The
# tightest: Venus entering कन्या on 2026-11-08, 8 minutes at 1.1″ a minute,
# a week after inferior conjunction. (30″ before docs/CALIBRATION.md §10.)
POSITION = 10
MINUTES = {}
# The book's own Mars runs 40.2′ a day from 2026-09-05 to 09-13 (2083 pp12-13)
# against Ketaki's 37.3′, 26′ ahead by 09-13, then jumps back on 09-16: a
# daily motion carried forward and corrected. Its rail lines there inherit it.
BOOK_ANOMALIES = {(12, "mars", "पुनर्वसु|2"), (13, "mars", "पुनर्वसु|3")}
# उदय/अस्त the arcs don't reproduce: ours − book, in days. The book's Mercury
# arcs around one superior conjunction are 14° (pp3, 5), around others
# 9.4°/14.75° (pp11, 13) and 12.5°/8.9° (pp19, 21). Pinned so a change to
# HELIACAL_ARCS shows. Six are a whole number of days off within 10 minutes
# (Jupiter p10 within 20): the book times them as we do and dates them some
# other way (docs/CALIBRATION.md §9).
HELIACAL_OPEN = {(9, "jupiter"): -1.102, (10, "jupiter"): 4.987, (9, "mercury"): -1.084, (11, "mercury"): -5.003,
                 (13, "mercury"): -1.003, (19, "mercury"): -3.006, (21, "mercury"): 7.996, (24, "mercury"): -2.002,
                 (15, "venus"): 4.671, (16, "venus"): 1.532}
# The seven the arcs reproduce: ours is 0-4 minutes before the book's clock.
HELIACAL_MINUTES = 5
# The 2082 book's 20 उदय/अस्त (data/book_heliacal_2082.csv, read off its rail,
# pp4-26): ours − book, in days. None is within an hour: that book's arcs are
# neither these nor any other constant (Mercury's retrograde पश्चिम अस्त at
# 13.1-13.9°, Venus at superior conjunction at 5.4° and 5.7°), and no offset
# but Mercury's p4 and p16 (−1.02, +1.03) is near a whole day.
HELIACAL_2082 = {(4, "mercury"): -1.020, (6, "mercury"): -1.688, (6, "jupiter"): -2.526, (7, "jupiter"): 4.255,
                 (8, "mercury"): 0.814, (10, "mercury"): -1.627, (11, "mercury"): -3.165, (13, "mercury"): 0.497,
                 (16, "mars"): 0.537, (16, "mercury"): 1.034, (17, "mercury"): -2.898, (18, "venus"): -19.380,
                 (19, "mercury"): -1.525, (21, "venus"): 18.450, (22, "mercury"): 5.837, (23, "mercury"): 0.884,
                 (24, "mercury"): -4.204, (24, "saturn"): 0.541, (25, "mars"): 3.366, (26, "saturn"): -0.066}
# वक्री/मार्गी: ours − book, minutes. The turn read off the स्पष्ट ग्रह table
# (ketaki.station: each daily step at the middle of its sunrises, the motion
# linear between them) is within 4 hours for 11 of 13, rms 213 minutes; the
# turn of the tables themselves, where a केन्द्र crosses a 10° row, was 431
# (docs/CALIBRATION.md §8).
STATIONS = {(7, "mercury"): 193, (9, "mercury"): 169, (10, "saturn"): -237, (14, "venus"): -105,
            (15, "mercury"): -236, (17, "venus"): 241, (17, "mercury"): -234, (18, "saturn"): 135,
            (19, "jupiter"): 209, (21, "mars"): -407, (23, "mercury"): 182, (24, "mercury"): 41,
            (26, "mars"): 158}
# The 2082 book's stations (read off its rail, pp8-25): date and clock as
# printed, ours − book in minutes. Saturn and Mercury's March 2026 मार्गी are
# within 4 hours; the other Mercury lines are 0.6-2.5 days after the turn the
# book's own rows show (p8: retrograde from 07-17, "२ बक्री बुध १५:४०" on
# 07-18), and Jupiter barely moves (0.001′ a day), so its turn is ill-defined.
STATIONS_2082 = [
    ("2025-07-18", "15:40", "mercury", "वक्री", -1940), ("2025-07-18", "10:18", "saturn", "वक्री", -188),
    ("2025-08-12", "13:25", "mercury", "मार्गी", -171), ("2025-11-11", "17:50", "mercury", "वक्री", -3103),
    ("2025-11-14", "15:44", "jupiter", "वक्री", -837), ("2025-11-30", "25:18", "mercury", "मार्गी", -3551),
    ("2025-11-23", "12:33", "saturn", "मार्गी", -32), ("2026-02-26", "15:50", "mercury", "वक्री", -866),
    ("2026-03-15", "18:10", "jupiter", "मार्गी", -869), ("2026-03-20", "27:30", "mercury", "मार्गी", -197),
]

BOXES = {
    2: "१सू.१", 3: "१७बु.१, ६शु.२", 4: "१सू.२, २८मं.१, ३१बु.२, ३०शु.३", 5: "१५बु.३",
    6: "१सू.३, १८बृ.४, २४शु.४", 8: "२०बु.३, १९शु.५", 9: "१सू.४", 10: "१८मं.३, २०बु.४, १५शु.६",
    11: "१सू.५, ६बु.५", 12: "२२बु.६, १७शु.७", 13: "१सू.६, २मं.४, ९बु.७", 15: "१सू.७",
    16: "१२बृ.५, २२शु.६", 17: "१सू.८, २६मं.५, २६शु.७", 19: "१सू.९, ७बु.९", 23: "१सू.११", 26: "२२बु.१२",
    24: "११बु.१०, १२शु.१०", 25: "१सू.१२, २५मं.४, २६बु.११, ७शु.११",
}
# Where the book's box disagrees with its own rail: p18 "१७बु.८" against the
# rail's "१६ वृश्चिकमा बुध"; p21 and p22 leave out Mercury's and Jupiter's
# entries that their rails print; p20 "१७सू.८" for the rail's "१७ वृश्चिकमा शुक्र".
BOXES_DIFFERENT = {18: "१७बु.८, १९रा.१०के.४", 20: "१७सू.८", 21: "३०सू.१०", 22: "१४बु.११, १५शु.९"}

# The kundali on each page, as printed: each planet's sign, 1 = मेष (2083,
# 21 pages read; a planet missing was illegible). The book has no Moon.
KUNDALIS = {
    3: {"sun": 1, "venus": 2, "mars": 12, "mercury": 12, "saturn": 12, "rahu": 11, "jupiter": 3, "ketu": 5},
    4: {"sun": 1, "mercury": 1, "venus": 2, "mars": 12, "saturn": 12, "rahu": 11, "jupiter": 3, "ketu": 5},
    6: {"sun": 2, "mercury": 3, "venus": 3, "mars": 1, "saturn": 12, "rahu": 11, "jupiter": 4, "ketu": 5},
    7: {"sun": 3, "mercury": 3, "jupiter": 4, "venus": 4, "ketu": 5, "mars": 1, "saturn": 12, "rahu": 11},
    9: {"sun": 4, "jupiter": 4, "venus": 5, "ketu": 5, "mercury": 3, "mars": 2, "saturn": 12, "rahu": 11},
    10: {"sun": 4, "jupiter": 4, "ketu": 5, "mars": 3, "mercury": 3, "venus": 6},
    11: {"sun": 5, "ketu": 5, "venus": 6, "mercury": 4, "jupiter": 4, "mars": 3},
    12: {"sun": 5, "mercury": 5, "ketu": 5, "venus": 6, "jupiter": 4, "mars": 3, "rahu": 11, "saturn": 12},
    13: {"sun": 5, "ketu": 5, "mercury": 6, "venus": 7, "jupiter": 4, "mars": 3, "rahu": 11, "saturn": 12},
    14: {"sun": 6, "mercury": 7, "venus": 7, "ketu": 5, "mars": 4, "jupiter": 4, "saturn": 12, "rahu": 11},
    15: {"sun": 6, "mercury": 7, "venus": 7, "ketu": 5, "mars": 4, "jupiter": 4, "saturn": 12, "rahu": 11},
    16: {"sun": 7, "mercury": 7, "venus": 7, "mars": 4, "jupiter": 4, "rahu": 11, "saturn": 12},
    17: {"sun": 8, "mercury": 7, "venus": 7, "mars": 5, "jupiter": 5, "ketu": 5, "rahu": 11, "saturn": 12},
    18: {"sun": 8, "mercury": 7, "venus": 7, "mars": 5, "jupiter": 5, "ketu": 5, "rahu": 11, "saturn": 12},
    19: {"sun": 8, "mercury": 8, "venus": 7, "mars": 5, "jupiter": 5, "ketu": 4, "rahu": 10, "saturn": 12},
    20: {"sun": 9, "mercury": 9, "venus": 7, "mars": 5, "jupiter": 5, "ketu": 4, "rahu": 10, "saturn": 12},
    21: {"sun": 9, "mercury": 10, "rahu": 10, "venus": 8, "saturn": 12, "mars": 5, "jupiter": 5, "ketu": 4},
    22: {"sun": 10, "mercury": 10, "rahu": 10, "jupiter": 4, "ketu": 4, "mars": 5, "saturn": 12},
    23: {"sun": 10, "rahu": 10, "mercury": 11, "venus": 9, "saturn": 12},
    24: {"sun": 11, "mercury": 11, "saturn": 12, "rahu": 10, "venus": 9, "mars": 5},
    26: {"sun": 12, "saturn": 12, "mercury": 11, "venus": 11, "rahu": 10, "mars": 4, "jupiter": 4, "ketu": 4},
}
# Charts no single moment of ours reproduces: a planet changes sign in the
# fortnight and the book draws it at one end. p16 Jupiter, still in Cancer
# (enters Leo Oct 29, ours Oct 31), and p24 Mercury and Venus, still in
# Aquarius and Sagittarius (both enter Capricorn Feb 24, ours Feb 26), are at
# the start; p17 the Sun, already in Scorpio (enters Nov 17, ours Nov 15), at
# the end.
KUNDALI_DIFFERENT = {16: {"jupiter"}, 17: {"sun"}, 24: {"mercury", "venus"}}


def describe(entry: dict) -> tuple[str, str]:
    if "heliacal" in entry:
        return "heliacal", f"{entry['side']}|{entry['heliacal']}"
    if "station" in entry:
        return "station", entry["station"]
    if entry["body"] in ("mercury", "venus"):
        if entry.get("abhijit"):
            return "abhijit", entry["abhijit"]
        if entry.get("nakshatra"):
            return "nakshatra", entry["nakshatra"] + (f"|{entry['enters']}" if entry.get("enters") else "")
        return "sign", entry["enters"]
    return "pada", f"{entry['nakshatra']}|{entry['pada']}" + (f"|{entry['enters']}" if entry.get("enters") else "")


class RailTest(unittest.TestCase):
    @staticmethod
    def speed(body: str, day: date) -> float:
        """Arc-seconds a minute, from the day's स्पष्ट ग्रह to the next's."""
        a, b = panchanga._planet_longitude(body, day), panchanga._planet_longitude(body, day + timedelta(days=1))
        return max(abs((b - a + 180) % 360 - 180) * 3600 / 1440, 1e-6)

    @classmethod
    def setUpClass(cls):
        cls.pages = {p["page"]: p for p in panchanga.year(2083)}
        cls.pages_2082 = {p["page"]: p for p in panchanga.year(2082)}
        with open(DATA, newline="") as f:
            cls.lines = list(csv.DictReader(f))
        with open(DATA_2082, newline="") as f:
            cls.lines_2082 = list(csv.DictReader(f))

    def test_every_line(self):
        for line in self.lines:
            page = int(line["page"])
            if (page, line["body"], line["detail"]) in BOOK_ANOMALIES:
                continue
            if line["kind"] == "heliacal" and (page, line["body"]) in HELIACAL_OPEN:
                continue
            with self.subTest(page=page, gate=line["gate"], body=line["body"], detail=line["detail"]):
                # A planet at its station barely moves, so the turn by the
                # tables can fall either side of a sunrise, even onto the
                # next page.
                nearby = (page - 1, page, page + 1) if line["kind"] in ("station", "heliacal") else (page,)
                found = [(row, e) for p in nearby if p in self.pages for row in self.pages[p]["rows"]
                         for e in row["planet_events"]
                         if e["body"] == line["body"] and describe(e) == (line["kind"], line["detail"])
                         and bool(e.get("again")) == (line["again"] == "1")]
                if line["kind"] == "station":
                    self.assertTrue(found)
                    continue
                if line["kind"] == "heliacal":
                    # Within minutes of the book's moment, which may be on the next page.
                    hours, minutes = map(int, line["clock"].split(":"))
                    printed = next(r for r in self.pages[page]["rows"] if r["gate"] == int(line["gate"]))
                    midnight = datetime.fromisoformat(f"{printed['date']}T00:00:00+05:45")
                    gap = min(abs((datetime.fromisoformat(e["at"]) - midnight).total_seconds() / 60 - (hours * 60 + minutes))
                              for _, e in found)
                    self.assertLessEqual(gap, HELIACAL_MINUTES)
                    continue
                self.assertEqual(len(found), 1)
                row, entry = found[0]
                self.assertEqual(row["gate"], int(line["gate"]))
                hours, minutes = map(int, line["clock"].split(":"))
                ours = entry["clock"][0] * 60 + entry["clock"][1]
                speed = self.speed(line["body"], date.fromisoformat(row["date"]))
                allowed = max(MINUTES.get(line["body"], 2), POSITION / speed)
                self.assertLessEqual(abs(ours - (hours * 60 + minutes)), allowed)

    def offset(self, line: dict, pages: dict | None = None) -> tuple[float, dict]:
        """(ours − book in minutes, our entry) for a station or उदय/अस्त line."""
        pages = pages or self.pages
        page, gate = int(line["page"]), int(line["gate"])
        row = next(r for r in pages[page]["rows"] if r["gate"] == gate)
        hours, minutes = map(int, line["clock"].split(":"))
        printed = datetime.fromisoformat(f"{row['date']}T00:00:00+05:45") + timedelta(hours=hours, minutes=minutes)
        ours = [e for p in pages.values() for r in p["rows"] for e in r["planet_events"]
                if e["body"] == line["body"] and describe(e) == (line["kind"], line["detail"])]
        gaps = [((datetime.fromisoformat(e["at"]) - printed).total_seconds() / 60, e) for e in ours]
        return min(gaps, key=lambda g: abs(g[0]))

    def test_stations(self):
        printed = [l for l in self.lines if l["kind"] == "station"]
        self.assertEqual(len(printed), len(STATIONS))
        matched = []
        for line in printed:
            with self.subTest(page=line["page"], body=line["body"]):
                gap, entry = self.offset(line)
                self.assertLessEqual(abs(gap - STATIONS[int(line["page"]), line["body"]]), 15)
                matched.append(id(entry))
        # And no turn the book doesn't print.
        ours = [id(e) for p in self.pages.values() for r in p["rows"] for e in r["planet_events"] if "station" in e]
        self.assertEqual(sorted(ours), sorted(matched))

    def test_stations_2082(self):
        ours = [e for p in self.pages_2082.values() for r in p["rows"] for e in r["planet_events"] if "station" in e]
        self.assertEqual(len(ours), len(STATIONS_2082))
        for day, clock, body, kind, expected in STATIONS_2082:
            with self.subTest(day=day, body=body):
                hours, minutes = map(int, clock.split(":"))
                printed = datetime.fromisoformat(f"{day}T00:00:00+05:45") + timedelta(hours=hours, minutes=minutes)
                gap = min(((datetime.fromisoformat(e["at"]) - printed).total_seconds() / 60 for e in ours
                           if e["body"] == body and e["station"] == kind), key=abs)
                self.assertLessEqual(abs(gap - expected), 15)

    def test_station_rule(self):
        # ketaki.station on its own: Saturn's step from 2026-12-05 to 12-06 is
        # −0.41′ after −1.48′ and before +0.28′, so no turn at 12-05's sunrise;
        # it turns मार्गी between the two mid-days, at the 12-06 sunrise's side.
        self.assertIsNone(ketaki.station("saturn", date(2026, 12, 5)))
        jd, kind = ketaki.station("saturn", date(2026, 12, 6))
        self.assertEqual(kind, "मार्गी")
        self.assertTrue(ketaki.sunrise(date(2026, 12, 5)) < jd < ketaki.sunrise(date(2026, 12, 7)))
        # Linear between the mid-days: −0.41 / (−0.41 − 0.28) of the way on.
        first = (ketaki.sunrise(date(2026, 12, 5)) + ketaki.sunrise(date(2026, 12, 6))) / 2
        self.assertAlmostEqual((jd - first) * 1440, 0.593 * 1440, delta=10)

    def test_heliacal_offsets(self):
        matched = []
        for line in (l for l in self.lines if l["kind"] == "heliacal"):
            key = (int(line["page"]), line["body"])
            with self.subTest(page=key[0], body=key[1]):
                gap, entry = self.offset(line)
                expected = HELIACAL_OPEN.get(key, 0) * 1440
                self.assertLessEqual(abs(gap - expected), 10 if key in HELIACAL_OPEN else HELIACAL_MINUTES)
                matched.append(id(entry))
        # And none the book doesn't print (Mars at its 2027-02-19 opposition
        # once came out as an अस्त, from the ±180° wrap).
        ours = [id(e) for p in self.pages.values() for r in p["rows"] for e in r["planet_events"] if "heliacal" in e]
        self.assertEqual(sorted(ours), sorted(matched))

    def test_heliacal_2082(self):
        self.assertEqual(len(self.lines_2082), len(HELIACAL_2082))
        matched = []
        for line in self.lines_2082:
            key = (int(line["page"]), line["body"])
            with self.subTest(page=key[0], body=key[1]):
                gap, entry = self.offset(line, self.pages_2082)
                self.assertLessEqual(abs(gap - HELIACAL_2082[key] * 1440), 10)
                matched.append(id(entry))
        ours = [id(e) for p in self.pages_2082.values() for r in p["rows"] for e in r["planet_events"]
                if "heliacal" in e]
        self.assertEqual(sorted(ours), sorted(matched))
        # The book spells them "२२ मङ्गल पश्चिममा अस्त" (p16), "९ मङ्गल पूर्वमा उदय" (p25).
        self.assertIn("मङ्गल पश्चिममा अस्त", render.rail(self.pages_2082[16]["rows"]))
        self.assertIn("मङ्गल पूर्वमा उदय", render.rail(self.pages_2082[25]["rows"]))

    def test_heliacal_timing(self):
        # 2083 p17 "२४ बुध पूर्वमा उदय १०:४२": Mercury retrograde reaches 12°
        # west of the Sun at 10:39 by ketaki.table_longitude. Linear between
        # the sunrises it came out at 11:29. With the planets' sunrise from
        # Ketaki's Sun (CALIBRATION §10) it is 10:37, 5 minutes early.
        [entry] = [e for r in self.pages[17]["rows"] for e in r["planet_events"]
                   if "heliacal" in e and e["body"] == "mercury"]
        self.assertEqual(entry["at"][:10], "2026-11-10")
        self.assertLessEqual(abs(entry["clock"][0] * 60 + entry["clock"][1] - (10 * 60 + 42)), 5)
        jd = surya.julian_day(datetime.fromisoformat(entry["at"]))
        elongation = (ketaki.table_longitude("mercury", jd) - surya.true_sun(jd) + 180) % 360 - 180
        self.assertAlmostEqual(elongation, -12, delta=1e-4)

    def test_heliacal_arcs(self):
        # The कालांश of SS 9.6-9.9: Jupiter 11°, Saturn 15°, Mars 17°, Venus
        # 10° direct and 8° retrograde, Mercury 14° and 12°.
        self.assertEqual(panchanga.HELIACAL_ARCS,
                         {"mars": (17, 17), "mercury": (14, 12), "jupiter": (11, 11), "venus": (10, 8), "saturn": (15, 15)})

    def test_rail_minutes(self):
        # Mars to Saturn timed by ketaki.table_longitude, राहु linearly from
        # the geometric sunrise: 155 of 164 lines within a minute, 101 exact
        # (145 and 78 with the SS Sun's sunrise and Venus's apogee moving
        # backward, docs/CALIBRATION.md §10). Linear between geometric
        # sunrises for all, 17.
        within = exact = 0
        for line in self.lines:
            page = int(line["page"])
            if line["kind"] in ("station", "heliacal") \
                    or (page, line["body"], line["detail"]) in BOOK_ANOMALIES:
                continue
            [(row, entry)] = [(row, e) for row in self.pages[page]["rows"] for e in row["planet_events"]
                              if e["body"] == line["body"] and describe(e) == (line["kind"], line["detail"])
                              and bool(e.get("again")) == (line["again"] == "1")]
            hours, minutes = map(int, line["clock"].split(":"))
            gap = abs(entry["clock"][0] * 60 + entry["clock"][1] - (hours * 60 + minutes))
            within += gap <= 1
            exact += gap == 0
        self.assertGreaterEqual(within, 155)
        self.assertGreaterEqual(exact, 101)

    def test_boxes(self):
        for page, printed in BOXES.items():
            with self.subTest(page=page):
                self.assertEqual(render.rashi_pravesh(self.pages[page]["header"]["sign_entries"]), printed)

    def test_box_differences_still_differ(self):
        for page, printed in BOXES_DIFFERENT.items():
            with self.subTest(page=page):
                self.assertNotEqual(render.rashi_pravesh(self.pages[page]["header"]["sign_entries"]), printed)

    def test_status_boxes(self):
        # 2083 pp2 and 27.
        for page, printed in ((2, "मं.मा.उ., बु.मा.उ., बृ.मा.उ., शु.मा.उ., शं.मा.उ."),
                              (27, "मं.मा.उ., बु.मा.उ., बृ.व.उ., शु.मा.उ., शं.मा.अ.")):
            with self.subTest(page=page):
                self.assertIn(printed, render.status_box(self.pages[page]["header"]["planet_status"]))

    def test_kundali(self):
        for page, printed in KUNDALIS.items():
            with self.subTest(page=page):
                signs = self.pages[page]["header"]["kundali"]["signs"]
                wrong = {body for body, sign in printed.items() if signs[body] + 1 != sign}
                self.assertEqual(wrong, KUNDALI_DIFFERENT.get(page, set()))

    def test_rail_text(self):
        # The wording, against lines as printed.
        rows = {r["gate"]: r for r in self.pages[21]["rows"]}
        texts = [render.rail_text(gate, e) for gate, row in rows.items() for e in row["planet_events"] if "station" not in e]
        for printed in ("२५ मकरमा बुध", "२९ अभिजितमा बुध", "१ श्रवणमा बुध", "२ अभिजितत्याग बुध",
                        "३ ज्येष्ठामा शुक्र", "२८ पू.फा. २ मा मंगल", "२ पुनःपू.फा. १ मा मंगल"):
            with self.subTest(line=printed):
                self.assertTrue(any(t.startswith(printed) for t in texts))


if __name__ == "__main__":
    unittest.main()
