# Family calendar release checks

Checked on 2 January 2027. This is an offline verification of the single-file calculator. It does not claim a production deployment or an independent publisher placement.

## Data provenance

* Checked the [KHDA Dubai private-school calendar](https://web.khda.gov.ae/en/Resources/academic-calendar-dubai-private-schools) for the April and September cycles and the [Ministry’s three-year calendar via WAM](https://www.wam.ae/en/article/byvw45d-ministry-education-sets-three-year-academic) for the 2026/27 to 2028/29 school years, the curriculum exclusions and the mid-term exception. Ministry term boundaries are primary inputs. Summer gaps and workday counts are derived.
* Read the [published Taza data version](https://github.com/taza-ae/dubai-school-break-workdays/tree/a6a38e7189f65b72fb099abaa913d6eb03c2b991/data). The build checked the three CSV checksums against SHA256SUMS. The SHA256 of windows.csv is b993d313d1e94aacddd5c90d237c8d9489fb6345fd434e85b198bfb69b30e969.
* Recomputed each date and ISO weekday using Python date arithmetic. Compared all 299 window-date rows and 26 Monday–Friday or Monday–Saturday results across 13 windows. Each reference result was independently reproduced in Chromium. The reference columns count days before public holiday deductions.
* The 2027 summer gap is 3 July through 29 August inclusive with 40 Monday–Friday dates. The same-week plan covers 5 distinct dates and the separate-week plan 10. The AED 150 rate is an example only. No market-price inference is supported.

## Browser checks

The [automated test log](tests.log) records the exact Chromium build and HTML hash. The planner ran from local files with remote connections blocked. Tests covered single and paired schedules, Sunday–Thursday, Saturday working, closures, overlapping leave, help from others, invalid price and child counts, day bounds, leap day, keyboard input, CSV amounts in fils, and output at eight widths from 320 to 1440 pixels in three time zones.

The test changed the example to private dates and a distinctive price. Neither appeared in the copied link, HTML credit, caption, table or iframe. The public PNG export was checked at 1200 × 675 and reviewed visually, including logo placement. No network requests originated from the local planner. The publisher page and cross-origin iframe were intercepted in memory for an isolated framing check. Chromium loaded the copied snippet and switched to the separate-week plan within the frame.

## Release boundary

Publish only family-calendar.html for the calculator. No JavaScript, CSS, data or logo file must be served alongside it. The data snapshot is static. Recheck the source calendars before future releases. Confirm the live URL returns the expected HTML and the live framing policy permits third-party embedding. A publisher may still restrict frames. The linked HTML table and PNG remain alternatives. Native Safari, screen readers, live clipboard permissions and physical print output were not independently tested.

[Desktop](desktop.png) · [Mobile](mobile.png) · [Editor export](sample.png) · [Build log](build.log)
