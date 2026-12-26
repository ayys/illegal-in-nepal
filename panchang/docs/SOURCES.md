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

A Kathmandu book from 1988–2015, 2017–2019 or 2021 would replace a boundary
that is still set by the month tables (CALIBRATION.md §3.3). The handwritten
EAP1485 almanacs of these years were computed elsewhere ("The EAP1485
tippanis" below).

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
| A printed almanac | 61 | 1986-87, 1995, 1997, 2009 (front matter), 2016, 2020, 2022, 2025, 2028-29, 2031-33, 2035-81 |
| A handwritten almanac only | 13 | 1975-76, 1978, 1982-83, 1988-91, 1994, 1998-99, 2001 (EAP1485; all but 1991 computed for far-western Nepal, "The EAP1485 tippanis" below) |
| No book found | 33 | 1977, 1979-81, 1984-85, 1992-93, 1996, 2000, 2002-08, 2010-15, 2017-19, 2021, 2023-24, 2026-27, 2030, 2034 |

Notes on the sources:

- **The committee** (formed by the 2077 order in research/npns/) publishes
  only 2082 and 2083 online. Earlier years are other publishers' almanacs.
- **The printed almanacs** of 2016, 2020, 2022, 2025, 2028 and 2029 in the
  archive.org collection are too coarse to read pala, but गते and dates may
  still read. The 2073-2081 uploads are private almanacs (तोयनाथ, सूर्य, हिमाल).
- **EAP1485.** All 11 almanacs once listed as undated on disk now have a year
  ("The EAP1485 tippanis" below). 5 stay undated, listed only. eap.bl.uk answers
  scripts with a bot challenge, so further files need downloading by hand in a
  browser.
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
- *A second sample.* `blind_sample.py 2` draws 165 more rows, none seen
  before: every remaining row of the 1986, 1987, 1991, 1997, 2020, 2025 and
  2029 books, the oldest and coarsest, and 100 at random from the others. They
  are in [`data/month_starts_blind2.csv`](../data/month_starts_blind2.csv),
  committed before comparing. All 155 read in full agree. The 9 of the
  handwritten 1991 booklet, which prints no ता., could only be read as गते and
  weekday, and those agree too. One (2050 फागुन) was dropped from the count
  because the blind reader had added that row. Of the 76 rows of the six
  printed books above, 72 were read blind between the two samples.
- *A census.* All 489 rows left that have a गते १ reading and that the blind
  reader did not add were then read:
  200 ([`data/month_starts_blind3.csv`](../data/month_starts_blind3.csv), books
  2031–2056) and 289 ([`data/month_starts_blind4.csv`](../data/month_starts_blind4.csv),
  the rest, by another session), each committed before comparing. All 489 agree.
  340 had never been seen with their reading; 149 had (`census-seen`), and 9 of
  the 489 were counted. The second session had seen 21 of its 121 "seen" rows
  that day (2016, 2022, 2028); the other 100 carry the first reader's mark. It
  had worked with the readings file before, and no longer had it in view.
- *The error rate.* 761 rows have now been read twice with their full date, and
  none disagrees; 612 of the second readings were of rows the reader had not
  seen. So there is no sampling error left to bound: what it can't see is a
  figure that misleads both readers, or a misprint. A one-day slip needs the ता.
  and the weekday, printed in separate columns, to be misread together. Of the
  other 97 rows, 9 were read twice without a ता. (the 1991 booklet), 64 read once
  with no prediction shown (the 2070 book, the other copies of 2016, 2022 and
  2028, and 2050 फागुन), and 24 are inferred or counted.
- *What was wrong.* `test_readings_are_consistent` counts every "गते N beside
  D" in the `reading` text from its month's start. It found 6 of 683 quoted
  last-गते details (2058 असार, 2060 असार, 2061 बैशाख, 2064 बैशाख, 2069 बैशाख,
  2028 फागुन) that the page does not print, such as ३० where it has २९, and
  two wrong pages. The गते १ and its date were right in all six; they have been
  corrected from the page, as was the page of 2033 जेठ. The census found three more
  wrong pages (2028 मंसिर, 2063 असोज, 2068 साउन; the dates right), now corrected. These details were not
  read with care, and the same reader wrote the गते १ ones, so they are a reason
  to want the blind check, not to skip it. The check can only see details that
  contradict the dates. The blind reader also misread one of the 2070
  book's 13 weekdays (जेठ), caught because it clashed with the ता.
- *What it doesn't cover.* The blind reader was the same kind of reader (a
  Claude session, by eye), so a digit that misleads both times would go
  unseen, and it knew that a month starts around the 12th to the 18th. It
  tests the readings, not the books: a misprint is read as printed.
- *What was left out of the CSV.* Each month that a read book should have but
  that has no row was looked at again. 2031 माघ disagrees and is kept in
  `BOOK_DISAGREES`. 2043 बैशाख isn't on its page: the गते column is cut off,
  though the note says वैशाख संक्रान्ति on Mon 14 April, with ता. 14.
  1997 चैत and the next बैशाख, 2050 चैत and the next बैशाख, and 2016's next
  बैशाख have no page. None contradicts the generator.

**Read by a person.** Both readers above were Claude sessions, so a digit that
misleads both would go unseen. On 27 December 2026 the owner of this project, a
person, read 20 pages in a small game (`research/human/`) that shows the scan,
marks the गते and ता. columns, and gives no expected answer. The pages are the
months closest to a boundary (2028 साउन, 2062 जेठ, 2066 चैत, 2083 असोज, 2016
साउन), those that depend on a fitted offset (2016 मंसिर, 2035 जेठ and माघ, 2046
फागुन), 2031 माघ, nine whose start was only inferred, and one more. Two rows a
page, 40 in all ([`data/month_starts_human.csv`](../data/month_starts_human.csv)):
39 are as generated. The other is 2031 माघ, read as Wednesday the 15th, as that
book is known to print it. The game does say when a page's two rows don't fit
each other; that happened on item 2, and on item 5 one गते was first left as
"can't tell". An earlier try was thrown out: the game didn't say which column's
१ it meant, and the reader took the तिथि's. This checks the readings, not the
books.

**Direct and inferred rows.** A row is *direct* when गते १ and its ता. were
both seen on a page. As first recorded, 733 of the first 784 were, 42 were
*inferred* from another गते, and 9 had गते १ and its weekday but the ता.
counted or faint. The blind reading found गते १ and its ता. for 10 of those
51, and 14 more were looked up after the comparison, so those are not blind
and say so. All agree.

Now the CSV has 858 rows: 822 direct, 9 handwritten (1991; गते १ and the
weekday, no ता.), 1 with the ता. counted (2060 बैशाख in the 2059 book) and 26
inferred, the last two marked `गते १ read, day counted:` and `inferred:` in
`reading`. They cover 745 months, of which 9 have no direct row: 2021 बैशाख,
2025 चैत, 2026 बैशाख, 2043 जेठ and साउन, 2046 असोज and माघ, 2049 भदौ and 2056
असार. Seven count within one month, which is exact. 2021 and 2026 बैशाख count
across a month end (their book's last गते is the day before, and no other book
reads them), so they would be wrong if that month ran a day longer. In the
2025 book that row is followed by one with no गते or ता. whose weekday (र.)
fits 2026 बैशाख १, 13 April.

The other 65 rows added since come from copies already on disk: the 2070 book
(13), the 2022 and 2028 जेबी पात्रो and the 2028 नेपाली पात्रो, the EAP1485 2016
almanac, and 2050 फागुन and 2043 जेठ. No predictions were shown, but the reader
had already seen the earlier rows of 2016, 2022 and 2028, so these are direct
and not blind. The 2016 almanac prints 16 twice around साउन १ and 19 for 16 on
साउन ३२: each is a misprint or an inked-over figure, and the weekday and the
run of days settle it.

**The 2070 book.** Listed as a year with no book, it is in the other
archive.org item of the same uploader
(<https://archive.org/details/2078_20211224>, `2070.pdf`; the item's other
years are byte-identical to the collection's). All 13 of its month starts are
as generated, which is a prediction the generator had not seen. Its 13
sankrantis, ghati and pala, are within 2 pala of the generator's, and the ghati
and pala agree with the clock time it prints beside each to within 0.6 minute,
a check that does not use the generator. They sit 0.5 to 1.8 pala late rather
than around zero. That moved two signs of the 2063 era past the 1.5 pala that
`test_era_offsets_are_the_books_mean` allowed for an unfitted era, so the limit
is now 2. On p38 the वा. column is printed a row low, and the owner's red marks
align it.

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

- The readings in `data/book_sankrantis.csv` (books 1986–2076; 224, now 237 with 2070):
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

**A table of its own.** The 1997 book follows no era, and runs up to 39 pala
from the 1975 one, so a book of those decades could follow a table we have
never seen. In a year before 2022 with no book of known era, a month no book
was read for is therefore also at risk ("table") if its day moves under any
table seen before the 2021 one (the 1975, 2005 and 2017 eras, the 1997 and
2009 books), or with its sign moved 39 pala from any of them. 39 pala is an
observation, not a ceiling.

**Result: 1489 of 1512 month starts are certain, by these tests.** Each has a
margin of more than 11 pala, the same day under every era and table tried,
and no book or unanimous witness against it. A book reads 741 of them: 732
with गते १ on a page, and 9 only inferred from another गते ("Direct and
inferred rows"), each at least 170 pala from its boundary. 547 are past months
no book we have reads, and 201 are of 2084–2100 and assume the committee keeps
its method. Of the 23 at risk, the
12 below are close calls or contradicted, and 11 more, listed after them,
rest on the "table" check alone (it was 1500 and 12 before that check).

| Month | Ours | Sankranti | Why | Evidence | Would settle it |
|---|---|---|---|---|---|
| 1981 चैत | Mar 14, 1925 | मीन, 0.2 pala past the night midpoint | margin | Both sites and nepali-datetime agree. The far-western 1982 tippani has Mar 13, as its longitude predicts, so it says nothing about Kathmandu | A Kathmandu 1981 or 1982 book (none found) |
| 1998 असोज | Sep 16, 1941 | कन्या, 11 pala before the midpoint; the 2005 era and the 1997 book's table give Sep 17 | era | Both sites and nepali-datetime agree. The far-western 1998 tippani also has Sep 16, and its sankrantis follow the 1975 era | A Kathmandu 1998 book (none found) |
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

| Month ("table" alone) | Ours | Margin, pala | Witnesses |
|---|---|---|---|
| 1977 जेठ | 1920-05-13 | −25.9 from night midpoint | agree |
| 1977 कात्तिक | 1920-10-17 | +25.1 from night midpoint | split |
| 1977 माघ | 1921-01-13 | −53.9 from sunset | agree |
| 1988 फागुन | 1932-02-12 | −28.1 from night midpoint | agree |
| 1989 मंसिर | 1932-11-16 | +14.8 from night midpoint | split |
| 1993 साउन | 1936-07-15 | −38.6 from sunrise | split |
| 2000 बैशाख | 1943-04-14 | +36.7 from night midpoint | agree |
| 2004 जेठ | 1947-05-14 | −74.9 from night midpoint | agree |
| 2008 माघ | 1952-01-15 | +43.8 from sunset | agree |
| 2008 चैत | 1952-03-13 | −41.8 from night midpoint | agree |
| 2014 असार | 1957-06-14 | −21.1 from night midpoint | split |

"Split" means one lookup table or site has another day (phase 3 above).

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
  would show what they printed. For 1998 there is now a book from another
  place: see "The EAP1485 tippanis".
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
  The EAP1485 tippanis test the eras behind them, but from another place
  (below).
- **The committee keeps plain SS after 2083.** The plain-SS era (from 2063)
  matches every book read from 2063 to 2083. The future months within 1 ghati
  of their boundary are 2085 बैशाख, 2087 भदौ, 2089 जेठ, 2093 चैत and
  2099 असार.

### Dated documents: the open months against offices of the time

Documenta Nepalica (<https://nepalica.hadw-bw.de/nepal/>) catalogues Nepali
documents by VS year, month, गते and weekday. A गते and a weekday fix the
weekday of गते १, so each document says which day its writer's month began.
All catalogue records of the open months were taken (November 2026; primary
month spellings, so a record under an odd spelling is missed) and those with
both fields kept, in [`data/month_documents.csv`](../data/month_documents.csv)
(`days_after_ours` counts modulo 7).

*Control.* In nine months of 1986, 1987 and 1997 whose starts a book prints, up
to 12 documents a month were taken: 51 of 52 agree. In the open months 50 of 57 do.

| Month | Documents | Agree (distinct dates) | Against | Reading |
|---|---|---|---|---|
| 1977 जेठ | 10 | 9 (4) | 1 | supports ours |
| 1977 कात्तिक | 7 | 7 (7) | 0 | supports ours; nepali-datetime's Oct 16 has none |
| 1977 माघ | 12 | 10 (8) | 2 | supports ours; one of the two gives the neighbouring day |
| 1981 चैत | 8 | 8 (7) | 0 | supports ours (0.2 pala past the midpoint) |
| 1989 मंसिर | 4 | 4 (4) | 0 | supports ours; nepali-datetime's Nov 15 has none |
| 2004 जेठ | 4 | 3 (3) | 1 | supports ours |
| 2004 कात्तिक | 3 | 3 (3) | 0 | supports ours |
| 2008 चैत | 2 | 2 (2) | 0 | thin |
| 1998 असोज | 3 | 2 (1) | 1 | thin |
| 1988 फागुन, 1993 साउन | 1 each | 1 each | 0 | thin |
| 2000 बैशाख, 2008 माघ | 1 each | 0 | 1 each | the document starts the month a day *after* ours; the doubtful boundary would move it a day *before*, so probably a slip, but not support |
| 2014 असार, 2018 पुस, 2027 बैशाख, 2031 माघ | 0 | | | nothing dated |

So seven open months have at least three documents of different dates on our
day. The limits: these are the catalogue's transcriptions, not read from the
originals; where a document was written was not checked (1981 चैत and 1989
मंसिर fall a day earlier in the far west, so the agreement there is
Kathmandu's day); documents of one office are not independent; and 7 of 57 are
off by some other amount, so one document proves nothing. The seven stay listed
"at risk" in `month_start_margins.csv`, which grades the calculation.

### Court judgments: the Supreme Court's own calendar

A judgment of the Supreme Court closes "इति सम्वत् २०३१ साल माघ ११ गते रोज ६
शुभम्": रोज is the weekday, 1 for Sunday, so like a dated document each closing
line says which day its court's month began. Nepal Kanoon Patrika
(<https://nkp.gov.np>) prints the judgments in full from 2014 on, and the
Supreme Court's site those of the Pradhan Nyayalaya, its predecessor, of
2009–2012. `research/sources/judgments.py` saved the judgments of 2014–2037
(listed by date of judgment and by yearly volume, 1,435) and all 2,599 of the
Pradhan Nyayalaya (November 2026, plain requests 1.5 s apart, no robots.txt),
and reads every "साल … गते रोज" in them: the closing line, and any earlier date
a judgment quotes with its weekday. They are in
[`data/month_judgments.csv`](../data/month_judgments.csv) (3,143 dates in 358
months, 1979–2079; the 11 before 2001 are earlier judgments a judgment quotes) and the `judgments` column of `month_start_margins.csv`.

*Control.* In months a book prints, 741 of 779 closing lines give our weekday
(95%). The 38 others are spread over every offset (a wrong month start can
only make 1 or 6), so they are misprints: a slip in the गते, the रोज or the
year. In 2009–2013, years no book of ours reads, the Pradhan Nyayalaya's 1,498
closing lines agree at the same rate, 1,433 (96%). That confirms the generator
for every month of those years that has a judgment, independently of the
books, tables and online calendars.

*The open months.*

| Month | Judgments on our day | Reading |
|---|---|---|
| 2031 माघ | 6 of 7: गते 1 (Tue), 4, 11, 11, 18, 25 (Fri) | **The court used Jan 14, against the 2031 book's Jan 15.** On the book's day the Fridays would be Saturdays, the weekly holiday. The seventh (गते 29, रोज ६) fits neither. |
| 2027 बैशाख | 5 of 5 | supports ours (6.6 pala from the boundary) |
| 2028 साउन | 5 of 5 | the book's Jul 17 again (0.3 pala) |
| 2014 असार | 2 of 2 | supports ours, against ashesh.com.np's 15th |
| 2008 चैत | 2 of 2 (quoted) | supports ours |
| 2018 पुस | 1 of 1 | supports Dec 15 (the 2020 book's era) |
| 2004 जेठ | 1 of 1 (quoted) | supports ours |

In no month with two or more judgments do those one day off ours, on either
side, outnumber those on it. Six months have a single judgment, and it is a
day off: 1992 and 2009 जेठ, 2004 असार, 2025 असोज, 2044 पुस and 2077 मंसिर (all
but 2025 quoted dates). None is within 100 pala of its boundary, and books
print and confirm the last three, so they are read as the same misprints; for
the first three no book can say.
`test_court_judgments` holds the file to this.

So 2031 माघ, the one month a book contradicts, is settled in the generator's
favour by the institution that used the calendar: the 2031 book printed the
day the rest of the country did not. It stays listed at risk, because the
margins file grades the calculation, but it is no longer a reason to doubt
the date.

## Held-out books: does the model predict what it wasn't fitted to?

The eras' offsets and the error bound above come from the same printed
sankrantis. `research/sources/crossval.py` leaves out each book in turn,
refits its era from the other books, and predicts it. The era boundaries and
the day rules are not refitted. 2045–2062 is one shape, so its two eras
predict each other.

| Era | Sankrantis predicted | rms, pala | Worst, pala |
|---|---|---|---|
| 1975 (two books) | 22 | 3.5 | 6.8 |
| 2021 | 84 | 1.6 | 4.1 |
| 2045 | 18 | 0.7 | 1.4 |
| 2060 | 21 | 0.6 | 1.1 |
| 2063 on (nothing fitted; 2070 added) | 66 | 0.9 | 1.8 |

- **Months: 717 of 718 as printed**, the miss being 2031 माघ. 28 can't be
  predicted: all of 2016 and 2020, whose eras rest on that one book each, and
  four others. (746 distinct months are read, 2031 माघ included; the CSV's rows
  count a year's बैशाख twice where two books print it.)
- **The 1975 era is the loosest.** Held out, 6.8 + 3.2 pala × 1.5 is 15, not 11.
  The unread months under it within 15 pala are 1981 चैत, 1989 मंसिर and 1998
  असोज, all at risk already.
- **The months alone are weak evidence for the offsets.** With every offset
  zero, 741 of 746 still come out; moved 20 pala either way, 4 or 5 of 718
  are wrong, and 40 pala, 6 or 9. Most months are far from any boundary. So
  the count of matching months shows that the dates are robust, not that the
  offsets are right; the sankranti times show that.

## The EAP1485 tippanis

The EAP1485 पात्रो are handwritten rolls, written across the roll, so each
image must be turned 90° to read. They run by lunar fortnight from चैत्र
शुक्ल, one row a day: tithi, nakshatra and yoga with their ends, the
weekday, the solar गते, and notes. गते १ carries the sankranti, as
"१ सं कन्येऽर्कः ४४।११". The weekday fixes the Gregorian date, because a
one-day slip changes it, and the tithi agrees. A roll opens in the last weeks
of the previous BS year, so it also shows that year's चैत.

**The almanacs once listed as undated.** Each year is from the title line (शाके,
सम्वत्, samvatsara, in some the kali year), and every one agrees with the
British Library's catalogue (`research/oldbooks/read/eap1485-almanac-years.txt`,
main checkout only).

| EAP1485 | BS | How sure | What it is | Use |
|---|---|---|---|---|
| 1-5-185 | 1998 | Certain: शाके १८६३, सम्वत् १९९८, कलि ५०४२, weekdays fit | Roll, complete | All 12 month starts read; far-western |
| 1-4-16 | 1989 | Certain: शाके १८५४, सम्वत् १९८९, तारण | Roll | मंसिर, पुस read; far-western |
| 1-11-35 | 1982 | Certain: ईश्वर, opening rows fit 1925; the digits are faint, catalogue 1982 | Roll | 1981 चैत, 1982 बैशाख read; far-western |
| 1-3-83 | 1988 | Certain: शाके १८५३, सम्वत् १९८८, स्वभानु | Roll | मिथुन, कर्क read; far-western |
| 1-3-76 | 1976 | Certain: शाके १८४१, सम्वत् १९७६, प्रजापति | Roll | कर्क read; far-western |
| 1-3-72 | 1978 | Certain: शाके १८४३, श्रीमुख (सम्वत् torn off), catalogue 1978 | Roll | Dated only |
| 1-3-90 | 1994 | Certain: शाके १८५९, सम्वत् १९९४, विरोधी | Roll | One page checked; far-western format |
| 1-11-34 | 1995 | Catalogue only: the opening is lost and the title was not seen | Roll, damaged | Not read; the printed 1995 book is far-western too |
| 1-6-122 | 2009 | Certain: printed "श्री वि. संवत् २००९ शाके १८७४ विश्वावसु" | Printed, front matter only | मकर, कुम्भ, मीन read; Kathmandu (below) |
| 1-11-23 | 1970 | Certain: शाके १८३५, सम्वत् १९७०, क्रोधन | Roll | Before 1975: not used |
| 1-3-86 | 1973 | High: शाके १८३८, catalogue 1973; the सम्वत् digit is unclear | Roll | Before 1975: not used |

Of the dated rolls, 1975 (1-3-8), 1983 (1-8-12), 1990 (1-8-9) and 1999 (1-3-13)
were sampled on one page each, and 2001 (1-3-9) likewise.

**They were computed for far-western Nepal, not Kathmandu.** Their दिनमान
reaches 34।40–34।42 in June against Kathmandu's 34।23, and 25।28 in December
against 25।37. That fits latitude 29°, as the printed 1995 book does. Their
sankrantis, counted from that place's sunrise, follow the 1975 era at
longitude 81.0° E, the value fitted to the 1995 book.
`research/sources/place.py` moves the sankrantis and the rules of
`panchanga._month_start` to that place. It does not feed the generator.

| Book, sign | Printed | Model at 81° E, 1975 era |
|---|---|---|
| 1976 कर्क | 34।55 | 34:51 |
| 1988 मिथुन | 2।24 | 2:26 |
| 1988 कर्क | 41।12 | 41:09 |
| 1989 वृश्चिक | 42।44 | 42:45 |
| 1989 धनु | 11।27 | 11:30 |
| 1990 मिथुन | 33।37 | 33:29 |
| 1998 मिथुन | 37।18 | 37:41 |
| 1998 कर्क | 16।16 | 16:23 |
| 1998 सिंह | 44।38 | 44:16 |
| 1998 कन्या | 44।11 | 44:23 |
| 1998 धनु | 31।31 | 31:15 |

The readings are in `data/book_sankrantis_far_west.csv` and
`data/month_starts_far_west.csv`, and `test_far_west_tippanis` holds the
model to them. Two of the months fall a day before Kathmandu's, as the model
gives:

- **1989 मंसिर: Nov 15, 1932** (Tuesday, वृश्चिक 42।44), predicted before the page was read. It is nepali-datetime's
  date too. Kathmandu's model says Nov 16.
- **1981 चैत: Mar 13, 1925.** The 1982 roll has चैत्र शुक्ल १ (Wed Mar 25) on
  गते १३ and the full moon (Thu Apr 9) on गते २८, and मेष on Mon Apr 13 after
  गते ३१. At 81° E the मीन sankranti falls 43 pala before the night midpoint.
  (This reading came first; the model was built after it.)

Longitude moves the sankranti about 43 pala earlier against the local
midpoint, so a far-western day can come before Kathmandu's and never after it.
**These rolls therefore can't settle a Kathmandu month, and the generator
stays as it is.** Neither reading above is a disagreement with it, and neither
goes in `month_starts_verified.csv`.

What they do show:

- **The 1975 era's shape holds from 1976 to 1990.** The 6 readings there are
  within 8 pala of the model, 4 without 1990 मिथुन. Those are years that era was
  only extended backwards or forwards into. The longitude comes from the 1995
  book assuming these same offsets, so a constant error can't be seen, but the
  differences between signs can.
- **1998 follows the 1975 era, not the 2005 era or the 1997 book.** Against the
  place model the 5 readings of 1998 are off by 7–23 pala under the 1975 era,
  and up to 62 under the 2005 era (कन्या 62, कर्क 36). This is the school of
  these rolls, not necessarily Kathmandu's, but it supports the witnesses' Sep
  16 for 1998 असोज. कन्या is 12 pala earlier than the 1975 era there, which
  would take it further from the midpoint at Kathmandu too.
- **The 2001 roll (1-3-9) is another reckoning.** Different hand and blue ink;
  कर्क ५३।१७ is about 10 ghati before the model and सिंह २४।८ about 7. It fits
  no era, so its dates aren't evidence for anything here.

**The 1991 booklet (1-1-95) is different.** It is a small stitched book of
fortnight tables from श्रावण शुक्ल to चैत्र शुक्ल, with no sankranti times. Its
दिनमान fits Kathmandu's latitude (25।32 in late December, against about 25।37;
far-western 25।21), and it puts 1991 पुस on Dec 16, where 81° E would give Dec
15. Its longitude can't be measured further. Its 9 month starts match the
generator and are in `month_starts_verified.csv`, marked as handwritten.

**The 2009 fragment (1-6-122) is Kathmandu's.** It holds pages 42-45 and a
forecast leaf of a printed almanac, with no day tables. The forecast gives
मकर 42।15 (Tue Jan 13, 1953), कुम्भ 9।24 (Thu Feb 12) and मीन 59।38 (Fri Mar 13).
The 2005 era gives 42:16, 9:30 and 59:36, so the era from the 2016 book already
holds at 2009, within 6 pala. They are in `data/book_sankrantis_other.csv`, which
leaves the 2016 book's fitted offsets alone. No at-risk month is settled by it.

**The searches.**

| Where | Terms | Found |
|---|---|---|
| archive.org advanced search, about 130 queries | पात्रो, पञ्चाङ्ग, पंचांग, तिथिपत्र, जेबी and each target year in both scripts; Latin patro, panchang, panchanga, almanac, bikram samvat with nepal or nepali; `language:nep`; subject, title and description fields | Nothing for a target year. New items, all ruled out: Surya Panchanga "2012" (cover: वि.सं. २०६९), Toyanath "2016" (cover: २०७३), Sajilo Bela Panchanga (a how-to manual), `5022_20250818` (शाके १७७८, सम्वत् १९१४), `5023_20250818` (old, not dated), `1000`, `1080` (Nepal Sambat 1004 and 514). The Vijeshwar almanacs (e.g. "5042 2023 1966 67", "5046 2027 1970 71") are Kashmiri, and Vaidyanath "Samvat 2031" is from Benares: not Nepal's calendar, so not used |
| Web search | Devanagari and Latin years, Madan Puraskar Pustakalaya, Nepal National Library, a BS 2031 patro | No scan of a target year. Madan Puraskar Pustakalaya holds Nepali ephemera and EAP066 microfilmed rare Nepali publications; no almanac is listed online |

A second 2031 almanac was not found. 2031 माघ stands as before.

**Files that would help, needing a manual download** (eap.bl.uk's challenge):

- EAP1485 still undated: <https://eap.bl.uk/archive-file/EAP1485-1-5-39> (Vikrama
  era, "unknown year"; the best chance of a non-roll book),
  <https://eap.bl.uk/archive-file/EAP1485-1-9-125>,
  <https://eap.bl.uk/archive-file/EAP1485-1-1-91>,
  <https://eap.bl.uk/archive-file/EAP1485-1-3-85>,
  <https://eap.bl.uk/archive-file/EAP1485-1-3-82>.
- <https://eap.bl.uk/archive-file/EAP1485-1-3-87> (handwritten 1986; from
  Muradabad, so probably not Kathmandu).
- The EAP066 catalogue (<https://eap.bl.uk/node/2321>) should be searched in a
  browser for पात्रो and पञ्चाङ्ग: it may hold printed Kathmandu almanacs.
- Drik's older pages stay behind their reCAPTCHA and aren't evidence anyway.

**Not read through:** 1975, 1976, 1978, 1983, 1988, 1990, 1994, 1999 and most
of 1982 and 1989. They are months of another place, in years where the model
and Kathmandu give the same day, so they can only repeat the checks above.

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
