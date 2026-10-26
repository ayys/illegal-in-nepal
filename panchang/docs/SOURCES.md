# Sources

Every value the code is checked against comes from one of the sources below.
Each test dict and data row records the page it came from.

## The national panchang books (राष्ट्रिय पञ्चाङ्ग)

These are published by the Nepal Panchang Nirnayak Bikas Samiti (नेपाल
पञ्चाङ्ग निर्णायक विकास समिति).

### 2083 (FORMAT-2083-A): the main reference

- **URL:** <https://giwmscdnone.gov.np/media/pages/files/FORMAT-2083-A_7f75xmb.pdf>
- **Page numbering:** PDF page = book page. Page 1 is the cover, and
  fortnights start on page 2.

| Book page | Fortnight | What was read | Test data (`test_panchanga.py`) |
|---|---|---|---|
| 2–3 | वैशाख शुक्ल and कृष्ण (Apr 14 – May 1, 2026) | Tithi, nakshatra and yoga ends; karana; sunrise and sunset; Sun and Moon spashta | `BOOK`, `KARANAS`, `SUN`, `SUN_MOON`, `HEADERS` |
| 2, 4–7, 20 | वैशाख, शुद्ध/अधिक ज्येष्ठ, पौष | Page headers: lunar month (with अधिक/शुद्ध), paksha, Nepal Sambat, Gregorian span, ritu | `HEADERS` |
| 16 | कार्तिक कृष्ण (Oct 27 – Nov 9, 2026) | Limb ends; Sun and Moon spashta | `BOOK`, `SUN_MOON` |
| 20 | पौष कृष्ण | Sunrise and sunset | `SUN` |
| 21 | पौष शुक्ल (Jan 8 – 22, 2027) | Every column: limb ends, karana, आनन्दादि, दिनमान, sunrise and sunset, lagna table, स्पष्ट ग्रह (Sun, Moon, Rahu), बेलान्तर, the Sun's pada rail | `BOOK`, `KARANAS`, `ANANDADI`, `DINAMANA`, `SUN`, `LAGNA`, `SPASHTA`, `SUN_PADAS`, `SUN_MOON` |

The page layout in `render.py` (1007.01 × 555.591 pt, column widths) was
measured from this PDF.

### 2082 (npnbs_2082): cross-year check

- **URL:** <https://giwmscdnone.gov.np/media/pages/files/npnbs_2082_ussfian.pdf>
- **Page numbering:** the same as 2083.

| Book page | Fortnight | What was read | Test data |
|---|---|---|---|
| 3 | वैशाख शुक्ल (Apr 2025) | Limb ends; स्पष्ट ग्रह | `BOOK_2082`, `SPASHTA_2082` |
| 20 | माघ कृष्ण (Jan 2026) | Limb ends; स्पष्ट ग्रह; Makara sankranti after sunset (2082 माघ starts Jan 15) | `BOOK_2082`, `SPASHTA_2082`, `data/month_starts.csv` |

The 2082 book was not used to fit anything except `MOON_APOGEE_CORRECTION`
and `ketaki.RAHU_OFFSET`, which it shares with 2083 (see
[CALIBRATION.md](CALIBRATION.md)).

### The स्पष्ट ग्रह tables of both books: Mars to Saturn

Every fortnight page prints a स्पष्ट ग्रह row for every day.
`data/book_planets.csv` holds 1841 of their Mars–Saturn values and 359 of राहु (both books,
nearly every page), each with its book and PDF page:

- **hand:** all five planets on 2083 p21 (Jan 8-12, 2027), and Mercury on
  2082 pp6-8 (Jun 12 – Jul 24, 2025) and p12 (Sep 10, 2025, where the OCR
  read ७ as १);
- **ocr:** cells two independent OCR passes read identically (the PDFs have
  no text layer; research/planets/book-ocr/ has the scripts), less 20 more
  than 15′ off, gross misreads of a sign or degree digit.

Checked in `test_ketaki.py`; method in [CALIBRATION.md](CALIBRATION.md#5-ketaki-planets).

### Older books: the archive.org "Nepali patro collection"

- **Item:** <https://archive.org/details/2081_20240828>
- **Download pattern:** `https://archive.org/download/2081_20240828/{year}.pdf`
- **Format:** scans, one image per PDF page. In
  [`data/`](../data/) files, `pdf_page` is the 1-based PDF page.

Books read so far, and what was read from them:

| BS | Read for | Rows |
|---|---|---|
| 2031, 2032, 2033, 2035 | Sankranti ghati and pala for most signs | `data/book_sankrantis.csv` (26 rows) |
| 2035 | ज्येष्ठ start (p4); माघ start, Makara after sunset (p21) | `data/month_starts.csv` |
| 2046 | Kumbha sankranti, फागुन start (p21) | both CSVs |
| 2051 | 9 sankrantis; साउन start, Karka before the next sunrise (p8) | both CSVs |
| 2062 | 11 sankrantis; जेठ start (p5); कात्तिक start (p15) | both CSVs |
| 2066 | Mina sankranti exactly at the night midpoint, चैत start (p25) | both CSVs |
| 2073 | Kumbha sankranti, फागुन start (p24) | both CSVs |
| 2076 | 9 sankrantis, including 2077 Mesha; पुस start (p20) | both CSVs |

Other books in the item:

- **Unreadable:** 2016, 2020, 2022, 2025, 2028 and 2029 are in the item, but
  the scans are too low-resolution to read pala. Better copies of 2016 and
  2028 are listed below.
- **Read for sankrantis:** 2031–2033, 2035, 2038–2046, 2051, 2058–2063,
  2065–2073 and 2076. 2064 prints clock times only, but its दिनमान column
  fixes its sunrise convention.
- **Not yet read:** 2036, 2037, 2047–2050, 2052–2057, 2074, 2075 and
  2077–2079. None of them sits at an era boundary any more; the open
  boundaries are in 1988–2015 and 2017–2027, which this item doesn't cover
  readably.

### Older books elsewhere

| Book | Where | Used for |
|---|---|---|
| 1986 | British Library Endangered Archives Programme, <https://eap.bl.uk/archive-file/EAP1485-1-3-127> | the 1975 era (11 sankrantis; तुला has no pala) |
| 1987 | <https://eap.bl.uk/archive-file/EAP1485-1-6-123> | the 1975 era (12 sankrantis) |
| 1995 | <https://eap.bl.uk/archive-file/EAP1485-1-3-77> | not used: computed for another place (below) |
| 2016 | <https://eap.bl.uk/archive-file/EAP1485-1-3-45> | the 2005 era (12 sankrantis) |
| 2028 | <https://archive.org/details/nepali-patro-2028> | the 2017 era, with the 2031–2044 books (12 sankrantis) |

The EAP1485 almanacs are privately held copies, and some were computed for
places other than Kathmandu. The 1986, 1987 and 2016 books pass the दिनमान
check in [CALIBRATION.md](CALIBRATION.md#31-which-sunrise-the-books-count-from)
(Kathmandu, geometric horizon, within 3 pala in July and January, 6 on
part of the 2016 book's July page).

The 1995 book (readings in `research/oldbooks/read/readings-1995.csv`) is
not a Kathmandu calculation. Its 12 दिनमान fit a geometric horizon at
latitude 29.1° (4 pala rms; at Kathmandu's 27.7° they are off by up to 18 pala), and
its sankrantis, counted from that place's sunrise, match the 1975 era's
offsets at longitude 81.0° E (scatter 7 pala). That is far-western Nepal,
around Doti and Achham. The longitude assumes the 1975 offsets, so the book
can't test them.

The EAP1485 project holds more Nepali almanacs of this period. A readable
book from 2017–2027 (especially 2018) or 1988–2015 would replace the two
boundaries that are still set by the month tables.

**How to read a book.** Render a page at 300 dpi and OCR it:

```
pdftoppm -r 300 -f N -l N book.pdf page
tesseract page.ppm out -l nep
```

OCR of these scans is noisy. Use it only to *find* the page, by searching
the text for संक्रान्ति. Then read the ghati and pala from the image itself.
The value counts from the sunrise of the row it is printed in, so each row
of `book_sankrantis.csv` stores it with `sunrise_day`, the Gregorian date of
that row.

## Month-start coverage, BS 1975-2083

Phase 1 of verifying every month start against a primary source:
`research/sources/inventory.py` writes [`data/sources.csv`](../data/sources.csv),
one row per (year, source), with whether we have the file and whether it
reads. By the best source a year has:

| Best source | Years | Which |
|---|---|---|
| The committee's own book | 2 | 2082-2083 |
| A printed almanac | 59 | 1986-87, 1995, 1997, 2016, 2020, 2022, 2025, 2028-29, 2031-33, 2035-69, 2071-81 |
| A handwritten almanac only | 6 | 1975, 1983, 1990, 1991, 1999, 2001 (EAP1485) |
| No book found | 42 | 1976-82, 1984-85, 1988-89, 1992-94, 1996, 1998, 2000, 2002-15, 2017-19, 2021, 2023-24, 2026-27, 2030, 2034, 2070 |

Notes on the sources:

- **The committee** (formed by the 2077 order in research/npns/) publishes
  only 2082 and 2083 online. Earlier years are other publishers' almanacs.
- **The printed almanacs** of 2016, 2020, 2022, 2025, 2028 and 2029 in the
  archive.org collection are too coarse to read pala, but गते and dates may
  still read. The 2073-2081 uploads are private almanacs (तोयनाथ, सूर्य, हिमाल).
- **EAP1485** lists 28 more almanacs without a year. 11 are on disk
  (handwritten; the year is in a sideways title line), 17 are listed only.
  eap.bl.uk now answers scripts with a bot challenge, so further files need
  downloading by hand in a browser.
- **The online calendars are not independent.** nepali-calendar.com and
  ashesh.com.np print the same tithis day for day, and both give 2018 पुस 1
  as 1961-12-15, as both Python tables do. They count as one witness of
  unknown provenance.
- **The three unexplained misses** against the tables (1977/7, 1989/8,
  2018/9) all fall in years with no book.

**Phase 2: reading the month starts from the books.** Each fortnight page
prints गते in its first column and the Gregorian day (ता., in Latin digits)
in its last. So a month start is the row where गते returns to १, and any
row of a month fixes it: गते g beside day d puts गते 1 at d − (g − 1).

Automatic OCR fails on these scans: they are photographs, with skew, ruled
lines and Devanagari beside Latin digits. `research/sources/sheets.py YEAR`
instead stacks the day tables three pages to a sheet and prints our
predicted dates, and the readings are made by eye. Each one is recorded in
[`data/month_starts_verified.csv`](../data/month_starts_verified.csv) with
its book, PDF page and what the row says, and
`test_month_starts_read_from_books` holds the generator to all of them.

So far: the 2045 book, all 13 month starts (2045 बैशाख to 2046 बैशाख),
every one as predicted. That is 9 sheets per book. 36 more local books are
ready, and about 30 more need downloading from archive.org.

## Online calendars (checked by hand)

| Site | URL pattern | Used for |
|---|---|---|
| Drik Panchang | `https://www.drikpanchang.com/nepali/calendar/nepali-patro.html?solar-date=01/MM/YYYY` | 1993 साउन; the 64 future months where the two libraries disagree |
| nepali-calendar.com | `https://nepali-calendar.com/{BS year}/{month name}` (BS 1969 on) | 1993 साउन (e.g. <https://nepali-calendar.com/1993/Shrawan>) |

Every date taken from them is a row in `data/month_starts.csv`, with the
URL in the `source` column.

## BS lookup tables (Python libraries)

These are hand-maintained tables of month lengths. They are compared
against in `build_status.py`, not used by the generator.

| Library | PyPI | Range compared |
|---|---|---|
| nepali-datetime | <https://pypi.org/project/nepali-datetime/> | BS 1975–2100 |
| py-nepali | <https://pypi.org/project/nepali/> | BS 2000–2099 |

## Astronomy references

- **Surya Siddhanta.** Chapter 1 (mean motions, epoch) and chapter 2 (sine
  table, manda correction). The standard English translation is Burgess
  (1860), which is in the public domain.
- **Lahiri ayanamsha.** 23°51′25.53″ at J2000 with IAU 1976 precession, as
  in the Swiss Ephemeris (`SE_SIDM_LAHIRI`).
- **Mean lunar node and obliquity.** Meeus, *Astronomical Algorithms*,
  2nd ed., chapter 22.
- **केतकी ग्रहगणितम्** (V. B. Ketkar, 1898), for Mars to Saturn: the 2001
  Chaukhamba reprint with Datta Raj's commentary,
  <https://archive.org/details/KetakiGrahaGanitam> (PDF page = book page + 6).
  क्षेपक and ध्रुवक pp48-51, mean motions pp53-62, कर्ष p75, मन्दफल pp95 and
  156-158, स्पष्ट मन्दकर्ण p167, शीघ्रफल pp171-172, शीघ्रकर्णांक p173,
  the शीघ्र step pp177-181, worked example pp158-159. The committee's
  notices requiring it ("केतकीय ग्रहगणितबाट") are in research/npns/.
