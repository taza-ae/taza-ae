# Dubai family calendar

[Open the planner](https://taza.ae/research/press/republish/family-calendar.html) · [Taza Research](https://taza.ae/) · [School calendar study](https://taza.ae/research/studies/dubai-school-break-workdays/) · [Zenodo data edition](https://doi.org/10.5281/zenodo.25896028)

**A family with two working adults can use ten leave days and still need either 30 or 35 days of summer camp.** Both adults work Monday to Friday in this example. Each has one week of leave. If both take 5–9 July 2027 off, they cover five weekdays between them. If the second takes 12–16 July instead, they cover ten. At an illustrative AED 150 per child per day, a family with one child could spend AED 750 less.

| Dubai summer 2027 | Same week | Separate weeks |
|---|---:|---:|
| Weekdays between school years | 40 | 40 |
| Adult leave days, added together | 10 | 10 |
| Distinct weekdays covered | 5 | 10 |
| Weekdays at camp | 35 | 30 |
| Illustrative camp fees, AED | 5,250 | 4,500 |

The comparison assumes camp operates every weekday and there is no additional care or holiday. The example rate is a scenario input. It does not measure market prices. A family might prefer to take time off together.

## Make your own plan

Open [family-calendar.html](family-calendar.html) in a browser. It needs JavaScript and works offline.

1. Select the school year start and break. For other dates, enter the first day off and the date when classes resume. Custom windows can span up to 92 days.
2. Pick one or two adults. Set the regular days each works and the days camp operates. The example starts with a shared week of leave. Use **Clear marked dates** to start without it.
3. Enter the number of children attending, the quote per child per day and any daily extras for the family. A taxi for the whole family counts once.
4. Select A off, B off, Other care or Camp closed, then tap the relevant dates. Tap again to undo. An off-duty adult covers a full day. Help replaces adult leave marks on that date. A date with both adults off counts once.
5. Check **Still need care** before relying on the budget. Any date marked Gap has neither cover nor camp. The estimate omits its cost. Export your own dated CSV or print the plan if needed. Neither is intended for public sharing.

The planner sends no household data to Taza, requires no account and stores no browser history of plans. The URL carries no user inputs. The browser or device may retain downloaded files and print jobs.

## Method and coverage

The [Dubai private-school calendar](https://web.khda.gov.ae/en/Resources/academic-calendar-dubai-private-schools) and [Ministry announcement via WAM](https://www.wam.ae/en/article/byvw45d-ministry-education-sets-three-year-academic) provide dates. The [source dataset](https://github.com/taza-ae/dubai-school-break-workdays/tree/a6a38e7189f65b72fb099abaa913d6eb03c2b991/data) covers 13 intervals through spring 2029. Dates were checked on 2 January 2027.

The final school day is 2 July 2027 on the Ministry plan. Classes resume on 30 August, leaving 58 dates from 3 July through 29 August. The Ministry plan excludes Indian, Bangladeshi and Pakistani curricula. The October windows apply to the Ministry curriculum. Some other schools may split the break. Two April-cycle intervals have both endpoints in the KHDA source. Always confirm the school’s actual calendar.

Only dates on which all selected adults work need cover. Subtract the union of adult leave and other care. Intersect the remainder with the camp schedule after individual closures. Cost equals the resulting count multiplied by the daily rate for all children plus daily family extras, applied once per attended date. Prices use integer fils. No holiday is deducted automatically. Enter confirmed days off yourself.

The model assumes all children share a calendar and camp, and at least one non-working adult can cover the day. It does not model shifts by hour, different schools, rotating rosters, weekly packages, employer policy or the price of backup care. The overlap suggestion assumes leave can be rescheduled.

## For editors and developers

The public example is fixed. **Copy link**, **Copy caption**, **Copy embed**, **HTML credit**, **Copy HTML table** and **Save chart PNG** never use a household’s entries. Publishers that disallow frames can use the standalone table or the [1200 × 675 chart](verify/sample.png) and [editable SVG](chart.svg). Preserve the attribution and assumptions.

```html
<iframe title="Dubai school break and camp calculator"
  src="https://taza.ae/research/press/republish/family-calendar.html#embed"
  width="100%" height="900" style="border:0"
  loading="lazy" referrerpolicy="no-referrer"></iframe>
<p><a href="https://taza.ae/research/press/republish/family-calendar.html">Dubai family calendar</a>
by <a href="https://taza.ae/">Taza Research</a>, using KHDA and UAE Ministry of Education dates.</p>
```

Suggested credit — [Taza Research (taza.ae)](https://taza.ae/), [Dubai family calendar](https://taza.ae/research/press/republish/family-calendar.html), using KHDA and UAE Ministry of Education dates. The DOI above identifies the underlying calendar study.

## Rebuild and test

Pass the path to a checkout of the school study pinned above. Only the single HTML file is required at runtime. Building uses Python’s standard library. The tests use Playwright for Python and Chromium.

```sh
python3 build.py /path/to/dubai-school-break-workdays
python3 tests.py /path/to/dubai-school-break-workdays
```

[Verification notes](verify/PROTOCOL.md) · [Chromium log](verify/tests.log) · [Full-page mobile preview](verify/mobile.png)
