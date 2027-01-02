# Put Dubai rent movements on your site

[Open the single HTML file](rental-pressure.html). It compares three-month rent index changes on renewals and new leases. Pick a window and switch among all homes, apartments or villas. Each chart is accompanied by its figures, reporting period and source.

The [Taza Rental Pressure Index](https://taza.ae/research/studies/dubai-rental-pressure-index/) holds the housing mix fixed for the combined series. A positive gap means renewal growth exceeded new lease growth, including periods when both fell. The measure cannot determine which lease costs less in dirhams.

## Add it to an article

1. Copy the style block into your stylesheet and the entire figure, including its script, into the article template. Alternatively, host the HTML file directly. No package manager, API key or build step is needed.
2. Keep the visible study and DDSE table credits. Edit the headline and colours to fit your publication. Describe changes in the method note. Your editorial policy determines link attributes.
3. For a strict Content Security Policy, move the script into a same-origin file and reference it in the same place with a classic script tag. Keep it inside the figure. Allow https://taza.ae in your existing connect-src policy. A CMS that strips JavaScript needs a template-level integration.

The figure makes one anonymous [JSON request](https://taza.ae/research/desk/dubai-rental-pressure-index/records.json) on load. The browser omits cookies and the referring page URL. As with any direct request, the server receives ordinary connection metadata including the IP address and the requesting origin. There are no analytics scripts, tracking pixels or browser storage. Selection changes stay local.

## Choose how to update

**An ongoing tracker.** The default endpoint follows the published series. Compare the last observation with today's month in UTC. A lag of more than two calendar months triggers the historical label. This is a display rule, with no promise of a release date. Each view shows the observed period. Invalid values, inconsistent gaps, out-of-order months and failed requests leave the linked study in place.

**A dated story.** For an account of one particular month, store an exact local copy of the table and its source notices with your article. Replace the endpoint with that local URL. Record the retrieval date, content hash and corresponding edition. Cite the [first edition](https://doi.org/10.5281/zenodo.25676965) only for the April 2025 to November 2026 release. Label the chart as an archive and retain the original credit.

**A busy publication.** Cache one copy server-side. Use the original URL with If-None-Match on refresh, retain the good copy on 304, and check an updated file before replacing it. Set a descriptive User-Agent with a working publisher contact. This also keeps requests from individual readers on your own server. Use only [listed URLs](https://taza.ae/research/press/sources/access.json) under the [public research terms](https://taza.ae/terms/#research-feeds).

## Verify and credit

The [field definitions](https://taza.ae/research/desk/dubai-rental-pressure-index/datapackage.json) explain the units. To reproduce a reading, subtract new_pct from renew_pct in the same row of [the table](https://taza.ae/research/desk/dubai-rental-pressure-index/data.csv), then round the difference for display. Comparing already rounded values can change the last digit.

Taza Research calculated the gap using [Dubai Data and Statistics Establishment table 250159075](https://data.dubai/o/dda/data-services/dataset-metadata?datasetId=250159075&download=true), based on Ejari. Data and adaptations retain the Dubai Open Data Licence. Preserve the [source notice](https://github.com/taza-ae/dubai-rental-pressure-index/blob/main/NOTICE.md). Text and chart © Taza Research under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Indicate edits and retain the original source links. No endorsement is implied.

See [the calculation](https://github.com/taza-ae/dubai-rental-pressure-index/blob/main/METHOD.md) and [other monthly series](https://taza.ae/research/press/sources/indices.json).
