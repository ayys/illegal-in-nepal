"""What the 1975-era sankrantis and the night-midpoint rule give at a place
other than Kathmandu, for the handwritten EAP1485 tippanis.

The EAP1485 almanacs come from far-western Nepal: their दिनमान runs about
20 pala longer in June and shorter in December than Kathmandu's, and their
sankrantis fall earlier after sunrise by a nearly constant amount, as in the
printed 1995 book (docs/SOURCES.md). So a tippani's month starts are that
place's, not Kathmandu's.

    python3 research/sources/place.py YEAR [LAT LON]

prints, for each month of a BS year, the first day at the place and at
Kathmandu, and the sankranti in ghati and pala after the place's sunrise.
Nothing here feeds the generator.
"""

import csv
import math
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import panchanga  # noqa: E402
import surya  # noqa: E402

# Fitted to the printed 1995 book (docs/SOURCES.md), around Doti and Achham.
LATITUDE, LONGITUDE = 29.1, 81.0


def crossings(bs_year: int) -> list[tuple[int, float]]:
    g = bs_year - 57
    found = surya.crossings(surya.true_sun, panchanga.SIGN_WIDTH,
                            panchanga._gregorian_jd(g, 4, 1), panchanga._gregorian_jd(g + 1, 4, 30))[:12]
    return [((ended + 1) % 12, jd) for ended, jd in found]


def half_day(jd: float, latitude: float, horizon: float) -> float:
    """Minutes from sunrise to noon at `latitude`."""
    lat = math.radians(latitude)
    declination = surya._declination(surya.norm(surya.true_sun(jd) + surya.lahiri(jd)), surya.obliquity(jd))
    cos_hour = (math.sin(math.radians(horizon)) - math.sin(lat) * math.sin(declination)) / (
        math.cos(lat) * math.cos(declination))
    return math.degrees(math.acos(cos_hour)) * 4


def sun(day: date, latitude: float, longitude: float, horizon: float) -> tuple[float, float]:
    """(jd of sunrise, दिनमान in days) at the place, by surya._sun_event's method."""
    jd = surya.local_julian_day(day, 6.0)
    for _ in range(6):
        half = half_day(jd, latitude, horizon)
        noon = 12 * 60 + surya._equation_of_time(jd) + (86.25 - longitude) * 4
        jd = surya.local_julian_day(day, (noon - half) / 60)
    return jd, 2 * half_day(jd, latitude, horizon) / 1440


def month_start(bs_year: int, sign: int, jd: float, latitude: float, longitude: float) -> date:
    """panchanga._month_start, at the place: the same three boundaries."""
    horizon = panchanga.book_horizon(bs_year)
    jd += panchanga._sankranti_shift(bs_year, sign)
    day = surya.from_julian_day(jd).date()
    rise, _ = sun(day, latitude, longitude, horizon)
    if jd < rise:
        day -= timedelta(days=1)
    rise, length = sun(day, latitude, longitude, horizon)
    if sign == panchanga.KARKA:
        return day
    if sign == panchanga.MAKARA:
        return day if jd <= rise + length else day + timedelta(days=1)
    prev_rise, prev_length = sun(day - timedelta(days=1), latitude, longitude, horizon)
    if jd <= prev_rise + 0.5 + prev_length / 2:
        return day - timedelta(days=1)
    return day if jd <= rise + 0.5 + length / 2 else day + timedelta(days=1)


def ghati_pala(jd: float, day: date, latitude: float, longitude: float, horizon: float) -> str:
    v = (jd - sun(day, latitude, longitude, horizon)[0]) * 60
    return f"{int(v // 1)}:{(v % 1) * 60:04.1f}"


def main():
    year = int(sys.argv[1])
    lat, lon = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (LATITUDE, LONGITUDE)
    horizon = panchanga.book_horizon(year)
    kathmandu = panchanga.month_starts(year)
    days = "र चं मं बु गु शु श".split()
    for i, (sign, jd) in enumerate(crossings(year)):
        here = month_start(year, sign, jd, lat, lon)
        shifted = jd + panchanga._sankranti_shift(year, sign)
        print(f"{panchanga.BS_MONTHS[i]:8s} {here} {days[(here.weekday() + 1) % 7]}"
              f" sankranti {ghati_pala(shifted, here, lat, lon, horizon):>8s}"
              f" dinamana {sun(here, lat, lon, horizon)[1] * 60:6.2f}"
              f"  Kathmandu {kathmandu[i]}{'' if kathmandu[i] == here else '  DIFFERS'}")


if __name__ == "__main__":
    main()
