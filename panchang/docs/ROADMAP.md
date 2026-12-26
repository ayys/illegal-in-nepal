# Roadmap: a formula-only calendar that matches the published ones

Goal: every month start of BS 1975–2100 computed, no table of dates or fitted
offsets in the code, and no unexplained difference from any table-based
calendar. Written 27 December 2026.

## Decided (27 December 2026)

- **Dates come first.** The live calendar keeps its 61 measured numbers until a
  formula reproduces every month. The formula work is a research track.
- **Evidence wins.** Where a popular app or table differs from a source of the
  time, we follow the source and record the table's date as its error.
- **The whole range counts,** 1975–2100. The old years need old almanacs; from
  2084 the dates are a prediction until the committee's books appear.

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
| **Derived, nothing fitted** (below) | **1** | 2027 बैशाख |

The years in which each model starts and stops are extra, not counted above.
The almanacs did change method, between known books (2020/2022, 2044/2045,
2062/2063), so those change years will probably remain as named constants even
when every per-sign number is gone.


**The derived rule (27 December 2026).** Three terms, each with a textbook or
historical value:

1. *A clock 10 minutes behind* (−25 pala), 1975–2059: the gap between Nepal's old
   time, UTC+5:40, and India's, +5:30.
2. *The obliquity part of the equation of time* (उदयान्तर) from the textbook 24°,
   1975–2044.
3. *The Sun's apogee at 78°*, the ग्रहलाघव value, in place of the सूर्य सिद्धान्त's
   77°17′, 2021–2044.

From 2060 there are no terms. It gives today's date in 1,511 of 1,512 months, and
keeps every month read from a book and every document-backed month, 1981 चैत
included. How good each part is:

- **1975 era: explained.** Terms 1 and 2 give its 12 numbers to 3.2 pala, near the
  books' own 2.5. Varanasi's longitude in place of the 10 minutes also saves
  1981 चैत, but fits worse (4.5); 82.5° E fits as well (3.1) and loses it. The clock
  was picked from four such guesses, so it is a good explanation, not proof.
- **2021–2044: half explained.** Searching for the best apogee gives 78.0° without
  being told. But about 22 pala is left over per sign, the same in 17 books to
  1.5 pala, so it is a fixed table, not yearly rounding. ग्रहलाघव's own equation
  fits worse than the सूर्य सिद्धान्त's, and whole-arcminute rounding doesn't help.
- **2005 and 2017 eras:** about 21 and 12 pala are left over; one book each.
- **2045–2059:** the clock alone, without term 2. Why it was dropped is unknown.

So the printed sankranti *times* are missed by 21 pala rms (today's numbers: 1.1).
The dates come out because few months fall that close to a boundary. The one
that fails, 2027 बैशाख, has five court judgments on today's date.

A tuned mix (apogee 77.8°, another constant) gets all 1,512, but it is the best
of about 120 tries and has no source, so it doesn't count.

**Tried on 2021–2044 without success** (pala left over per sign, after the best
constant; the 78° rule leaves 22):

- Published month lengths, from OCR of Sewell and Dikshit (1896), Sewell's
  *Siddhantas and the Indian Calendar* and Warren (1825): सूर्य सिद्धान्त 76, आर्य
  89, आर्य with Lalla's correction 91, ब्रह्म 34, शिरोमणि 110, Warren 77. The first
  matches 2045 on to 4–5, as expected.
- 96 variants of a Sun table printed every 1 to 15 days to whole arcminutes: 22
  at best, no better than no rounding.
- 168 variants of the Sun's equation, its rounding and its apogee: 21 at best.

No month table was found for ग्रहलाघव, मकरन्द, तिथिचिन्तामणि or Nepali practice. More
guessing would only find a coincidence, so this waits for a source: the
committee's answer, a सारिणी, or Uma et al., *JAHH* 21 (2018) 202–210, which
compares मकरन्द with others and wasn't readable from here.

What to look for: the printed month-length table behind 2021–2044. Its month lengths,
from the books, in days|ghati|pala: मेष 30|54|09, वृष 31|25|37, मिथुन 31|37|47,
कर्क 31|29|29, सिंह 31|01|52, कन्या 30|26|49, तुला 29|54|51, वृश्चिक 29|29|39,
धनु 29|19|43, मकर 29|25|48, कुम्भ 29|48|58, मीन 30|20|49 (each good to about 2
pala). A सङ्क्रान्ति सारिणी with these numbers would finish the phase.

**Pass, and only then swap it in:** no per-sign numbers; the same date as today
in all 1,512 months, or a source of the time showing that today's date is
wrong; `crossval.py` no worse. **Until then** the live calendar doesn't change.
If the published karana texts are exhausted without a match, write down what
was tried and leave the numbers in place. No per-month exceptions either way.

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
| The rest of the 357 with neither book nor judgment | calculation, calendars, tables | Kathmandu almanacs of 1975–1985 and 1988–2008 (list below) |

**Pass:** at least two independent sources for each month listed by name.

## Phase 4: keep it true

When the committee's 2084 book appears, compare all 12 months before reading
anything else into it. Repeat each year. Run the Phase 2 report in the tests.

---

# What I need from you

Ordered by how much each settles. Please don't look up our answer first: a
blind reading is worth far more. "Can't tell" is a useful answer.

## 1. Read page images (first batch done)

Batch 1, 27 December 2026: 20 pages, 40 rows, 39 as we have them. The other is
2031 माघ, where the book is known to differ. New batches go in the same game, the
**Patro page reader**: <https://claude.ai/artifact/XFt6X5xc99oj1NsRm44Lm4>
(source in `panchang/research/human/`).

*Settles:* this was the first check by a different kind of reader, on the months
where a slip matters most.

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

## 5. Go to a library

One Kathmandu पात्रो settles its whole year, and usually बैशाख of the next. Almost
all of the 357 unbacked months are in the years below. Ask for जेबी पात्रो,
पञ्चाङ्ग or तिथिपत्र printed in Kathmandu.

| Priority | Years | Why |
|---|---|---|
| First | 2000, 2008, 1998, 1993, 1988 | hold a month still in doubt |
| Second | 2004, 2018, 1977, 1981, 1989 | hold a doubtful month that other papers already back |
| Third | 2002–2003, 2005–2007, 1999, 2001, 1994–1996, 1992, 1990 | nothing but calculation |
| Fourth | 1978–1980, 1982–1985, 1975–1976 | the same, further back |

Places to try: Madan Puraskar Pustakalaya, the National Archives, Keshar
Library, Tribhuvan University Central Library. Ask first whether photos are
allowed.

What to photograph, flat and in daylight:

1. The cover or first page, with the year and where it was made.
2. Every page with a day table, from बैशाख १ to the last page of चैत. Check that
   the English date column at the right end is in the frame and sharp.

If there is no almanac for a year, ask for **Gorkhapatra** (from 1958 BS). One
front page from inside a month settles that month if its date line has the गते
and the weekday. For the months in doubt: 1988 फागुन, 1993 साउन, 1998 असोज,
2000 बैशाख, 2008 माघ, 2004 जेठ, 2008 चैत, 2018 पुस.

## 6. Ask people

Message for family, a jyotish or a second-hand bookseller:

> नमस्ते। म पुराना पात्रो (पञ्चाङ्ग) खोज्दै छु, विशेष गरी वि.सं. १९८८, १९९३, १९९८,
> २००० र २००८ सालका, काठमाडौंमा छापिएका। १९७५ देखि २००८ सम्मको कुनै पनि साल भए
> काम लाग्छ। पात्रो दिनु पर्दैन, पानाहरूको फोटो भए पुग्छ।

Message for the panchang committee (नेपाल पञ्चाङ्ग निर्णायक विकास समिति):

> नमस्ते। म पुराना पात्रोसँग रुजु गरेर वि.सं. १९७५ देखि २१०० सम्मको महिनाको पहिलो
> गते गणना गर्ने कार्यक्रम बनाउँदै छु। तीनवटा कुरा बुझ्न चाहन्थेँ:
> १) समितिसँग २००८ सालअघिका पात्रो छन्? हेर्न वा फोटो खिच्न मिल्छ?
> २) वि.सं. २०२२–२०४४ का पात्रोमा सूर्यको संक्रान्ति कुन करण ग्रन्थ वा सारिणीबाट
> गणना गरिन्थ्यो? २०४५ र २०६० तिर विधि फेरिएको हो?
> ३) संक्रान्ति सूर्यास्त वा मध्यरातको ठ्याक्कै नजिक परे महिनाको पहिलो गते कसरी
> निर्णय गरिन्छ? (जस्तै २०९३ माघ)

The committee's second answer could solve Phase 1 outright.
