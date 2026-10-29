"""Mars to Saturn (ketaki.py) against Ketaki's worked example and the books.

data/book_planets.csv holds the स्पष्ट ग्रह the 2082 and 2083 books print at
Kathmandu sunrise, each with its book and PDF page:
  2082  https://giwmscdnone.gov.np/media/pages/files/npnbs_2082_ussfian.pdf
  2083  https://giwmscdnone.gov.np/media/pages/files/FORMAT-2083-A_7f75xmb.pdf
`hand` rows are read off the page: all five planets on 2083 p21, Mercury on
2082 pp6-8 and 12. `ocr` rows are cells two independent OCR passes read the same
(research/planets/book-ocr/), less 20 that are more than 15′ off, gross
misreads of a sign or degree digit.
"""

import csv
import statistics
import unittest
from datetime import date
from pathlib import Path

import ketaki
import surya

DATA = Path(__file__).resolve().parent / "data" / "book_planets.csv"


def degrees(text: str) -> float:
    sign, degree, minute, second = map(int, text.split(":"))
    return sign * 30 + degree + minute / 60 + second / 3600


def seconds(a: float, b: float) -> float:
    return ((a - b + 180) % 360 - 180) * 3600


def residuals(source: str) -> dict[str, list[tuple[str, float]]]:
    out: dict[str, list[tuple[str, float]]] = {}
    with open(DATA, newline="") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        if row["source"] != source:
            continue
        day = date.fromisoformat(row["date"])
        out.setdefault(row["body"], []).append(
            (row["date"], seconds(degrees(row["longitude"]),
                                  ketaki.rahu_of_day(day) if row["body"] == "rahu" else ketaki.at_sunrise(row["body"], day))))
    return out


class WorkedExampleTest(unittest.TestCase):
    # Ketaki p158-159: Shaka 1815 चैत्र शुक्ल १५ (1893-04-01), ahargana 5477,
    # Bagalkot mean morning (on the Ujjain meridian, so the epoch moment).
    jd = ketaki.EPOCH + 5477

    def setUp(self):
        # Ketaki counts the कर्ष year from चैत्र, the books from the Mesha
        # sankranti; the example is Ketaki's.
        self.solar_shaka = ketaki.solar_shaka
        ketaki.solar_shaka = ketaki.shaka

    def tearDown(self):
        ketaki.solar_shaka = self.solar_shaka

    def test_mean_longitudes(self):
        for body, printed in (("mars", "1:29:19:37"), ("mercury", "4:26:14:0"), ("venus", "11:0:19:50")):
            with self.subTest(body=body):
                self.assertLessEqual(abs(seconds(ketaki.mean(body, self.jd), degrees(printed))), 1)

    def test_heliocentric(self):
        # मन्दस्पष्ट, p158-159; Mercury's row in the commentary's example is
        # the series, ours the verse (12″ apart).
        for body, printed in (("mars", "2:9:5:31"), ("mercury", "5:18:47:50"), ("jupiter", "0:13:5:50"),
                              ("venus", "10:29:48:14"), ("saturn", "5:17:19:20")):
            with self.subTest(body=body):
                self.assertLessEqual(abs(seconds(ketaki.heliocentric(body, self.jd)[0], degrees(printed))), 20)

    def test_rahu(self):
        # p58: 5477 days of राहु motion, "राहोर्मध्यमा गतिः" 2:9:45:9; with the
        # क्षेपक 9:27:37, the mean राहु 0:7:22:9 (before the books' offset).
        mean = ketaki.rahu(self.jd) - ketaki.RAHU_OFFSET
        self.assertLessEqual(abs(seconds(mean, degrees("0:7:22:9"))), 1)

    def test_karsha(self):
        jupiter, saturn = ketaki.karsha(self.jd)
        self.assertAlmostEqual(jupiter * 60, 15 + 51 / 60, delta=0.02)
        self.assertAlmostEqual(saturn * 60, -(39 + 39 / 60), delta=0.02)

    def test_shaka(self):
        self.assertEqual(ketaki.shaka(self.jd), 1815)
        self.assertEqual(ketaki.shaka(surya.sunrise(date(2026, 3, 18))), 1947)
        self.assertEqual(ketaki.shaka(surya.sunrise(date(2026, 3, 20))), 1948)

    def test_books_karsha_year(self):
        # The books' कर्ष turns with the BS year on बैशाख 1, not at चैत्र शुक्ल
        # प्रतिपदा: 2083 p27 (2027-04-07 to -13 the old year) and p2 (2026-04-14,
        # बैशाख 1, the new year before that day's 12:04 Mesha sankranti).
        self.assertEqual(self.solar_shaka(surya.sunrise(date(2026, 4, 13))), 1947)
        self.assertEqual(self.solar_shaka(surya.sunrise(date(2026, 4, 14))), 1948)
        self.assertEqual(self.solar_shaka(surya.sunrise(date(2027, 4, 7))), 1948)
        self.assertEqual(self.solar_shaka(surya.sunrise(date(2027, 4, 13))), 1948)
        self.assertEqual(self.solar_shaka(surya.sunrise(date(2027, 4, 15))), 1949)


class BookTest(unittest.TestCase):
    # Hand-read values, arc-seconds: the books print whole seconds.
    TOLERANCE = 2

    def test_hand_read(self):
        for body, values in residuals("hand").items():
            for day, error in values:
                with self.subTest(body=body, day=day):
                    self.assertLessEqual(abs(error), self.TOLERANCE)

    def test_ocr(self):
        # (median, 90th percentile) bounds, arc-seconds, over two years.
        bounds = {"saturn": (0.5, 1), "jupiter": (0.5, 1), "mars": (0.5, 1), "venus": (0.5, 1), "mercury": (0.5, 1), "rahu": (0.5, 1)}
        for body, values in residuals("ocr").items():
            errors = sorted(abs(e) for _, e in values)
            with self.subTest(body=body, n=len(errors)):
                self.assertGreater(len(errors), 300)
                self.assertLessEqual(statistics.median(errors), bounds[body][0])
                self.assertLessEqual(errors[int(len(errors) * 0.9)], bounds[body][1])
                if body == "venus":
                    # Near inferior conjunction too, where the शीघ्र row is
                    # 2.36 times steeper than the planet (25.5″ before
                    # docs/CALIBRATION.md §10).
                    self.assertLessEqual(errors[-1], 4)
                if body in ("jupiter", "saturn"):
                    # Every one within the printing's rounding (the कर्ष year,
                    # ketaki.solar_shaka).
                    self.assertLessEqual(errors[-1], 1)


class InferiorConjunctionTest(unittest.TestCase):
    # 2083 p16, read off the page: Venus three days after inferior
    # conjunction, 15″ below the SS Sun's sunrise and the backward apogee.
    PRINTED = {date(2026, 10, 27): "6:5:30:39", date(2026, 10, 28): "6:5:5:2",
               date(2026, 10, 29): "6:4:39:30", date(2026, 10, 30): "6:4:14:5"}

    def test_venus_p16(self):
        for day, printed in self.PRINTED.items():
            with self.subTest(day=day):
                self.assertLessEqual(abs(seconds(degrees(printed), ketaki.at_sunrise("venus", day))), 3)

    def test_apogee_moves_forward(self):
        # Ketaki p52 has Venus's apogee move backward; the books' moves
        # forward, 28.5″ a चक्र like the text's rate.
        self.assertEqual(ketaki.APOGEE_PER_CYCLE["venus"], 28.5)
        self.assertGreater(ketaki.apogee("venus", surya.sunrise(date(2026, 10, 24))), ketaki.APOGEE_AT_EPOCH["venus"])

    def test_sunrise_with_ketaki_sun(self):
        # Later than the SS Sun's sunrise without refraction by about
        # 1.3 sin k minutes: k near 270° in April, near 110° in October.
        def minutes(day):
            return (ketaki.sunrise(day) - surya.sunrise(day, surya.GEOMETRIC)) * 1440
        self.assertAlmostEqual(minutes(date(2025, 4, 14)), -1.08, delta=0.05)
        self.assertAlmostEqual(minutes(date(2026, 10, 24)), 1.31, delta=0.05)


class InterpolationTest(unittest.TestCase):
    def test_table_longitude_matches_rows(self):
        # At the printed sunrise it is the स्पष्ट ग्रह row itself.
        for day in (date(2025, 7, 21), date(2026, 10, 24), date(2027, 1, 10)):
            for body in ketaki.PLANETS:
                with self.subTest(day=day, body=body):
                    self.assertAlmostEqual(
                        seconds(ketaki.table_longitude(body, surya.sunrise(day)), ketaki.at_sunrise(body, day)), 0, delta=0.01)

    def test_sun_equation(self):
        # 115.2′ sin k + 1.2′ sin 2k, not the whole-कला table: at k = 45° the
        # two differ by 1.2′.
        self.assertEqual(ketaki.SUN_EQUATION, (115.2, 1.2))
        self.assertEqual(ketaki.MANDA["mercury"][3], 96)

    def test_longitude_matches_sunrise_values(self):
        day = date(2027, 1, 10)
        rise, after = ketaki.sunrise(day), ketaki.sunrise(date(2027, 1, 11))
        for body in ketaki.PLANETS:
            with self.subTest(body=body):
                self.assertAlmostEqual(seconds(ketaki.longitude(body, rise), ketaki.geocentric(body, rise)), 0, delta=0.01)
                mid = ketaki.longitude(body, (rise + after) / 2)
                a, b = ketaki.geocentric(body, rise), ketaki.geocentric(body, after)
                self.assertAlmostEqual(seconds(mid, a + seconds(b, a) / 7200), 0, delta=0.01)


if __name__ == "__main__":
    unittest.main()
