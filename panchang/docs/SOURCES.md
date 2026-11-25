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

- **Coarse:** 2016, 2020, 2022, 2025, 2028 and 2029 are low-resolution
  scans (pages of about 730 px). Upscaled 2–3 times, the sankranti line in
  the notes column is legible on most pages: 2020 (10 signs), 2022 (3),
  2025 (4) and 2029 (3) are in `data/book_sankrantis.csv`, with the pages
  whose pala can't be made out left out (CALIBRATION.md §3.2). Better
  copies of 2016 and 2028 are listed below.
- **Read for sankrantis:** 2031–2033, 2035, 2038–2046, 2051, 2058–2063,
  2065–2073 and 2076. 2064 prints clock times only, but its दिनमान column
  fixes its sunrise convention.
- **Not yet read:** 2036, 2037, 2047–2050, 2052–2057, 2074, 2075 and
  2077–2079. None of them sits at an era boundary any more; the open
  boundaries are in 1988–2015, 2017–2019 and 2021, which this item doesn't
  cover (it has no book of those years).

### Older books elsewhere

| Book | Where | Used for |
|---|---|---|
| 1986 | British Library Endangered Archives Programme, <https://eap.bl.uk/archive-file/EAP1485-1-3-127> | the 1975 era (11 sankrantis; तुला has no pala) |
| 1987 | <https://eap.bl.uk/archive-file/EAP1485-1-6-123> | the 1975 era (12 sankrantis) |
| 1995 | <https://eap.bl.uk/archive-file/EAP1485-1-3-77> | not used: computed for another place (below) |
| 2016 | <https://eap.bl.uk/archive-file/EAP1485-1-3-45> | the 2005 era (12 sankrantis) |
| 2028 | <https://archive.org/details/nepali-patro-2028> | the 2021 era, with the 2022, 2025, 2029 and 2031–2044 books (12 sankrantis) |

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
book from 1988–2015, 2017–2019 or 2021 would replace a boundary that is
still set by the month tables (CALIBRATION.md §3.3). The handwritten
EAP1485 पात्रो of 1999 (1-3-13) and 2001 (1-3-9) are on disk, but they are
handwritten: the 1999 one is a scroll tippani written diagonally in a
small hand, not a printed table. Neither has been read.

The archive.org "Bikram Samvat 1997" book prints its sankrantis too
(`data/book_sankrantis_other.csv`). They fit no era, so they are kept apart
(CALIBRATION.md §3.5).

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
  unknown provenance. Their week grids are drawn separately, though, and in
  9 of the 504 no-book months they put गते १ on different days (phase 3
  below).
- **The three unexplained misses** against the tables (1977/7, 1989/8,
  2018/9) all fall in years with no book. Phase 3 below works through them;
  2018/9 is now settled by the 2020 book's era.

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

**How far the readings can be trusted: a blind re-reading.** `sheets.py`
prints our predictions beside the crops, so every reading above was made by
someone who knew the expected day. To measure what that cost, 118 months were
read again without it (November 2026).

- *The sample.* `research/sources/blind_sample.py` (seed 20261125) draws
  100 rows at random, one from each book and the rest from all rows left. It
  adds the 20 book-read months nearest their boundary (3 were already drawn)
  and 2031 माघ, and prints only book, month and PDF page.
- *The reading.* Every page was read from the original scan, with no
  predictions shown (`sheets.py --blind` leaves them out). गते १, the weekday
  and the ता. were written to
  [`data/month_starts_blind.csv`](../data/month_starts_blind.csv), which was
  committed before the answers were opened.
- *The result.* All 117 sampled rows agree with
  `month_starts_verified.csv`: 100 of 100 at random and 20 of 20 near a
  boundary. There were no disagreements and no unreadable rows. 2031 माघ reads
  Wednesday 15 January 1975, as `margins.BOOK_DISAGREES` has it and against
  the generator's 14th (that answer was known beforehand, so it isn't blind).
  115 of the 118 show गते १ itself; the other three (2022 भदौ, 2046 असोज,
  2058 बैशाख) had to be counted there too.
- *The error rate.* No error in 100 random rows puts the share of wrong dates
  in the 784 below 2.7% at 95% confidence, at most 21 rows; the best estimate
  is zero. A one-day slip needs the ता. and the weekday, printed in separate
  columns, to be misread together, and in all 118 the two agree.
- *What it doesn't cover.* The blind reader was the same kind of reader (a
  Claude session, by eye), so a digit that misleads both times would go
  unseen, and it knew that a month starts around the 12th to the 18th. It
  tests the readings, not the books: a misprint is read as printed. Nor does
  it test what was left out. The months that the books read so far should
  have but that have no row are 2031 माघ (a disagreement, kept in
  `BOOK_DISAGREES`), 1997 चैत (and the next बैशाख), the next बैशाख of 2016,
  2043 बैशाख and जेठ, and 2050 फागुन, चैत and the next बैशाख. The notes
  from the first reading give a missing or faded page for most of them, but
  those pages were not looked at again here.

**Direct and inferred rows.** A row is *direct* when गते १ and its ता. were
both seen on a page. As first recorded, 733 of the 784 were; 42 were
*inferred* from another गते, and 9 had गते १ and its weekday but the ता.
counted or faint. Many of those were on a neighbouring page, or right of the
.52 crop, rather than lost. The blind reading found गते १ and its ता. for 10
of the 51. Another 14 were looked up after the comparison, so those are not
blind, and are noted as such in the `reading` text. All 24 agree. That leaves
**757 direct, 1 with the ता. counted (2060 बैशाख in the 2059 book) and 26
inferred**. The last two kinds now begin `गते १ read, day counted:` or
`inferred:` in the `reading` column.

The 784 rows cover 723 months, and 22 of those have no direct row in any
book. Counting within a month is exact. Counting across one isn't, since the
month might have run a day longer, and four of the 22 rest on that: 2016 चैत,
2021 बैशाख, 2026 बैशाख and 2070 बैशाख. Their book's last गते is the day
before, and no other book reads them. In the 2025 book that row is followed
by one with no गते or ता. whose weekday (र.) fits 2026 बैशाख १, 13 April.

**Phase 3: the years with no book.** For the 42 years in the last row of
the coverage table, `research/sources/online.py` reads every month of both
online calendars (504 months each; the pages are cached in
`research/sources/cache/`, not in git) into
[`research/sources/online.csv`](../research/sources/online.csv), and
`research/sources/phase3.py` compares them with `panchanga.month_starts`
and the two Python tables (nepali-datetime for all 42 years, py-nepali from
2000, as in `research/bscmp/starts.json`). Both sites wrap the last days of
a long month into the first row of the grid, so the start is read from the
cell whose गते is १, not from the first cell.

All five sources agree in 491 of the 504 months. These are the 13 others:

| Month | Ours | nepali-calendar.com | ashesh.com.np | nepali-datetime | py-nepali | Sankranti vs. its boundary |
|---|---|---|---|---|---|---|
| 1977 कात्तिक | Oct 17, 1920 | 17 | 17 | **16** | – | 25 pala past the night midpoint |
| 1989 भदौ | Aug 16, 1932 | **17** | 16 | 16 | – | 21 ghati before it |
| 1989 मंसिर | Nov 16, 1932 | 16 | 16 | **15** | – | 15 pala past it |
| 1993 साउन | Jul 15, 1936 | 15 | 15 | **16** | – | कर्कट, 39 pala after sunrise |
| 2005 फागुन | Feb 12, 1949 | 12 | **13** | 12 | 12 | 36 ghati before it |
| 2006 फागुन | Feb 12, 1950 | 12 | **13** | 12 | 12 | 21 ghati before it |
| 2007 फागुन | Feb 12, 1951 | 12 | **13** | 12 | 12 | 5 ghati before it |
| 2010 साउन | Jul 16, 1953 | **15** | 16 | 16 | 16 | कर्कट, 23 ghati after sunrise |
| 2010 भदौ | Aug 17, 1953 | **16** | 17 | 17 | 17 | 6 ghati past it |
| 2010 माघ | Jan 14, 1954 | **13** | 14 | 14 | 14 | मकर, 32 ghati after sunset |
| 2010 चैत | Mar 14, 1954 | **13** | 14 | 14 | 14 | 30 ghati before it |
| 2014 असार | Jun 14, 1957 | 14 | **15** | 14 | 14 | 21 pala before the night midpoint |
| 2018 पुस | **Dec 16, 1961** (now Dec 15) | 15 | 15 | 15 | 15 | 54 pala past the night midpoint (now 36 before) |

Bold marks the odd one out. What they come to:

- **Site grid slips (1989 भदौ, 2005–2007 फागुन, 2010 ×4).** Each sankranti is
  hours from its boundary, so no convention could move the month. Each
  is also contradicted by the same site's previous page: its last गते, plus
  one, falls on our date (except 2010 भदौ, where nepali-calendar.com's
  साउन page ends two days short). These are errors in drawing the grid.
- **Table errors already known (1993 साउन).** In
  [VERIFICATION.md](VERIFICATION.md#known-errors-in-the-reference-tables).
- **2014 असार, a close call.** ashesh alone puts it on the 15th, and its
  जेठ page agrees with it; nepali-calendar.com and both tables say the 14th,
  as we do. The मिथुन sankranti is 21 pala before the night midpoint under
  the 2005 era (offset −0.386 ghati, from the 2016 book's −0.40). An offset
  of −0.034 or later would flip it; the 2060 and 2063 eras would, but no
  book of 1975–2059 reads one. One witness against three: left as it is.
- **The three table misses (1977 कात्तिक, 1989 मंसिर, 2018 पुस).** Below.

Every other no-book month agrees across all five, including the बैशाख
1 of 2021, 2023, 2026, 2030 and 2034, which the previous year's book also
prints (`data/month_starts_verified.csv`).

**The three table misses.** All three are night-midpoint cases (none is a
कर्कट or मकर sankranti), so the rule in `panchanga._month_start` that
decides them is "a sankranti after the midpoint of the night belongs to the
next day". The horizon can't matter: the midpoint is sunrise + 30 ghati +
half the दिनमान, and a lower horizon moves sunrise earlier by exactly as
much as it lengthens half the day. So each case turns on one number, the
era's offset for that sign, and the books' value for it.

| Month | Sign, era | Our sankranti (NST) | Past the midpoint | Offset now | Offset that would flip it | Who says what |
|---|---|---|---|---|---|---|
| 1977 कात्तिक | तुला, 1975 | 23:58 on Oct 16 | 25.1 pala | −0.687 | −1.106 or earlier | sites: 17th (ours); nepali-datetime: 16th |
| 1989 मंसिर | वृश्चिक, 1975 | 23:53 on Nov 15 | 14.8 pala | −0.826 | −1.072 or earlier | sites: 16th (ours); nepali-datetime: 15th |
| 2018 पुस | धनु, 2017 | 00:19 on Dec 16 | 53.7 pala | +0.594 | −0.301 or earlier | sites and both tables: 15th |

- **1977 कात्तिक.** The 1975 era's तुला offset is the 1987 book's alone
  (the 1986 book prints "४।" with no pala). No era's तुला offset reaches
  −1.106; the nearest is the 2017 era (−0.867), still 14 pala past. Moving
  तुला across the whole 1975 era (1975–2004) by 25 to 151 pala earlier
  would fix 1977 and break no other table month, so the tables don't rule
  the change out; the 1987 book does, unless the 1977 book used something
  else.
  The online witness agrees with us.
- **1989 मंसिर.** वृश्चिक is read in both the 1986 and 1987 books, which
  agree to 4 pala, two years before. It would need to be 15 pala earlier in
  1989. Again the online witness agrees with us, and only nepali-datetime
  has the 15th.
- **2018 पुस.** Every witness says the 15th. Our धनु offset comes from the
  2028–2044 books (2028 +0.63, 2033 +0.58); the 2016 book's +0.02 still
  gives the 16th (18 pala past). Only the 1975 era (−0.526, 13.5 pala
  before) and the 2045 era (−0.456, 9.3 pala before) give the 15th. Moving
  the 2017 era boundary can't help, since 2018 falls after it whichever
  of 2017–2027 the boundary is in, and the 2005 era also gives the 16th. So the 2018 book used a धनु offset at
  least 0.9 ghati earlier than the 2028–2044 books and 0.3 earlier than the
  2016 book, or a different rule.
  This is the case a 2017–2027 book would settle.
  **Settled by the 2020 book.** It prints धनुष्यर्कः १३।१६ (p17), a raw
  offset of −0.90 ghati, 0.6 ghati past the −0.301 needed. Its other signs
  fit neither the 2016 nor the 2028–2044 table, so it gets an era of its
  own from 2017 (CALIBRATION.md §3.3), and 2018 पुस now starts on the 15th,
  36 pala before the midpoint.

*Clock midnight instead of the night midpoint?* 1977 कात्तिक (23:58 NST) and
1989 मंसिर (23:53) both fall just before civil midnight, so a rule on the
clock would give nepali-datetime's dates. Against all 1308 months of
1975–2083, NST midnight leaves 6 misses (1988 फागुन, 1993 साउन, 2018 पुस,
2046 फागुन, 2066 चैत, 2073 फागुन) where the night midpoint leaves 4,
and it breaks three months read from books (2046 फागुन, 2066 चैत, 2073
फागुन, all printed at or before the night midpoint but after 00:00 NST). Indian time
(UTC+5:30) and Kathmandu mean time do worse (15 and 6). Between 1975 and
2044 only three months outside कर्कट and मकर separate the two rules: 1977 कात्तिक, 1988 फागुन
and 1989 मंसिर. No book we have covers them, and the online witness takes
the night midpoint's side in all three. So the night midpoint stays, and
none of the three misses gives a reason to change the generator. (These
counts predate the 2020 book's era, which takes 2018 पुस off both lists:
under it the sankranti is at 23:43 NST on Dec 15.) Only a book
of 1977, 1989 or 2017–2027 would.

## Month-start margins: which dates are certain

`research/sources/margins.py` writes
[`data/month_start_margins.csv`](../data/month_start_margins.csv): every
month start of BS 1975–2100 (1512 months), with how far its sankranti
falls from the boundary that decides its day in `panchanga._month_start`
(sunrise for कर्कट, sunset for मकर, the night midpoint for the rest). The
distance is in pala (1 pala = 24 s), and a negative distance means the
sankranti falls before the boundary. The CSV also lists every witness for
each month. `test_month_start_margins` fails if a month's status or its
reason for being at risk changes without the file being regenerated.

**The error bound: 11 pala (4.4 minutes).** It is measured from every
sankranti a book prints:

- The 224 readings in `data/book_sankrantis.csv` (books 1986–2076):
  ours − book is at most 4.0 pala (2031 मकर), with an rms of 1.1 pala.
- The 2083 committee book's five sign entries (`SUN_PADAS`), printed to
  the minute, are within 0.4 minutes.

The boundary itself can be off by as much as the दिनमान is. The books'
दिनमान differs from ours by up to 3.2 pala (CALIBRATION.md §3.1), which
moves sunset by up to 3.2 pala and the night midpoint by half that. So the
worst case is 4.0 + 3.2 = 7.2 pala, and with a safety factor of 1.5 the
bound is 11 pala. (It was 10 pala, from a 3.5-pala worst reading, before
the 2031 मकर reading was added; no month changes status between the two.)

That bound only holds where a book fixes the era. The years between two
read books of different eras (1988–2015 between 1987 and 2016, 2017–2019
between 2016 and 2020, and 2021 between 2020 and 2022) are computed under
both eras. A month whose day depends on which era applies is at risk,
whatever its margin. The 1997 book, whose sankrantis fit no era
(CALIBRATION.md §3.5), counts as a neighbour with its own table, so
1988–1996 and 1998–2015 are also computed under it.

**Result: 1500 of 1512 month starts are certain.** Each of those has a margin of more than 11
pala (the smallest is 11.5), the same day under every era its year could
follow, and no book or unanimous witness against it. These 12 are at risk:

| Month | Ours | Sankranti | Why | Evidence | Would settle it |
|---|---|---|---|---|---|
| 1981 चैत | Mar 14, 1925 | मीन, 0.2 pala past the night midpoint | margin | Both sites and nepali-datetime agree | A 1981 book (none found) |
| 1998 असोज | Sep 16, 1941 | कन्या, 11 pala before the midpoint; the 2005 era and the 1997 book's table give Sep 17 | era | Both sites and nepali-datetime agree | A 1998 book (none found) |
| 2004 कात्तिक | Oct 17, 1947 | तुला, 24 pala before the midpoint; the 2005 era gives Oct 18 | era | Both sites, nepali-datetime and py-nepali agree | A 2004 book (none found) |
| 2018 पुस | Dec 15, 1961 | धनु, 36 pala before the midpoint (2017 era, from the 2020 book); the 2005 era gives Dec 16 | era | All witnesses agree (phase 3 above) | A 2017, 2018 or 2019 book (none found) |
| 2027 बैशाख | Apr 14, 1970 | मेष, 6.6 pala past the midpoint | margin | Both sites, nepali-datetime and py-nepali agree | A 2026 or 2027 book (none found) |
| 2028 साउन | Jul 17, 1971 | कर्कट, 0.6 pala after sunrise | margin | **Book confirms** (2028 p7) | settled |
| 2031 माघ | Jan 14, 1975 | मकर, 72 pala before sunset | book | **Book disagrees**: it starts माघ on Jan 15 (2031 p22). Both tables agree with ours ([VERIFICATION.md](VERIFICATION.md#a-book-against-the-model-2031-माघ)) | The book's own choice; no consistent rule gives it (CALIBRATION.md §3.6) |
| 2062 जेठ | May 15, 2005 | वृष, 2.3 pala past the midpoint | margin | **Book confirms** (2062 p5); py-nepali says May 14 | settled |
| 2066 चैत | Mar 14, 2010 | मीन, 0.3 pala before the midpoint | margin | **Book confirms** (2066 p25) | settled |
| 2083 असोज | Sep 17, 2026 | कन्या, 5.3 pala before the midpoint | margin | **Committee book confirms** (2083 p13) | settled |
| 2089 कात्तिक | Oct 17, 2032 | तुला, 2.0 pala before the midpoint | margin | nepali-datetime and py-nepali agree | The committee's 2089 book |
| 2093 माघ | Jan 15, 2037 | मकर, 1.4 pala after sunset | margin | py-nepali agrees; nepali-datetime and Drik Panchang say Jan 14. Drik's sunset is the upper limb's, about 3 pala later than the books' ("Drik Panchang" below) | The committee's 2093 book |

Of the 12, books settle five: four confirm our date, and one (2031 माघ)
disagrees, which is documented as the book's own choice. Seven are open.
Five of those are past months in years with no book found (1981, 1998,
2004, 2018, 2027); in all five, every witness agrees with our date. Two are
future months that will be settled when the committee's book for that
year comes out (2089, 2093).

How each open case stands:

- **1981 चैत.** मीन, 0.2 pala past the midpoint under the 1975 era. Two
  independent tables agree on मीन: the 1986–1987 books (−0.316) and the
  2020 book (−0.306, 0.6 pala later still). A knife edge no book reaches.
- **1998 असोज, 2004 कात्तिक.** The witnesses rule out the 2005 era for
  both, and the 1997 book's table for 1998. That is how the 2005 era's
  start is bounded (CALIBRATION.md §3.3). Only those years' own books
  would show what they printed.
- **2018 पुस.** Settled by the 2020 book, in the witnesses' favour. It stays
  on the list only because 2017–2019 have no book, and the 2016 book's
  table would give Dec 16.
- **2027 बैशाख.** Now bracketed by the 2025 and 2028 books, both in the
  2021 era, so it is no longer an era case. Its मेष offset is the mean of
  four books (2025, 2028, 2032, 2035), which scatter about it by −1.2 to
  +2.6 pala; the margin is 6.6 pala, inside the bound but outside that
  scatter.
- **2089 कात्तिक** (2.0 pala before the midpoint) **is the safer of the
  two future cases.** In every तुला sankranti the plain-SS books print
  (2063–2076, 8 readings) the book's moment is 0.3–1.6 pala *earlier*
  than ours, which moves it further from the midpoint. The midpoint
  doesn't depend on the horizon (§3.1 of CALIBRATION.md), so the
  committee's दिनमान can't move it. A flip needs the committee to print
  it at least 2 pala later than we compute, against all eight.
- **2093 माघ** (1.4 pala after sunset) **stays open.** The plain-SS
  books print मकर 0.2 pala later to 1.1 pala earlier than ours (mean
  0.8 earlier), and from 2064 their दिनमान runs about 1.2 pala short of
  ours (CALIBRATION.md §3.1), which puts their sunset about 0.6 pala
  earlier. Together these leave about 1.2 pala after sunset, so January 15
  is the better guess, but by less than the rounding of a printed pala.
  Nothing found here changes either case: both fall in the plain-SS era,
  which no finding touched.

**What "certain" assumes.**

- **The era holds through unread years.** In 1975–1985 the 1986–1987
  books' era is extended backwards, since no earlier book has been read.
  The eras of different book series differ by up to 2.9 ghati in a sign,
  so a convention that no book we have shows could reach further than
  11 pala. The 1997 book shows that this happens. In years with no book
  of their own, these past months are certain but within 1 ghati of their
  boundary: 1977 जेठ, कात्तिक and माघ, 1988 फागुन, 1989 मंसिर, 1991 पुस,
  1993 साउन, 2000 बैशाख, 2002 भदौ, 2008 माघ and चैत, 2014 असार, and
  2019 फागुन. Of these, 1977 कात्तिक and 1989 मंसिर are the
  nepali-datetime misses in phase 3, where the online calendars agree with
  ours.
  The EAP1485 books of 1975, 1983, 1990, 1991, 1999 and 2001 would test the
  eras behind them. All six are now on disk (`research/oldbooks/eap/`), but
  they are handwritten (the 1999 one, looked at, is a diagonal scroll
  tippani) and have not been read.
- **The committee keeps plain SS after 2083.** The plain-SS era (from 2063)
  matches every book read from 2063 to 2083. The future months within 1 ghati
  of their boundary are 2085 बैशाख, 2087 भदौ, 2089 जेठ, 2093 चैत and
  2099 असार.

## Drik Panchang: a computed calendar, not a witness to the books

drikpanchang.com publishes a Nepali Patro
(`nepali-patro.html?solar-date=01/MM/YYYY&geoname-id=1283240` for
Kathmandu). Each page grids one BS month, with the edges of the months on
either side. It was checked as a possible source of truth for the months
no book settles. **Verdict: it isn't one.** Drik computes the month starts
by its own convention, which is not the books'. Where the books' conventions
decide the day, it disagrees with them. Those are exactly the months it
would be asked to settle.

**What Drik computes.** Each point below was found from its pages, and
`research/sources/drik.py` models it:

- **The sankranti.** Drik uses the Surya Siddhanta Sun, not Lahiri. Its
  2083 कात्तिक starts on Oct 18, 2026, the SS day (तुला at 10:31). Lahiri
  gives Oct 17 (20:07 that evening, before the night midpoint).
- **No era offsets.** Drik uses none of the per-sign offsets the books
  carry before 2063 (`SANKRANTI_ERAS`).
- **Sunrise and sunset of the Sun's upper limb, with refraction (−50′).**
  The times it prints for Kathmandu match the Swiss Ephemeris upper-limb
  times to the minute (06:05 and 17:32 on Oct 18, 2026). The books from
  2064 count from the Sun's centre at −34′ (`surya.HORIZON`), and the
  older ones from the geometric centre. Their दिनमान matches that to
  about a pala (CALIBRATION.md §3.1), and the upper limb would make each
  day about 6 pala longer.
- **Nepal's day rules.** Drik uses the night midpoint, Karka at sunrise
  and Makara at sunset, as `panchanga._month_start` does.

That model reproduces all 68 Drik readings in
[`data/drik_month_starts.csv`](../data/drik_month_starts.csv): 1993 साउन,
2083 कात्तिक and मंसिर, 2093 माघ, and the 64 future months checked for
`data/month_starts.csv`. Those readings are for Kathmandu. With New Delhi's
sunrise, Drik's default location, 2085 बैशाख and 2087 भदौ would each come
a day early. `test_drik_convention` holds the model to every reading.

**Against the books.** Of the 785 book months (the 784 in
`month_starts_verified.csv` plus 2031 माघ), Drik's convention agrees with
779 (99.2%). It disagrees with 6:

| Month | Book | Drik's convention | Why |
|---|---|---|---|
| 2016 मंसिर | Nov 16, 1959 | Nov 17 | era offset (15 pala past the midpoint without it) |
| 2035 जेठ | May 14, 1978 | May 15 | era offset (60 pala) |
| 2035 माघ | Jan 15, 1979 | Jan 14 | era offset (29 pala before sunset) |
| 2046 फागुन | Feb 12, 1990 | Feb 13 | era offset (4 pala) |
| 2051 साउन | Jul 16, 1994 | Jul 17 | era offset and horizon: the Karka sankranti falls 26 pala before the book's (geometric) sunrise, but without the 20-pala offset it falls 5 pala after the upper limb's |
| 2031 माघ | Jan 15, 1975 | Jan 14 | the book's own choice (VERIFICATION.md); Drik sides with us |

On the four near-boundary months a book confirms, it agrees: 2028 साउन,
2062 जेठ, 2066 चैत and 2083 असोज. Two caveats apply. 2066 चैत is 0.3
pala from the midpoint in both models, so Drik's own SS arithmetic could
go either way there. And only 2083 असोज has a Drik page; the other three
are its convention.

Drik's real pages for years before about BS 2077 sit behind a reCAPTCHA
(October 2026). Repeated requests are then refused outright (HTTP 403).
So the old months above come from the model, which fits every page that
could be read. They could not be checked page by page. A year's page can
be saved by hand and added with `python3 research/sources/drik.py add
PAGE.html`. `test_drik_convention` then checks it.

**The open months.** Drik's answer is its convention, plus the one page
read (2093 माघ):

| Month | Ours | Drik | What it shows |
|---|---|---|---|
| 1981 चैत | Mar 14, 1925 | Mar 14 (convention) | Nothing: no era offsets, so it says nothing about the 1981 book |
| 1998 असोज | Sep 16, 1941 | Sep 17 (convention) | The plain-SS day. It is the 2005 era's and the 1997 book's answer too, which every other witness rules out |
| 2004 कात्तिक | Oct 17, 1947 | Oct 18 (convention) | as 1998 असोज |
| 2018 पुस | Dec 15, 1961 | Dec 16 (convention) | as 1998 असोज. The 2020 book's era gives Dec 15 |
| 2027 बैशाख | Apr 14, 1970 | Apr 14 (convention) | Nothing, as 1981 चैत |
| 2089 कात्तिक | Oct 17, 2032 | Oct 17 (convention) | Agrees. The midpoint barely depends on the horizon, so this is our own model again |
| 2093 माघ | Jan 15, 2037 | **Jan 14 (page)** | The upper limb sets about 3 pala after the books' sunset, and the sankranti falls 1.4 pala after the books' sunset. The books' दिनमान rules out the upper limb, so this is a difference of convention, not evidence |

So nothing changes in the generator. Drik's answers that differ from ours
(1998, 2004, 2018 and 2093) follow from the two conventions the books
contradict. The months where it agrees (1981, 2027, 2089) were decided
under a convention that ignores the eras, so its agreement adds nothing
for those years. `month_start_margins.csv` lists Drik's readings in a
`drik` column. They do not count toward the `evidence` grade.

## Online calendars (checked by hand)

| Site | URL pattern | Used for |
|---|---|---|
| Drik Panchang | `https://www.drikpanchang.com/nepali/calendar/nepali-patro.html?solar-date=01/MM/YYYY&geoname-id=1283240` | 1993 साउन; the 64 future months where the two libraries disagree; 2083 कात्तिक, मंसिर; 2093 माघ. A computed calendar with its own convention; see "Drik Panchang" above |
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
