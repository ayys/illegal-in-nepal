# Calibration: the fitted constants and their evidence

Almost everything in the generator is textbook Surya Siddhanta (SS) plus
textbook spherical astronomy. A few things are not. They were measured from
the printed books, and this page shows how, so that you can check them or
re-fit them.

| Constant | Where | Value | Fitted from |
|---|---|---|---|
| `MOON_APOGEE_CORRECTION` | `surya.py` | −1.71° | Tithi, nakshatra and yoga end times in 5 fortnights of the 2082 and 2083 books |
| `RAHU_OFFSET` and the moment | `ketaki.py` | +16.2″ | राहु in the स्पष्ट ग्रह tables of the 2082 and 2083 books, 359 days |
| `SANKRANTI_ERAS` | `panchanga.py` | per era | Sankranti ghati in the 1986–2076 books |
| `REFRACTION_FROM` | `panchanga.py` | BS 2064 | दिनमान printed in the 2058–2066 books |
| `DINAMANA_SHIFT`, `DINAMANA_HORIZON` | `surya.py` | 22′, −30′ | The दिनमान column of the 2083 book, April to January (section 6) |
| How the books apply Ketaki | `ketaki.py` | six conventions, `SUN_EQUATION` 115.2′, 1.2′ | Mars–Saturn in the 2082 and 2083 स्पष्ट ग्रह tables (sections 5 and 10) |

All figures below come from running the code in this directory. Regenerate
them with `build_status.py` (constants 1 and 2) or the snippets given.

## 1. Moon's apogee: −1.71°

**Symptom.** With the textbook SS Moon, the printed end times of tithi,
nakshatra and yoga are consistently off by several minutes, in a way that
depends on the Moon's anomaly. A shift of the apogee is the one-parameter
change that removes it.

**Method.** For each transcribed fortnight, scan the correction from −1.76°
to −1.66° in 0.01° steps. Count the ends that match the printed minute
exactly (`build_status.apogee_fits()`):

| Fortnight (book page) | −1.74 | −1.73 | −1.72 | **−1.71** | −1.70 | −1.69 | −1.68 | Best |
|---|---|---|---|---|---|---|---|---|
| 2082 वैशाख शुक्ल (2082 p3) | 34/44 | 36/44 | 40/44 | **44/44** | 42/44 | 40/44 | 36/44 | −1.71 |
| 2082 माघ कृष्ण (2082 p20) | 42/45 | 43/45 | 44/45 | **45/45** | 41/45 | 38/45 | 34/45 | −1.71 |
| 2083 वैशाख (2083 pp2–3) | 43/51 | 46/51 | 49/51 | **50/51** | 48/51 | 46/51 | 43/51 | −1.71 |
| 2083 कार्तिक (2083 p16) | 38/45 | 41/45 | 43/45 | **44/45** | 42/45 | 40/45 | 39/45 | −1.71 |
| 2083 पौष/माघ (2083 p21) | 32/43 | 34/43 | 40/43 | **43/43** | 42/43 | 38/43 | 37/43 | −1.71 |

**Reading.** Every fortnight from April 2025 to January 2027 picks −1.71°
on its own, so it is a constant. Two ends of 228 miss, each by 4 seconds
past a half-minute.

**Exact sines.** Until the sine question was settled (section 7), the
fortnights scattered from −1.74° to −1.70° and only 191 ends matched: the
SS's interpolated sine table leaves a 9″·sin(anomaly) error in the Moon,
which no apogee shift can absorb.

## 2. Rahu: Ketaki's mean राहु at 06:00 Kathmandu mean time

**Symptom.** Earlier this was the Lahiri mean node of Meeus at Ujjain mean
sunrise, less a fitted 50.4″. That fit the 14 hand-read days to ±2.5″.
But the राहु column of both books, read by OCR on 359 days (two passes
agreeing, four misreads dropped), drifts against it: book − ours goes from
+2″ in April 2025 to −3″ in April 2027, −2.35″ a year. The rail showed the
same: राहु's six pada entries in 2083 came 4 to 20 minutes late, growing
through the year.

**Fix.** Ketaki has its own राहु (pp48, 51, 58), and with it the drift is
gone:

| राहु | Mean (book − ours) | Drift | Scatter |
|---|---|---|---|
| Meeus − Lahiri at Ujjain mean sunrise − 50.4″ (before) | — | −2.35″/yr | 1.35″ |
| Ketaki at Kathmandu sunrise | +15.7″ | +3.1″/yr | 4.7″ (seasonal) |
| Ketaki at 06:00 Ujjain mean time | +21.4″ | +0.16″/yr | 0.31″ |
| **Ketaki at 06:00 Kathmandu mean time** | **+16.2″** | **+0.16″/yr** | **0.31″** |

A mean time fits and a true sunrise doesn't, as for the Sun's शीघ्र step.
Ujjain and Kathmandu mean time fit equally with different offsets; we take
Kathmandu's, the moment the Sun already uses. With 16.2″ added, 325 of
the 363 printed values match to the second, the rest within one. Timed
linearly from the geometric sunrise, all six rail lines are within a minute.

**Data.** `data/book_planets.csv`, body `rahu`; the 14 hand-read days in
`SPASHTA_2082` and `SPASHTA` (`test_panchanga.py`).

## 3. Sankranti eras

**Problem.** The month a day belongs to depends on the sankranti moment to
within a few pala when the sankranti is near a boundary (sunrise, sunset or
the night midpoint). Older books evidently used slightly different Sun
positions: different editions of the SS tables, or rounding in the
committee's worksheets. The offset changes in steps between eras.

### 3.1 Which sunrise the books count from

A book prints each sankranti as ghati and pala after *its own* sunrise, so
before comparing anything you need to know which sunrise that is. The
दिनमान column answers it. Compared with `surya.day_length` at the two
horizons (`surya.HORIZON` = −34′, refraction only; `surya.GEOMETRIC` = 0°,
the Sun's centre on the horizon), book minus ours:

| Book (PDF page) | Day | Printed | vs −34′ | vs 0° |
|---|---|---|---|---|
| 1986 (p9) | 1929-07-16 | 33।57 | −16.2 | −2.2 |
| 1986 (p21) | 1930-01-14 | 26।1 | −14.8 | −0.7 |
| 1987 (p14) | 1930-07-11 | 34।7 | −15.5 | −1.4 |
| 1987 (p26) | 1931-01-14 | 26।4 | −11.3 | +2.8 |
| 2016 (p12) | 1959-07-20 | 33।50 | −15.5 | −1.5 |
| 2016 (p25) | 1960-01-20 | 26।13 | −15.9 | −2.0 |
| 2035 (p21) | 1979-01-14 | 26।5 | −10.8 | +3.2 |
| 2058 (p20) | 2002-01-13 | 26।3 | −11.5 | +2.5 |
| 2062 (p5) | 2005-05-14 | 33।23 | −13.9 | −0.1 |
| 2062 (p13) | 2005-09-13 | 30।43 | −12.6 | +0.2 |
| 2062 (p21) | 2006-01-14 | 26।3 | −13.7 | +0.4 |
| 2062 (p25) | 2006-03-14 | 29।32 | −12.6 | +0.2 |
| 2063 (p21) | 2007-01-20 | 26।17 | −13.2 | +0.7 |
| 2064 (p21) | 2008-01-08 | 26।3 | −1.6 | +12.6 |
| 2065 (p21) | 2009-01-05 | 26।0 | −1.2 | +13.0 |
| 2066 (p5) | 2009-05-14 | 33।36 | −0.9 | +12.8 |
| 2066 (p20) | 2009-12-22 | 25।50 | −1.2 | +13.1 |

So the books up to 2063 leave refraction out, in every season, and the
books from 2064 put it in. The older books (2035, 2058) run another
2–3 pala long, which is too small to matter for the day rule.
`panchanga.book_horizon` encodes this, `REFRACTION_FROM = 2064`, and
`test_book_horizon` checks the 2062–2066 rows.

The same column says which *place* a book was computed for, because the
seasonal swing of the day length grows with latitude. The 1986, 1987 and
2016 books, which the 1975 and 2005 eras are read from, fit Kathmandu with
a geometric horizon to within 3 pala on the days above; at 29.1° N they would be 12–22 pala
off (short in July, long in January). The 2016 book's July page drifts
from −6 to −1.5 pala over 1959-07-07 to 07-20; it is still far from any
other latitude. The 1995 almanac fails this check (see
[SOURCES.md](SOURCES.md#older-books-elsewhere)), so check the दिनमान of
any new book, in July and in January, before using its sankrantis.

This matters because a geometric sunrise is about 7 pala later than a
refracted one. Measuring a pre-2064 book's ghati from the refracted
sunrise puts its sankranti 7 pala too early. Before this was found, it
showed up as a spurious −0.12-ghati era for 2063 and a wrong जेठ for 2062.

(`research/oldbooks/read/dinamana.csv` is a first pass at this column for
35 books. Its values for books after 2051 are wrong, as the pages above
show; don't use it.)

### 3.2 Reading the sankrantis

Every reading is in
[`data/book_sankrantis.csv`](../data/book_sankrantis.csv), 198 rows, with
the book, the PDF page and the source URL. The raw offset is the book's
moment minus our unshifted SS moment, both measured from the book's own
sunrise, in ghati (sign 0 = Mesha):

| Book | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1986 | −0.76 | −0.93 | −0.55 | −0.10 | −0.04 | −0.34 | | −0.83 | −0.52 | −0.13 | −0.01 | −0.34 |
| 1987 | −0.78 | −1.00 | −0.56 | −0.10 | −0.00 | −0.46 | −0.66 | −0.75 | −0.50 | −0.12 | −0.11 | −0.37 |
| 1997 (not modelled) | −0.59 | −0.35 | −0.36 | +0.07 | +0.13 | −0.14 | −0.52 | −0.29 | −0.29 | +0.22 | +0.03 | |
| 2016 | −0.67 | −0.80 | −0.40 | −0.82 | +0.58 | +0.44 | −0.12 | −0.43 | +0.02 | +0.22 | +0.12 | −0.24 |
| 2020 | −0.60 | −0.79 | −0.29 | +0.11 | (−0.07) | −0.25 | −0.76 | −0.88 | −0.90 | −0.43 | | −0.31 |
| 2022 | | −2.32 | −1.92 | −2.86 | | | | | | | | |
| 2025 | −0.45 | | | −2.88 | | | | | +0.53 | +1.19 | | |
| 2028 | −0.44 | −2.31 | −1.90 | −2.80 | −1.84 | −1.13 | −0.82 | +0.43 | +0.63 | +1.26 | +0.22 | −0.04 |
| 2029 | | | | −2.80 | | | | | +0.60 | +1.26 | | |
| 2033 | | −2.37 | −1.95 | −2.83 | | | −0.85 | +0.42 | +0.58 | +1.22 | +0.18 | −0.12 |
| 2041 | | −2.39 | −1.97 | −2.85 | | | | +0.40 | | +1.20 | | |
| 2044 | | −2.37 | −1.94 | −2.81 | | | | +0.40 | | +1.22 | | |
| 2045 | | | | −0.33 | | | | | | −0.54 | | |
| 2051 | −0.43 | −0.58 | −0.40 | −0.34 | | | −0.43 | −0.47 | −0.45 | | −0.52 | −0.43 |
| 2058 | −0.44 | −0.58 | | −0.33 | | | −0.42 | | | −0.54 | −0.49 | |
| 2059 | | | | −0.32 | | | | | | | | |
| 2060 | −0.03 | −0.16 | | +0.12 | | | +0.03 | | | −0.10 | −0.07 | |
| 2062 | −0.01 | −0.15 | +0.04 | +0.11 | +0.04 | +0.19 | +0.01 | | −0.01 | −0.11 | −0.06 | −0.01 |
| 2063 | −0.05 | +0.01 | | −0.00 | | | +0.02 | | | +0.00 | +0.01 | |
| 2065 | −0.05 | −0.01 | | −0.01 | | | +0.00 | | | −0.02 | −0.00 | |
| 2076 | −0.06 | −0.01 | | −0.02 | +0.01 | | +0.01 | +0.02 | | −0.02 | +0.01 | −0.03 |

(A selection; the 2031–2044, 2061 and 2066–2073 books repeat their
neighbours to within 2 pala. `research/oldbooks/` has the reading scripts.)

The 2020, 2022, 2025 and 2029 rows come from the archive.org scans once
thought too coarse to read (pages of about 730 px). Upscaled 2–3 times, the
sankranti line of the notes column is legible on most pages. Only rows
whose pala is clear are in the CSV. Left out: the 2020 book's सिंह (२६।२?,
pala doubtful), its कुम्भ (it prints ५६।५३, 3.2 ghati before every other
sign's pattern, so a misprint), and the 2022 धनु and मकर (४५।?७, ५।१?).
The 1997 row is the archive.org book "Bikram Samvat 1997" (its scan ends at
फाल्गुन, so no मीन). It fits no era and is kept apart, in
[`data/book_sankrantis_other.csv`](../data/book_sankrantis_other.csv); see
3.5.

These offsets were measured against the SS Sun computed with the SS's
interpolated sine table. The generator now uses exact sines (section 7),
which moves each sankranti by a fixed amount per sign, in ghati: Mesha
−0.057, Vrishabha −0.010, Mithuna −0.014, Karka +0.006, Simha +0.036,
Kanya +0.026, Tula +0.027, Vrischika +0.035, Dhanu +0.016, Makara −0.001,
Kumbha +0.003, Mina −0.034. The era tuples in `panchanga.py` have this
added, to three decimals, so every month start from 1970 to 2100 is the same
as before.

The 1986, 1987 and 2016 books are from the British Library's Endangered
Archives Programme (EAP1485-1-3-127, EAP1485-1-6-123 and EAP1485-1-3-45). The
1986 book prints its तुला sankranti as "४।" with no pala (p15), so that sign
is left out; the 2028 one is the
archive.org item `nepali-patro-2028`. See [SOURCES.md](SOURCES.md).

What the readings show:

- **1986–1987, 2016 and 2020.** Each has its own per-sign pattern; the 1986
  and 1987 books agree to within 4 pala in every sign. The 2020 book is
  closest to 1986–1987 (within 22 pala in every sign) and 54 pala earlier
  than the 2016 book in धनु. Each gets its own era.
- **2022–2044.** One per-sign table, repeated book to book to within
  6 pala (2028 sits 2 pala later than the rest): Karka −2.83 (15 books),
  Makara +1.23 (15 books). The 2022, 2025 and 2029 books, newly read, sit
  on it; refitting the era to all its readings moves no sign by more than
  0.8 pala, so the offsets are unchanged. The 2020 book is not on it: its
  Karka is +0.11, 2.9 ghati from this table's −2.83, so the change of table
  falls between the 2020 and 2022 books.
- **2045–2059.** The 2060–2062 shape minus 0.43 ghati (fitted, −0.431).
- **2060–2062.** A small per-sign shape, mean 0, up to ±0.19.
- **2063 on.** Plain SS with exact sines, to within about a pala (rms
  0.83 pala over 53 readings). The Mesha (−0.06) and Mina (−0.03) that
  "lean early" in the table above are the table-sine error itself.

### 3.3 The eras

| From BS | Offset | Read from | Boundary set by |
|---|---|---|---|
| 1975 | 1986–1987 table | 1986 and 1987 books | first verified year |
| 2005 | 2016 table | 2016 book | month tables (any of 2005–2016 fits; 2004 कात्तिक rules out earlier) |
| 2017 | 2020 table | 2020 book | month tables (2017 or 2018; 2018 पुस rules out later) |
| 2021 | 2022–2044 table | 2022, 2025, 2028, 2029, 2031–2044 books | 2020 and 2022 books (2021 or 2022 fits) |
| 2045 | shape − 0.43 | 2045–2059 books | 2044 and 2045 books |
| 2060 | shape | 2060–2062 books | 2059 and 2060 books |
| 2063 | none | 2063–2076 books | 2062 and 2063 books |

Where no book brackets a boundary to one year, it is placed by the month
starts that all the online calendars and lookup tables agree on
(`research/sources/online.csv`, `research/bscmp/starts.json`). Running
every table over 1986–2028 (each year under each table, scored against
those witnesses), only six months separate the tables:

| Month | 1975 | 1997 book | 2005 | 2017 | 2021 | Witnesses |
|---|---|---|---|---|---|---|
| 1998 असोज | Sep 16 | Sep 17 | Sep 17 | Sep 16 | Sep 16 | Sep 16 (both sites, nepali-datetime) |
| 2002 भदौ | Aug 17 | Aug 17 | Aug 17 | Aug 17 | Aug 16 | Aug 17 (all three) |
| 2004 कात्तिक | Oct 17 | Oct 17 | Oct 18 | Oct 17 | Oct 17 | Oct 17 (all three) |
| 2008 जेठ | May 15 | May 15 | May 15 | May 15 | May 14 | May 15 (all three) |
| 2018 पुस | Dec 15 | Dec 16 | Dec 16 | Dec 15 | Dec 16 | Dec 15 (all three) |
| 2024 साउन | Jul 17 | Jul 17 | Jul 16 | Jul 17 | Jul 16 | Jul 16 (all three) |

(1987 असार, 1997 साउन and 2016 मंसिर also separate the 2021 table from the
rest; their books reject it.) So the 2005 era can't start before 2005, the
2017 era must start by 2018, and the 2021 era by 2024; the 2020 and 2022
books pin the last to 2021 or 2022. Each boundary is put at the first year
after the previous era's last book (2005 is kept where it was).

**2018 पुस, settled.** The 2028–2044 table was used for 2017–2027 because
no book of those years had been read. It put the धनु sankranti of
1961-12-16 54 pala past the night midpoint, so पुस started on the 16th,
against every calendar and table (which say the 15th). The 2020 book
prints धनुष्यर्कः १३।१६ on 1963-12-16 (p17), a raw offset of −0.90 ghati:
90 pala earlier than the 2022–2044 table and 54 pala earlier than the 2016
book. Under its table 2018 पुस starts on the 15th, 36 pala before the
midpoint. Nothing else in 2014–2023 moves. With that, the misses against
`nepali-datetime` in 1975–2044 are two:

| Month | Ours | Tables | Margin |
|---|---|---|---|
| 1977/7 | 1920-10-17 | 1920-10-16 (nepali-datetime only) | 25 pala past the night midpoint |
| 1989/8 | 1932-11-16 | 1932-11-15 (nepali-datetime only) | 15 pala past it |

The online calendars give our dates for both. They are worked through in
[SOURCES.md](SOURCES.md) (phase 3). The fitted curves the model used before
the books had no misses, but they were fitted to these very tables; the
eras now come from the books instead.

To reproduce the comparison (needs `nepali-datetime` and `nepali`):

```python
import panchanga, nepali_datetime
for y in range(1975, 2084):
    for m, start in enumerate(panchanga.month_starts(y)[:12], 1):
        if start != nepali_datetime.date(y, m, 1).to_datetime_date():
            print(y, m, start)
```

### 3.4 Tolerances used in the tests

`test_book_sankrantis` checks every CSV row against the model to 4 pala.
That covers each book's scatter about its era's values; the largest are the
2028 book's 2-pala lean against the other 2028–2044 books and the 2062
book against the 2060 shape. The largest single residual is the 2031 book's
मकर (२४।५४ printed, ours 24:50), 4.0 pala.

### 3.5 The 1997 book: a table no era follows

The archive.org "Bikram Samvat 1997" (read for its month starts already)
prints 11 sankrantis. Against the 1975 era they run 8 to 39 pala late
(मेष +8, वृष +37, कर्क +11, कन्या +17, वृश्चिक +33, मकर +21), and they
match neither the 2016 book nor the 2020 book (which agrees with it in मेष,
मिथुन and कर्क to 4 pala, but is 35–39 pala earlier in वृश्चिक, धनु and
मकर). Its own month starts are the same under every era, so it tests no
era.

It is not made an era. Applied to 1998, its कन्या would put 1998 असोज on
Sep 17 against all three witnesses (Sep 16); applied to 1997 alone, it
would be a one-year era that changes no date. Instead,
`research/sources/margins.py` treats it as a possible table for the
neighbouring unread years (1988–1996 and 1998–2015). That flags only
1998 असोज, which was at risk already. What the book does show is that the
books of 1988–2015 did not all follow one table. A month in those years
with a margin under 40 pala rests on the calendars and tables agreeing
with us, not on a book.

### 3.6 मकर near sunset: 2031 माघ is the book's own choice

The 2031 book (p22) prints मकरेऽर्कः २४।५४ on the January 14, 1975 row,
with a दिनमान of २६।५ on that row, and the note "परेद्यु पुण्यकालः" (the
पुण्यकाल falls the next day). It starts माघ on January 15. Ours is 24:50,
71.7 pala before sunset, so we start माघ on the 14th. Every hypothesis
below was tested against all the books:

- **Our sankranti or sunset is off.** No. The book's own numbers put the
  sankranti 71 pala before its own sunset (26:05 − 24:54), and ours differ
  from them by 4 pala. No offset, longitude or sunrise convention can move
  a moment the book itself places 71 pala before its sunset.
- **A different मकर offset in the 2017 or 2021 era.** No. The 2021 era's
  15 मकर readings (2025–2044) scatter by 6 pala and include this one.
- **A different boundary (clock midnight, night midpoint, the sunset rule
  not yet in force).** All of them keep 24:54 on the 14th, since it falls
  before sunset.
- **The sāyaṃ-sandhyā rule** (a मकर sankranti in the 3 ghati of evening
  twilight counts for that day). It runs the wrong way (after sunset,
  toward the same day). The 2035 book (२६।५६, 51 pala after sunset) and
  the 2066 book (51 pala after) both move to the next day against it.
- **A cutoff before sunset, "a मकर sankranti in the last X ghati of the
  day counts for the next day".** Within the 2021 era's books it is
  consistent for 1.2 < X < 10.4 ghati: the nearest kept cases are 2042
  (15:36, 10.4 ghati before sunset) and 2038 (13:31, 12.5). It flips
  nothing else there for X up to 3.3 ghati (2027 माघ, no book, is next at
  3.3). But the later books reject it: 2058 keeps one 3.8 ghati before
  sunset, 2062 one 1.25 ghati before (24:48 with a दिनमान of 26:03,
  p21). So the cutoff would have to be a rule of 2021–2044 alone. Its only
  evidence would be this one book, and it has no text behind it.
- **The पुण्यकाल note.** 2031 is the only book read that prints a
  पुण्यकाल day beside a मकर sankranti. The 2035, 2038, 2058 and 2062 pages
  print the sankranti and "उत्तरायणारम्भ" with no पुण्यकाल note. The
  Dharmasindhu rule for a daytime मकर sankranti (पुण्यकाल 40 ghati after
  it) puts nearly all of that window in the next day when the sankranti is
  one ghati before sunset. That fits the 2031 note, but it fits 2062 just
  as well (1.25 ghati), and 2062 kept the day.

So no consistent rule gives 2031 and 2062 their printed dates. The rule
stays, and 2031 माघ stays the one book-read month we don't reproduce
(`margins.BOOK_DISAGREES`). Supreme Court judgments of that month settle which day was
in use: six of seven are dated on the generator's calendar (माघ 1 on
Tuesday, January 14), none on the book's (SOURCES.md, "Court judgments"). The case would be settled by one more book of
the 2017–2044 series with a daytime मकर sankranti in its last 10 ghati:
2019 (7.5 ghati before sunset), 2023 (5.4) or 2027 (3.3) (none found).

## 4. Things tried and rejected

These were tried and made the match worse:

- the SS trepidation ayanamsha (600 oscillations per yuga);
- the SS obliquity of 24°;
- a −0.83° horizon (the standard upper-limb sunrise);
- modern ephemerides for Mars to Saturn.

The books use the Lahiri ayanamsha, the modern obliquity, and the disc
centre: with refraction only from 2064, without it before (section 3.1).

## 5. Ketaki planets

**Problem.** The books print Mars to Saturn to the arc-second. They are
neither the Surya Siddhanta (off by 1–8°) nor a modern ephemeris (off by
5–50′, with odd jumps in the daily motion). The committee's notices name
the केतकी ग्रहगणितम्, and implemented as written it lands within about a
minute. Six conventions take it the rest of the way. Five are discrete
choices; the Sun's equation has two fitted coefficients, which come out as
Kepler's terms for the Earth's eccentricity. Each was found with the others
fixed. Two of them, Ketaki's Sun in the sunrise and Venus's apogee moving
forward, came last (section 10); the figures in this section's first
tables are from before them.

**Data.** `data/book_planets.csv`: 1841 values from both books, 69 read by
hand (all five planets on 2083 p21, Mercury on 2082 pp6-8 and 12), the rest OCR
cells two independent passes read identically (research/planets/book-ocr/).

**The conventions**, with the 90th-percentile error before and after:

| Convention | Alternative | Before → after |
|---|---|---|
| Planets at Kathmandu sunrise without refraction (2.7 min after the printed one) | the refracted sunrise | Mercury 90% 43″ → 37″; every planet improves (half an hour either way is far worse) |
| Ketaki's Sun for the शीघ्र step at mean sunrise (06:00 Kathmandu mean time) | at true sunrise | Mars 131″ → 69″, Jupiter 42″ → 23″ |
| The Sun's मन्दफल as `115.2′ sin k + 1.2′ sin 2k` | the table as printed; the table read from perigee | 90%: Mars 54″ / 12″ → 1.7″, Venus 191″ / 37″ → 5.8″, Mercury 146″ / 37″ → 4.5″ |
| Saturn without the two optional short-period terms (p159) | with them | Saturn 4.6′ → 6″ median |
| Mercury's distance from the table of verses 11-13; Mars's from the cosine of verse 8, unrounded | the cosine for both; the table for both | Mercury 229″ → 17″ median; Mars 63″ → 5″ median |

The Sun's equation is the surprising one. Ketaki tabulates it in whole
कला at 10° steps (p95). For a while the best fit was that table read
backwards from perigee, which flips its e² asymmetry (±1-2′ at 45° and
135°) and cut every planet's error several times over. It was still a
table: Mercury and Venus kept a −13″ to −18″·sin k residual, the signature
of an amplitude error. Fitting `A sin k + B sin 2k` directly gives
A = 115.2′, B = +1.2′: Kepler's 2e and 5e²/4 for e = 0.01676, the Earth's
eccentricity around 1900, with the e² term of the reversed reading. The
books' software evidently evaluates the curve, not the table. Ketaki's own
worked example uses the table as printed.

| Sun's equation | Mercury | Venus | Mars | Jupiter | Saturn |
|---|---|---|---|---|---|
| table as printed (median / 90%) | 84 / 146″ | 65 / 191″ | 27 / 54″ | 11 / 22″ | 7 / 12″ |
| table read from perigee | 15 / 37″ | 11 / 37″ | 5 / 12″ | 2 / 4″ | 0.8 / 2.9″ |
| `115.2′ sin k + 1.2′ sin 2k` | **1.8 / 4.5″** | **1.4 / 5.8″** | **0.9 / 1.7″** | **0.3 / 0.6″** | **0.2 / 0.5″** |
| exact Kepler, e = 0.01676 | 3.0 / 9.5″ | 2.3 / 4.6″ | 1.3 / 1.9″ | 0.3 / 0.8″ | 0.2 / 0.5″ |

**Mercury's table.** With the Sun right, every Mercury value more than 30″
off had its मन्दकेन्द्र within 10° of 30° or 330°, at any शीघ्र केन्द्र: the
signature of one wrong entry. The 30° entry is 96, not 97. The commentary
lists 96 (p157), and the verse's word is ऽङ्गनिधयः (अङ्ग 6, निधि 9), which
had been read as ऽग्निनिधयः. With 96, Mercury values more than 30″ off go
from 28 to 0. This also explains the "up to 3′ at the July 2025 station".

Mercury's distance was found from the book's own irregular daily motion
(2082 p7: steps of 1°09′52″ four days running, then 57′46″, 46′20″, 41′55″,
45′02″, 55′46″, …). The distance each day's value implies rises in exact
steps of 0.409 or 0.818 a day and sits flat at 45.00, 46.00 and 46.97: the
whole-number table, interpolated.

**Result** (`test_ketaki.py`, book − ours, arc-seconds, with section 10):

| Planet | median | 90% | worst | hand-read |
|---|---|---|---|---|
| Saturn | 0.2 | 0.4 | 0.5 | ≤0.5 |
| Jupiter | 0.2 | 0.4 | 0.5 | ≤0.5 |
| Mars | 0.3 | 0.6 | (8 book anomalies) | ≤0.5 |
| Venus | 0.3 | 0.8 | 3.3 | ≤0.4 |
| Mercury | 0.3 | 0.8 | 2.5 | ≤1.4 (49 values, including the July 2025 station) |

The 8 Mars values more than 3″ off are the book's, not ours: 2026-09-05 to
-08 are its carried-forward daily motion (`test_rail.BOOK_ANOMALIES`);
2025-10-13 to -15 look the same (steps of exactly 42′43″, closing on ours
at 62″ a day, exact again by 10-19); 2025-10-06 is a single value 10′54″
low, a misprint or a misread.

**The कर्ष year.** Jupiter's and Saturn's 918-year term is counted in
Shaka years. Ketaki's example counts them from चैत्र शुक्ल प्रतिपदा. The books
use the BS year, Shaka = BS − 135, turning on बैशाख 1 (`ketaki.solar_shaka`).
2083 p27 shows it: Saturn on 2027-04-07 to -12, after चैत्र शुक्ल, is 24″
below a चैत्र-counted कर्ष and exact with the old year's. And p2's Jupiter on
बैशाख 1 (2026-04-14) already has the new year's कर्ष at sunrise, though the
Mesha sankranti is at 12:04 that day. Jupiter and Saturn
values more than 3″ off went from 11 and 16 to none: all 370 and 401 are
within 0.8″, the printing's rounding. The rail line
"२४ रेवती ३ मा शनि २९:६" went from 80 minutes off to 1.

The books print whole arc-seconds, so most of this is rounding. Three
"misses" were the data: hand-read ३४s taken for ३८ (2025-07-22 and -14,
2082 p8) and an OCR ७ taken for १ (2025-09-10), all corrected in
`book_planets.csv`.

The tables are Ketkar's verses decoded (भूतसंख्या, digits right to left).
Where the commentary's digit list or a low-resolution reading differed, the
verse decided: Venus शीघ्रफल 140° is "द्विषट्सागराः" 462, Mercury's मन्दफल row
is 0, 32, 65, 97, 125, 153, 178, 199, 217, 229, 236, 236, 228, 211, 185, 149,
105, 54, 0. The full investigation is in research/planets/NOTES.md.

## 6. दिनमान

**Symptom.** The दिनमान column is not twice our sunrise half-day arc. Read
on 79 rows of the 2083 book (pp2, 5, 8, 11, 14, 21), book minus that runs
+0.4 pala in April, −0.7 in May, −2 in July, −3.2 in August to October and
−1 in January, with a scatter of 1.1 pala about the mean.

**Decomposition.** Written as a declination error plus a constant, the
residual is −1.6 pala (a horizon) and +8.9′·cos λ, with no semi-annual
term. A declination error of that form is the tropical Sun sitting
Δλ = 8.9′ / sin ε ≈ 22′ further along.

**Fit.** `surya.dinamana`: the SS true Sun at 06:00 Kathmandu mean time,
plus Lahiri plus 22′, horizon −30′, rounded to the pala. All 79 exact
(mean error +0.02 pala, scatter 0.30, which is the rounding).

| Variant | Exact (of 79) |
|---|---|
| 2 × sunrise half-day, −34′, truncated (before) | 21 |
| Modern (Meeus) Sun, best horizon | 50 |
| Ketaki's स्पष्ट रवि at mean sunrise, best horizon | 52 |
| SS + 22′ at sunrise, −30′, rounded | 71 |
| SS + 22′ at 06:00 Kathmandu mean time, −30′, rounded | **79** |

**Not shared.** The sunrise and sunset columns keep the plain frame. With
the shift they get 145 of 186 minutes instead of 154 (93 days, the same 5
pages plus `SUN`). The बेलान्तर keeps it too: with the shift it is 5 s off
the book, without it under 1 s. Where the 22′ comes from is open. The
month-start rule still uses `2 × half_day` with each book's horizon, since
the eras were read against it.

**The घ.प. columns share it.** The books count ghati from apparent noon less
half of this दिनमान, not from the printed sunrise (`surya.ghati_origin`).
Of the 79 घ.प. cells on 2083 pp2 and 21:

| Counted from | Exact |
|---|---|
| the printed sunrise (before) | 33 |
| the printed sunrise rounded to its minute | 30 |
| noon (EoT at 06:00) − दिनमान/2 | 59 |
| noon (EoT at noon) − दिनमान/2, unrounded | **71** |

The other eight are within a pala, but for 2027-01-17's second yoga end
(ours 57।59.5, on a rounding edge; 2 off) and that day's second tithi end,
a misprint: "५६।२६" beside its own clock २९:३६, which is ५६।३५.

## 7. Exact sines

The SS tabulates 24 sines and reads between them linearly. That shrinks the
equation of centre by up to 0.05% (h²/8 for 3.75° steps), which is 4″ of
Sun and 9″ of Moon. Three independent sets of book data reject the table:

| Data | Table | Exact |
|---|---|---|
| The Sun's pada and sign entries, 2083 pp2, 11, 17, 25 (16) | 3 to the minute | **16** |
| Tithi, nakshatra and yoga ends, 2082 and 2083 (228; apogee refitted) | 191 | **226** |
| Sun at sunrise, स्पष्ट ग्रह (30 days) | rms 1.7″, worst 3.7″ | **rms 0.9″, worst 1.8″** |

The 2063–2076 sankrantis agree (section 3.2). `surya._manda` uses
`math.sin` and `math.asin`.

## 8. वक्री/मार्गी times: read off the table, still hours out

Both books print 23 stations (2082 pp8-25, read off the rail; 2083 in
`data/book_rail.csv`). All are found, and none extra. Their minutes are now
read off the स्पष्ट ग्रह table, as a panchangakar would: `ketaki.station` puts
each day's step at the middle of its two sunrises and takes the motion as
linear between them, so the turn is where it crosses zero
(`test_rail.STATIONS`, `STATIONS_2082`). It replaced the turn of the tables
themselves (where a केन्द्र crosses a 10° row and the kinked motion flips):

| ours − book, minutes | 2083 (13) | 2082 (10) | all 23 |
|---|---|---|---|
| the tables' turn (before) | rms 431, median 341, max 865 | rms 1781, median 1050 | median 554; 4 within 4 h |
| read off the table (now) | **rms 213, median 193, max 407** | rms 1681, median 865 | **median 209; 15 within 4 h** |

What it costs: Mars on 2083 p21, the one station the tables' turn had to
8 minutes, is now 407 early. The 2083 residuals still split into two
clusters, +41 to +241 and −105 to −407 minutes, by no rule found (not वक्री
against मार्गी, nor planet).

2082 is worse, for a reason no row-based rule can fix. Its Mercury times
are 0.6-2.5 days after the turn its own rows show. p8's rows have Mercury
retrograde from 07-17 (steps +13.2′, then −9.5′), but the rail prints "२
बक्री बुध १५:४०" on 07-18. Its मार्गी of 2025-11-30 25:18 comes three days
after its rows turn direct, on 11-28. Jupiter 2082 barely moves (0.001′ a
day for a week), so its turn is undefined to a day. Saturn and Mercury's
March 2026 मार्गी are within 4 hours.

Tried and rejected, for both books together:

| Rule | Result (ours − book) |
|---|---|
| Ketaki's own daily motion, verses 35-36 (p188-190: the शीघ्र table difference × 10/9 ÷ 4, 6·10, 2, 3, 2, on the मन्दस्पष्ट motion), zero interpolated between sunrises | off by up to 3 days |
| The शीघ्र केन्द्र reaching a 10° row (where that motion changes sign) | Mars वक्री exact (केन्द्र 200.002°), Mars मार्गी 0.05° short, Venus 0.23° (9 h); Saturn's turn sits at 119.3-119.7°, both books, वक्री and मार्गी |
| A fixed वक्र केन्द्र per planet, by the table, at-the-moment, mean-mean or mean-planet/true-Sun केन्द्र | no constant: Mercury 139-154° and 209-228° |
| The kink the rows imply (steady motion either side, the middle day's step fixing the moment) | rms 225 to 480 min, by which of two days is taken |
| Each step at the earlier or later sunrise instead of the middle; the central difference at each sunrise | rms 1023-1581 min (all 23); the middle beats them for 2083 by 2-4× |
| The instantaneous motion at each sunrise, zero interpolated | rms 1260-1300 min |
| The tables smoothed (trigonometric interpolation through the 10° entries), or the exact triangle for the शीघ्र step and a sine for the मन्द | rms 1550-4800 min: the rounded entries make the smooth motion wobble, and a smooth model turns days from the kinks the books keep |
| A modern ephemeris (pyephem) | 0.1-4 days off; Saturn and Mars not within 4 days |

So the printed times follow the table, not a smooth or a modern model, but
with an interpolation not yet identified. Jupiter's 2083 steps are +1.93′,
+1.93′, +1.92′, −0.32′, with the kink at the sunrise of 12-09, yet the book
prints 11:54. The 2082 Mercury lines contradict the rows outright.

## 9. उदय/अस्त: the moment matches, the date often doesn't

`panchanga.heliacal_events` puts an उदय or अस्त where Ketaki's elongation
crosses the Surya Siddhanta's arc (Mars 17°, Mercury 14°/12°, Jupiter 11°,
Venus 10°/8°, Saturn 15°). The day's स्पष्ट ग्रह rows find the crossing and
`_refine_heliacal` times it with the planet by `ketaki.table_longitude`, as
the rail's other lines are timed, against the SS true Sun. Both books'
rails are read: 2083 in `data/book_rail.csv` (17), 2082 in
`data/book_heliacal_2082.csv` (20, pp4-26, including two Mars lines).

**The moment.** Linear between the sunrises, the seven 2083 events the arcs
reproduce were 0.6-5 minutes off and p17's Mercury उदय 47. Timed by
`table_longitude` all seven are 0.2-3.7 minutes early, and the misses that
sit a whole number of days away sit closer to it (the table below). Since
§10 moved the planets' sunrise onto Ketaki's Sun and Venus's apogee forward,
the 2083 events are 0-6 minutes early (Mercury p16 and p17 5, Venus p15 6),
against 0-4 before §10. §10's gain in the longitudes outweighs it; taking
the elongation against Ketaki's Sun instead of the SS one puts them hours
out:

| 2083, ours − book | linear (before) | `table_longitude` (now) |
|---|---|---|
| the seven exact, minutes | −4.4, +2.9, +1.7, +5.2, **+47**, −2.2, −0.6 | −1.4, −2.6, −1.8, −3.2, −3.5, −3.7, −0.2 |
| p11, p13, p19, p21, p24 Mercury; p10 Jupiter, minutes from a whole day | +2, +2, −10, +15, +34; −20 | −4, −4, −9, −6, −2; −19 |

So the book times these crossings exactly as we do: six of its ten 2083
misses are 1, 2, 3, 5, 5 and 8 days from ours within 10 minutes (Jupiter's
within 20). A random date would put the clock anywhere in the day. The
seven exact ones are 2.7 minutes early on average, the gap between the
printed and the geometric sunrise. Shifting every heliacal moment by that
gap puts Mercury's six within 1.3 minutes but Saturn's 2.5 out. It is a
constant fitted to seven points with no mechanism, since the planet's own
lag (`table_longitude` at `jd ± 3 min`) and the Sun's (±10″, ±20″) both
make the spread worse, so it is not applied.

**The date.** Nothing tried picks the book's day. In 2083 the arcs give the
day for 7 of 17. The other ten are 1-8 days off (`test_rail.HELIACAL_OPEN`).
The 2082 book follows no constant arc at all: none of its 20 is within an
hour of ours (`test_rail.HELIACAL_2082`), and its own elongations at the
printed moments are Mercury 10.5-17.7° (retrograde पश्चिम अस्त 13.1, 13.9,
13.4° where 2083 has 12.00° three times), Venus at superior conjunction 5.4°
and 5.7° (SS 10°), Jupiter 9.2°/7.9°, Mars 17.2°/16.3°, Saturn 15.5°/15.1°.
Only 2082 p10 sits on a whole arc, Mercury retrograde पूर्व उदय at 14.00°
(SS 12°). The notice says 2082 was computed from "ज्योतिर्गणितम् तथा केतकी"
and 2083 from Ketaki alone, so the two books need not share a rule.

By date alone the moment's day is the book's for 7 of 17 in 2083 and 4 of
20 in 2082, and within a day for 10 of each.

Tried for the date and rejected, on both books unless noted:

| Rule | Result |
|---|---|
| Dated by visibility: the arc checked at each sunrise (पूर्व) or sunset (पश्चिम), the event on the last day in the old state | same day 6 of 17 (2083) and 7 of 20 (2082), against 7 and 4 by the moment; within a day 18 of 37 against 20. It redates 2083 p8 and p25, two of the seven exact to the minute |
| Time-degrees (कालांश): oblique ascension at Kathmandu, Ketaki's planet, at the event's sunrise or sunset | at the book's day, Mercury 7.1-17.9 (2082) and 9.4-16.7 (2083), no constant |
| The same with a modern ephemeris (pyephem): rising or setting-time gap with latitude | Mercury 7.8-17.9 at the book's day |
| Arcus visionis (the Sun's altitude when the planet is on the horizon), pyephem | Mercury −6.3° to −16.4°, Venus −3.9° to −6.9° |
| Elongation or angular separation, pyephem | Mercury 10.4-18.9° |
| Ketaki's लोपदर्शन rule (p290-291: rising or setting times differing by 110, 150, 110, 90, 66, 130 पल for the Moon to Saturn, divided by cos φ · cos δ) | 2083 only: 1-5 days from the book's dates, even for the seven exact ones |
| Linear extrapolation from the book's day (the date a coarse search found, the clock solved from that day's rows) | clocks 2-148 minutes off; the true crossing's clock fits far better |
| A fixed number of days from the conjunction | Mercury's अस्त 4-23 days before, उदय 5-17 after |
| The book's day as the later (उदय) or earlier (अस्त) of the arc and कालांश crossings | fits p5 and p13, not p21 |

Ketaki's own procedure explains why no moment-based rule works. Its worked
example (p291) assumes a day, finds the पल gap there, and counts whole days
to the event by the daily motions ("लब्धानि दिनानि ३"), so the date depends
on the day the calculator started from. A program that prints the clock of
the true crossing and the date of such a count would produce exactly the
2083 pattern. That is the best explanation, but it can't be reproduced
without the starting days. Open; both books' offsets are pinned.

## 10. Venus near inferior conjunction: the sunrise and the apogee

**Problem.** With section 5's conventions Venus was the one planet left
with residuals over 5″: 38 of 358 values, up to 25.5″, all where the शीघ्र
row is steep (केन्द्र 150°-200°, slope up to 2.36). The page agrees with the
OCR: 2083 p16 prints 6:5:30:39, 6:5:5:2, 6:4:39:30, 6:4:14:5 for Oct 27-30,
2026, each 15″ below ours with identical daily steps. Two rail lines,
2026-10-24 and 11-12, were 25-27 minutes off because of it.

**What it was not.** Each of these alone, or fitted together, left the
median worse or the conjunction misses in place:

| Tried | Venus median / 90% / worst |
|---|---|
| as it was | 1.35 / 5.8 / 25.5″ |
| the commentary's series 47.3′ sin g + 0.2′ sin 2g for the मन्दफल | 17.7 / 92 / — |
| each मन्द or शीघ्र entry ±1 असु | no entry below 25 values over 5″ |
| the मन्द or शीघ्र rows fitted continuously | corrections under 0.03 असु; 90% 5.8″ → 4.0″ at best |
| apogee moving forward alone | 1.51 / 6.1 / 15.3″ |
| apogee, mean and mean rate fitted together | 1.61 / 2.9 / 4.6″, but the median worsens |
| the Sun's equation amplitude for Venus alone, with the apogee | 2.19 / 3.6 / 8.3″ |

The शीघ्र row cannot be interpolated other than linearly: its second
differences near 170° are 77-95 असु, so a smooth reading would be a degree
out. The books use the same table and the same linear reading; what moves
is the केन्द्र they enter it with.

**The pattern.** Divided by the row's slope, the residual is a
heliocentric error, constant within each 10° segment, and it has two parts:

- 4.4″ × the मन्द row's slope (असु per 10°): an apogee 7′ ahead of ours.
- An annual term, +4″ to +5″ in February-April, −6″ in October-November,
  in 2025, 2026 and 2027 alike: 5.7″ sin k, k the Sun's मन्दकेन्द्र. Fitted
  with the apogee it takes Venus to 0.30 / 0.8 / 1.3″.

An annual term in the heliocentric planet is a timing error: 5.7″ is 1.4
minutes of Venus's motion. Fitted as a time shift, every planet asks for
the same one: 1.42 minutes × sin k (Venus), 1.49 (Mercury), 1.35 (Jupiter),
0.9 (Saturn, which barely moves). Mercury on its own goes from 1.85 / 4.5″
to 0.41 / 0.9″.

**The cause.** The books' स्पष्ट ग्रह are for a sunrise worked out with
Ketaki's own Sun, mean and true, in the equation of time and the
declination, not the SS Sun of the printed sunrise. Ketaki's equation of
centre is 115.2′ to the SS's 130′, so its sunrise comes 0.12 + 1.33 sin k
minutes after the SS one (0.07 minutes rms beyond that). Swapping only the
true Sun gives the same sin k but a constant 1.6 minutes, which the data
reject; so do the −16′ and −34′ horizons:

| Planets' sunrise (no refraction unless given) | Mercury | Venus | Mars | Jupiter |
|---|---|---|---|---|
| SS Sun (as it was) | 1.85 / 4.5″ | 1.35 / 5.8″ | 0.91 / 1.7″ | 0.27 / 0.6″ |
| SS mean, Ketaki true Sun | 3.26 / 7.3″ | 1.52 / 5.8″ | 1.36 / 2.3″ | 0.31 / 0.7″ |
| SS mean, Ketaki true Sun, −16′ | 0.49 / 1.6″ | 1.25 / 3.9″ | 0.29 / 0.7″ | 0.23 / 0.5″ |
| **Ketaki mean and true Sun** | **0.32 / 0.9″** | 1.42 / 3.6″ | **0.26 / 0.6″** | **0.24 / 0.4″** |
| Ketaki Sun, −16′ | 2.87 / 5.5″ | 2.26 / 6.3″ | 1.15 / 2.2″ | 0.26 / 0.6″ |

(median / 90%). That leaves Venus's apogee. Ketaki p52 has it move
backward, 28.5″ a चक्र; forward, at the same rate, it is 7′26″ further on
by 2026, and Venus goes to 0.29 / 0.8 / 3.3″, with nothing over 5″.
Scanning a constant shift of the epoch apogee instead finds the same
optimum, +420″ to +440″ (a ९।१७।४७ for ४०), and the two cannot be told apart
in two years: they differ by 6″ of apogee between 2025 and 2027,
about 0.1″ of Venus. The forward motion needs no fitted number, so it is the one
used (`APOGEE_PER_CYCLE`). Its rate is not pinned either: 24″ to 28.5″ a
चक्र fit equally.

| | Venus median / 90% / worst | Mercury | Mars |
|---|---|---|---|
| before | 1.35 / 5.8 / 25.5″ | 1.85 / 4.5 / 11.5″ | 0.91 / 1.7″ |
| Ketaki's Sun in the sunrise | 1.42 / 3.6 / 12.9″ | 0.32 / 0.9 / 2.5″ | 0.26 / 0.6″ |
| and Venus's apogee forward | **0.29 / 0.8 / 3.3″** | 0.32 / 0.9 / 2.5″ | 0.26 / 0.6″ |

The rail follows: 155 of 164 lines within a minute (145 before), 101 exact
(78); the 2026-10-24 Venus line goes from 27 minutes to 4, 11-12 from −25 to
−10, and every line is within 10″ of position at the planet's speed (30″
before). Station times move by under 35 minutes (Jupiter's, which barely
moves, is the most).

**Still open.** Venus a month after the October 2026 conjunction is −2″ to
−3″ (book below ours), 1″ heliocentric at the row's slope: the p16 values
above are now 2.3-3.0″ out. A time shift fitted per planet asks for 1.42-1.49
minutes × sin k against Ketaki's 1.33, and a constant 0.15-0.25 minutes
against 0.12, so the books' sunrise may differ from ours in some smaller
way (the obliquity, the Lahiri shift, the iteration). The Mars value on
2027-01-08 (2083 p21) prints ४:१६:२६:४१; ours is 40.45″ and renders as ४०.
