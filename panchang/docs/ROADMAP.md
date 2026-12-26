# Roadmap: a formula-only calendar that matches the published ones

Goal: every month start of BS 1975–2100 computed, no table of dates or fitted
offsets in the code, and no unexplained difference from any table-based
calendar. Written 27 December 2026.

## What 100% can mean

The published tables contradict each other in 76 of the 1,512 months, so no
program can match all of them. The target is therefore:

> **Zero unexplained differences.** Wherever a table differs from us, a book,
> a court judgment or another document of the time shows the table is wrong.

| | Now | Target |
|---|---|---|
| Months read from books | 745 of 746 (2031 माघ: six court judgments back us) | same |
| Tables to 2083 | 4 differences in 2,316 comparisons | each one explained by a document |
| 2084–2100 | all 192 of py-nepali's months match; 65 of nepali-datetime's do not | match the committee's books as they appear |
| Hardcoded numbers behind the month starts | 61, and 6 change years | 0, or a few named constants, and the change years |
| Past months backed by neither book nor judgment | 357 | as few as sources allow |

The four differences: 1977 कात्तिक, 1989 मंसिर, 1993 साउन (nepali-datetime)
and 2062 जेठ (py-nepali). For all four the evidence so far is on our side; 1993
साउन is the thinnest.

Two limits no work removes. 2084–2100 can't be verified before the committee
publishes, and 2089 कात्तिक and 2093 माघ stay open until then: they fall within
2 pala (under a minute) of the boundary. And "matches the books" is only as
good as the books' printing.

## Phase 1: replace the 61 numbers with formulas

`SANKRANTI_ERAS` is the one hardcoded table left behind the month starts.
`python3 research/sources/formula.py` scores calendars that use less:

| Model | Months that change (of 1,512) | Which |
|---|---|---|
| No offsets | 10 | 1977 जेठ, 1998 असोज, 2004 कात्तिक, 2014 असार, 2016 मंसिर, 2018 पुस, 2024 साउन, 2035 जेठ, 2035 माघ, 2046 फागुन |
| One number: 27 pala earlier to 2059 | 5 | 1977 जेठ, 1981 चैत, 2024 साउन, 2035 जेठ, 2035 माघ |
| Two numbers: also the obliquity term to 2020 | 4 | 1981 चैत, 2024 साउन, 2035 जेठ, 2035 माघ |
| Five numbers: also a sine wave for 2021–2044 | 3 | 1981 चैत, 2027 बैशाख, 2033 भदौ |

The years in which each model starts and stops are extra, not counted above.
The almanacs did change method, between known books (2020/2022, 2044/2045,
2062/2063), so those change years will probably remain as named constants even
when every per-sign number is gone. What
is known so far:

- **1975 era: nearly solved.** Its 12 numbers fit `c + a·sin 2λ` (λ the
  tropical longitude) to 3.3 pala, and the books themselves scatter by 2.5.
  `a` = 25 pala is the size of the obliquity part of the equation of time
  (उदयान्तर). `c` = −27 pala is about what a clock at 82.5° E would give
  (28 pala from Kathmandu). That reading is a hypothesis, to be tested.
- **2045 era:** its step is the same −27 pala.
- **2005 and 2017 eras:** one book each, partly the same shape, not explained.
- **2021–2044: the hard one.** A wave of about 110 pala, largest near कर्क and
  मकर, as if the Sun's apogee or equation came from another book (ग्रहलाघव or a
  karana table). Every month still wrong in the two-number model, which uses no
  offset at all for these years, is either here or 1981 चैत.
- **1981 चैत is the sharp test.** Its मीन offset must stay above about −19.2
  pala. The fit gives −20.5, and 82.5° E with the textbook obliquity term about
  −22, so both put it a day early. Eight documents of the time say that is
  wrong. Any derivation has to explain this month first.

Steps: (1) derive `c` and `a` from the longitude and obliquity instead of
fitting them; (2) try the ग्रहलाघव and other karana Suns, with their rounding,
on 2021–2044; (3) explain when each almanac changed method.

**Pass:** no era table; all months read from books, all court-judged months
and the seven document-backed months (1977 जेठ, कात्तिक, माघ; 1981 चैत; 1989
मंसिर; 2004 जेठ, कात्तिक) as now; `crossval.py` no worse. **Stop:** if no derivation of the 2021–2044 Sun
is found after the published karana texts are tried, choose openly between a
few fitted constants and a short list of known misses. No per-month exceptions
in either case.

## Phase 2: every table-based calendar, not two

"The tables" are so far two Python libraries and two websites. Collect the
common JavaScript, PHP, Dart, Java and C# tables and the large apps, group
them by who copied whom, and compare each. Check how nepali-datetime's months
from 2084 were made.

**Pass:** one generated report listing every table and every difference, each
with its evidence.

## Phase 3: evidence for the open months

| Month | Has | Needs |
|---|---|---|
| 2000 बैशाख, 2008 माघ | one document, a day against us | a Kathmandu almanac or a dated paper |
| 1988 फागुन, 1993 साउन, 1998 असोज | one or two documents | the same |
| 2004 जेठ, 2008 चैत, 2018 पुस | one or two judgments, and documents for the first two | one more source |
| The rest of the 357 with neither book nor judgment | calculation, calendars, tables | any almanac of 1975–1985, 1988–2008 |

**Pass:** at least two independent sources for each month listed by name.

## Phase 4: keep it true

When the committee's 2084 book appears, compare all 12 months before reading
anything else into it. Repeat each year. Run the Phase 2 report in the tests.

---

# What I need from you

Ordered by how much each settles. Please don't look up our answer first: a
blind reading is worth far more. "Can't tell" is a useful answer.

## 1. Read 20 images

`panchang/research/oldbooks/human/batch1/`, 01.jpg to 20.jpg. Three columns matter:
the first (गते), the second (वार) and the English number at the right end (ता.).

- If गते goes back to १ on the page, give me that row and the row above it, if
  there is one: `00: १ शनि 5, before ३२ शुक्र 4`.
- If there is no १ (about half have none, on purpose), give me the first and
  last rows you can read clearly: `00: ७ सोम 1, २० आइत 14`.

(`00` and its numbers are made up.) Item 16 is meant to show a १ of another
month; read it like the rest.

*Settles:* every reading so far was made by Claude, twice. This is the first
check by a different kind of reader, on the months where a slip matters most.

## 2. Look at five months in the app you use

In Hamro Patro, Nepali Patro or a wall calendar's app, open each and tell me
the weekday and English date of गते १, and the app's name:
2085 बैशाख, 2089 कात्तिक, 2093 माघ, 2100 असोज, 1993 साउन.

*Settles:* which table the calendars people really use follow (Phase 2).

## 3. Open five library pages that block me

The British Library asks scripts to prove they're human, and I don't work
around that. Open each, check the cover or first page, and tell me the year
(विसं or शाके) and place if printed. If it is a printed Kathmandu almanac, send
photos or screenshots of every page with a day table.

1. <https://eap.bl.uk/archive-file/EAP1485-1-5-39> (best chance)
2. <https://eap.bl.uk/archive-file/EAP1485-1-9-125>
3. <https://eap.bl.uk/archive-file/EAP1485-1-1-91>
4. <https://eap.bl.uk/archive-file/EAP1485-1-3-85>
5. <https://eap.bl.uk/archive-file/EAP1485-1-3-82>

Most of that collection is from the far west, so expect some to be no use.

## 4. Try the Nepal Gazette from another connection

<http://rajpatra.dop.gov.np> never answers from this computer. Try it on mobile
data. If it opens, find any issue of माघ 2008 and send its first page.

## 5. Ask people, when you can

One old पात्रो settles 12 months. Most wanted, in order: **2000, 2008, 1998,
1993, 1988, 2018**. Family trunks, a local jyotish, Madan Puraskar Pustakalaya,
the National Archives, Keshar Library. A Gorkhapatra front page or a dated
letter, tamasuk or receipt works too, if it shows a BS date with a weekday or
an English date. A phone photo of the date line is enough.
