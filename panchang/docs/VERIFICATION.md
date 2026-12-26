# Verification: how well it matches, and where the references are wrong

All numbers are from `build_status.py` (which writes `status.html`) and the
two test files. Re-run them after any change.

```
python3 -m unittest test_surya test_panchanga test_editorial test_ketaki test_rail test_render test_snapshot   # all tests
python3 mutation_check.py                          # every rule must fail a test when broken
/path/to/venv/bin/python build_status.py          # needs nepali-datetime and nepali
```

## Day rows against the 2083 book

| What | Match | Data |
|---|---|---|
| Tithi, nakshatra and yoga ends (3 fortnights) | 137/139 to the exact minute, 139/139 within 1 minute; with 2082, 226/228 | `BOOK` (2083 pp2–3, 16, 21), `BOOK_2082` |
| Number of ends per day (stacked ends, अहोरात्र) | 0 count mismatches | the same |
| Sunrise and sunset clock | 61/66 exact, 66/66 within 1 minute | `SUN` (2083 pp2, 20, 21) |
| दिनमान | 79/79 exact | `DINAMANA` (2083 pp2, 5, 8, 11, 14, 21) |
| The Sun's pada and sign entries | 21/21 to the minute | `SUN_PADAS` (2083 pp2, 11, 17, 21, 25) |
| Karana names and ends | all | `KARANAS` (2083 pp2, 21) |
| आनन्दादि | 15/15 | `ANANDADI` (2083 p21) |
| Lagna starts | all within 1 minute | `LAGNA` (2083 p21) |
| Sun, Moon, Rahu spashta | Sun within 2″, Rahu within 1″ (and 325 of 359 OCR days to the second), Moon within 15″ (p21) | `SPASHTA`, `SUN_MOON`, `data/book_planets.csv` |
| Mars to Saturn spashta (2082 and 2083, 1841 values) | median 0.2″ Saturn, 0.2″ Jupiter, 0.3″ Mars, 0.3″ Venus, 0.3″ Mercury; 90% within 0.4, 0.4, 0.6, 0.8, 0.8″; Venus within 3.3″ at inferior conjunction; every hand-read value within 2″ | `data/book_planets.csv`, `test_ketaki.py` |
| Rail planet lines, 2083 pp2-27 (179) | every line found on the same गते; 155/164 within a minute, 101 exact (Rahu 6/6), all within 10″ of position; the worst are Venus a week either side of inferior conjunction, 4-10 minutes at 1″ a minute ([CALIBRATION.md §10](CALIBRATION.md#10-venus-near-inferior-conjunction-the-sunrise-and-the-apogee)) |
| वक्री/मार्गी (13) | exactly the book's 13, none extra; Mars p21 within 8 min, the rest 2-14 hours off (open, each pinned; some printed times contradict the book's own rows, [CALIBRATION.md §8](CALIBRATION.md#8-वक्रीमार्गी-times-open)) | `data/book_rail.csv`, `test_rail.py` |
| राशि प्रवेश box (22 pages) | 18 exact; the other 4 are where the book's box disagrees with its own rail | `test_rail.py` |
| उदय/अस्त (17 + 20) | exactly each book's events, none extra. 2083: 7 within 4 minutes; 10 one to eight days off, six of them at our clock a whole number of days away within 10 minutes (20 for one). 2082: none within an hour, its arcs not constant (open, each pinned; [CALIBRATION.md §9](CALIBRATION.md#9-उदयअस्त-the-moment-matches-the-date-often-doesnt)) | `test_rail.py` |
| Printed text, 2083 pp2, 21 and two पुष्य rows, 11 headers | every cell but 12 (each listed: 1 pala or minute, or 2 at a rounding edge, one misprint, one end the book files a day early) | `test_render.py` |
| Planet status box (pp2, 27) | both exact | `test_rail.py` |
| Kundali (21 charts) | 18 exact; on pp16, 17, 24 the book draws a planet at a fortnight end | `test_rail.py` |
| बेलान्तर | within 2 seconds | `SPASHTA` |
| Page count and layout | 26 pages, 365 days, headers on 6 pages | `HEADERS` |

The 2082 book (pp3, 20) matches to the same tolerances with the same
constants.

The two minute-level misses fall 4 s past a half-minute. The residuals
of all 228 ends have an rms of 0.28 min, which is what rounding to the
minute alone gives (0.29), so nothing systematic is left in the Sun or the
Moon.

## Month starts against the published BS tables

`panchanga.month_starts` gives the first day of every month. Here is how it
compares with the lookup tables in two Python libraries:

| Table | BS years | Match |
|---|---|---|
| nepali-datetime | 1975–2083 | 1305/1308 |
| py-nepali | 2000–2083 | 1007/1008 |
| py-nepali | 2084–2099 | 192/192 |
| nepali-datetime | 2084–2100 | 139/204 |

Two of the disagreements up to 2083 (1993 साउन, 2062 जेठ) were checked
against a book or an independent calendar, and the library is wrong. The
other two (1977/7 and 1989/8) fall in years with no book read; the era
there comes from the nearest books (1986–1987), so these are the model's
open cases, listed in
[CALIBRATION.md](CALIBRATION.md#33-the-eras).

## Known errors in the reference tables

Each case below is a row in [`data/month_starts.csv`](../data/month_starts.csv),
and `test_documented_month_starts` checks it.

| Month | Table says | Correct | Evidence |
|---|---|---|---|
| 1993 साउन | nepali-datetime: Jul 16, 1936 | **Jul 15, 1936** | Drik Panchang ([1993 calendar](https://www.drikpanchang.com/nepali/calendar/nepali-patro.html?solar-date=01/04/1993)) and [nepali-calendar.com/1993/Shrawan](https://nepali-calendar.com/1993/Shrawan) |
| 2062 जेठ | py-nepali: May 14, 2005 | **May 15, 2005** | The 2062 book prints वृषेऽर्कः 46।44 on the May 14 row with दिनमान 33।23, so its night midpoint is 46।41½ and the sankranti goes to the next day (archive.org 2062.pdf, PDF page 5) |
| 2084–2100, 65 months | nepali-datetime | as py-nepali (63), or as we have it (2 of 2100, which py-nepali lacks) | Drik Panchang agrees with py-nepali (and us) in 64 of the 65; see 2093 माघ below |

The future part of the nepali-datetime table (2084 on) disagrees with us in
65 months, all by one day: 63 where py-nepali agrees with us, and two of 2100,
which py-nepali doesn't cover. Drik Panchang was checked for
every one of them. It sides with py-nepali, and with this code, in all but
one.

## Open: उदय and अस्त

The 2083 book's heliacal events follow the classic arcs (Mercury 14° direct,
12° वक्री; Saturn 15°) on 7 of 17, within 4 minutes: pp3, 5, 8, 16, 17 and
23 (Mercury), 25 (Saturn). The other ten are one to eight days off; six of
them are a whole number of days from ours within 10-20 minutes, so the book
times them as we do and dates them some other way. The 2082 book follows no
constant arc (Mercury 10.5-17.7°, Venus 5.4° and 5.7°), and none of its 20 is
within an hour. No date rule tried (time-degrees, a modern ephemeris,
arcus visionis, Ketaki's पल criterion, sunrise/sunset visibility) does
better; CALIBRATION.md §9 has the numbers.

## Book anomalies

- 2083 pp12-13: the book's Mars runs 40.2′ a day from 2026-09-05 to 09-13
  against Ketaki's 37.3′, 26′ ahead by 09-13, then jumps back on 09-16 — a
  daily motion carried forward and corrected. Its rail lines there are late
  by 7 hours in ours.
- The राशि प्रवेश box disagrees with the book's own rail on pp18, 20, 21, 22.

## A book against the model: 2031 माघ

- **Who says what.** The 2031 book (archive.org 2031.pdf, PDF page 22)
  ends पौष with गते ३० on January 14, 1975 and puts माघ 1 on January 15.
  This code puts it on January 14. It is the one month of the 195 read
  from the books (`data/month_starts_verified.csv`) that disagrees, and
  it is left out of that file.
- **The sankranti.** The book prints मकरेऽर्कः 24।54 on the January 14 row
  (ours 24।50) with a दिनमान of about 26।01. The sankranti falls about 70
  pala before sunset, so by the Makara rule the month starts that day. The
  book moves its पुण्यकाल to the next day ("परेद्यु") and starts माघ there.
- **The same case, decided the other way.** The 2062 book (PDF page 21)
  prints मकरेऽर्कः 24।48 on January 14, 2006 with a दिनमान of 26।02, about
  75 pala before sunset. That book counts from the same geometric sunrise
  (to 2063), and it starts माघ on January 14, as this code does.
- **Why the rule stays.** No cutoff before sunset can separate two
  sankrantis 5 pala apart that the books decide differently. The other 33
  attested माघ starts (2032–2082, books and tables) all follow the sunset
  rule, the nearest being 2035 and 2066, about 50 pala after sunset, both
  moved to the next day. So the 2031 date is taken as that book's choice.
- **What was tried.** Every way the model could have given January 15:
  - a different मकर offset in the 2017–2044 books (15 readings, 6 pala of
    scatter, this one among them);
  - another sunrise, longitude or boundary;
  - the sāyaṃ-sandhyā rule, which runs the other way;
  - a cutoff X ghati before sunset. That one fits the 2017–2044 books for
    X between 1.2 and 10.4, but 2058 (3.8 ghati before sunset) and 2062
    (1.25) refute it.

- **What the court used.** Six Supreme Court judgments dated in that month
  (Nepal Kanoon Patrika) give गते 1 as a Tuesday and गते 4, 11, 18 and 25 as
  Fridays: माघ 1 on January 14, as this code has it. On the book's day those
  Fridays would be Saturdays, the court's holiday. So the book printed a day
  the courts did not use ([SOURCES.md](SOURCES.md#court-judgments-the-supreme-courts-own-calendar)).
- **Decided (27 December 2026): keep January 14.** A person read the page again
  and it does print ३० मं. 14, १ बु. 15, so the book is not misread. The court's
  dates hold up as a witness to the calendar: none of the 1,358 closing lines
  from 2014 on is printed as a Saturday, and on the book's day five of that
  month's seven judgments would be. A false date would still carry the weekday
  of the calendar in use. nepali-datetime and py-nepali have the 14th too.
  Another 2031 almanac or a Gorkhapatra of that month would reopen it.
  2031 is also the only book read that prints a पुण्यकाल day ("परेद्यु")
  beside its मकर sankranti. The details are in
  [CALIBRATION.md](CALIBRATION.md#36-मकर-near-sunset-2031-माघ-is-the-books-own-choice).
  A book of 2019, 2023 or 2027, the next daytime मकर sankrantis within
  10 ghati of sunset in that series, would show whether the series had
  such a rule.

## The one open case: 2093 माघ

- **Who says what.** Drik Panchang puts 2093 माघ 1 on January 14, 2037.
  py-nepali and this code put it on January 15.
- **Why it is close.** The Makara sankranti falls about 1 pala (24 s) after
  sunset. By the Makara rule the month starts the next day.
- **What would flip it.** Any difference in sunrise, sunset or the Sun's
  position larger than that would.
- **Why Drik says January 14.** Drik's sunset is the Sun's upper limb
  with refraction (−50′), about 3 pala later than the −34′ centre the
  committee's दिनमान follows. That puts the sankranti before its sunset.
  This is a difference of convention, not a reading of the sky
  (SOURCES.md, "Drik Panchang").

It is a knife edge; the date depends on which model you trust to 24
seconds. It stays at January 15 because:

- this code reproduces every printed book since 2070 to within 4 pala;
- py-nepali, an independent table, agrees.

## Before 1975

`VERIFIED_FROM = 1975`. Earlier years are generated with the 1975 era
offsets, and `generate.py` prints a warning. The day rule and the SS
positions are presumably the same, but nothing before 1975 has been
compared.

## What the tests cover

The tests compare with print wherever the books print something: every
value in them is transcribed from a page, not copied from our output. Two
snapshots then cover what the transcriptions don't reach. `mutation_check.py`
checks the result: it breaks each constant, table entry and rule (about
160 of them) in a scratch copy, and each must fail a book test, or at least
a snapshot.

Last full run: 164 mutations. 158 fail a book test. Four fail only a snapshot:
the Saturn मन्दफल and Jupiter शीघ्रफल rows the 2082-83 books never reach,
Venus's apogee motion (under 0.1″ in two years), and the rail's linear
fallback near a station. One survives, as expected: a `<=` that differs from
`<` only at float equality. The उदय/अस्त mutations were rerun since
(`mutation_check.py heliacal`, 11 with the new "heliacal timed linearly"):
all fail a book test, including the मङ्गल spelling, which the 2082 book's
two Mars lines now check.

**`test_surya.py`**: the astronomy primitives.

- The time scale, the Kali epoch, the sidereal day.
- Mean and true motions, the bounds of the equation of centre, the Lahiri
  rate.
- That sankrantis, tithis and new moons come in the right numbers and order.
- Sunrise order, seasonal day lengths, the range of the equation of time,
  the lagna table.

**`test_panchanga.py`**: the calendar.

- **Book values** (`BookTest`):
  - limb ends, 226 of 228 to the minute;
  - every घ.प. cell of 2083 pp2 and 21 (71 of 79 exact, all within 2);
  - karana, आनन्दादि, sunrise and sunset;
  - दिनमान on six pages, all 79 exact;
  - lagna, स्पष्ट ग्रह and बेलान्तर;
  - the Sun's 21 entries to the minute;
  - page headers.
- **Month starts** (`MonthStartTest`):
  - every sankranti reading within 4 pala;
  - each era's offset as the mean of its books, within 1 pala;
  - every documented month;
  - the snapshot of all 1572 month starts from 1970 to 2100;
  - year chaining, lengths, the Karka, Makara and night-midpoint rules.
- **Structure**: karana and 28-nakshatra numbering, ends inside their day
  with ghati from `surya.ghati_origin`, one paksha per page (in the rows
  too), every day once.

**`test_ketaki.py`**: Mars to Saturn.

- Ketaki's worked example.
- Every hand-read value within 4″.
- The OCR values' median and 90th percentile per planet.
- That `table_longitude` reproduces the rows.
- The Sun's equation and Mercury's 96.

**`test_rail.py`**: the ग्रहचार rail.

- Every planet line on its गते, within 30″ of position.
- At least 145 of 164 within a minute.
- Exactly the book's 13 stations, each at its documented offset (open but
  pinned).
- Every उदय/अस्त within 5 minutes, or at its documented offset (both books).
- The राशि प्रवेश, status and kundali boxes.

**`test_render.py`**: the printed text.

- Eleven headers from both books, compared ignoring the print's own
  inconsistencies (spacing, थ्व/थ्वः, a bare ritu before "+").
- The 19 day rows of 2083 pp2 and 21, cell by cell. Nine cells are one unit
  apart and listed; the one misprint is listed.
- The graha row of Jan 8, the बेलान्तर format, the rail's special lines.
- The kundali's house layout against p20, Ketu in the राशि प्रवेश box.

**`test_editorial.py`**: samvatsara, पापर्क्षाणि and पापांश; see
[EDITORIAL.md](EDITORIAL.md).

**`test_snapshot.py`**: two snapshots.

- All of 2083 as printed text (headers, rows, rail, graha and lagna tables,
  boxes).
- Mars to Saturn every 11 days from 1970 to 2100, which reaches every row of
  the Ketaki tables.

A deliberate change regenerates them (`python3 test_snapshot.py --update`),
and the diff shows what moved.
