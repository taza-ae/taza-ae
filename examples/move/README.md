# Renew or move? A Dubai rent calculator

[Open the calculator](https://taza.ae/research/press/dubai-rents-2026/moving-cost.html) · [Read the rent study](https://taza.ae/research/press/dubai-rents-2026/#move-cost) · [Download the comparison table](https://taza.ae/research/press/dubai-rents-2026/moving.csv)

A renewal at AED 96,000 and a new flat at AED 88,000 leave AED 3,000 after AED 5,000 in moving costs. If the new lease starts early, each extra day costs about AED 241. At 12 days of overlap the saving is AED 107. At 13, moving costs AED 134 more. These are worked examples. A notice period alone does not imply double rent.

## Use in a story

Open `moving-cost.html` directly or serve the file on your own HTTPS site. The calculator has no runtime dependencies, cookies, tracking or background data requests. The table inside it is a fixed snapshot of the original study. If embedding on another site, check that your content security policy permits scripts and styles in this file. A directly linked page also works.

**Copy scenario link** includes the selected rents, fees and dates in the URL fragment. Anyone with the link can read these values. **Copy calculation** includes the figures and the same link. Both open the example on Taza. To quote only the public area figures, choose an area and threshold and use **Copy caption** or **Copy HTML**. These two options exclude personal inputs.

A ready-to-use credit for an unchanged comparison follows.

> [Taza Research (taza.ae)](https://taza.ae/research/press/dubai-rents-2026/#move-cost), using Dubai Land Department data. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## How the comparison works

Let **d** be the day after the final paid day on the current lease minus the first paid day at the new flat. For a lease ending on 31 March, moving on 20 March gives 12 days of overlap. Moving on 1 April gives zero. Moving on 2 April leaves a one-day gap.

- Staying costs the proposed annual renewal rent.
- Moving costs the new annual rent × (365 + d) ÷ 365, plus one-off expenses. When d is negative, add the full cost of temporary housing in the gap.
- Savings equal the cost of staying minus the cost of moving. The largest whole number of overlap days that still leaves a positive saving excludes an exact tie.

This compares the same 365 days after the current lease and includes any earlier rent on the new property. The old rent until expiry is common to both options. The new rent is prorated at a constant daily rate even if the calculation extends beyond that lease. The result estimates expense rather than cash due on signing. Use actual offers and check your own lease deadlines. The calculator makes no assumptions about required notice, penalties or refundable deposits.

The date difference uses UTC calendar days to avoid daylight saving errors. Permitted dates for the final day are 2001 through 2098. Overlaps and gaps are limited to 364 days. Whole amounts up to AED 20 million are accepted. Internal comparisons use integer multiples of 1/365 of a dirham. Totals are rounded for display.

## What the historical data show

The separate market panel compares new leases and renewals for September through November 2025 and 2026. Each group matches a project and bedroom count and has at least five of each type in both periods. The 790 groups in 498 projects are counted equally. Fifteen selected neighbourhoods appear separately. They do not sum to the citywide sample.

The bars count groups where the median annual rent on new leases fell below the renewal median by **more than** the chosen amount. A difference exactly equal to the threshold is excluded. The 14 cutoffs use the published table without interpolation. These results compare different flats. They cannot measure individual moving bills, notice dates or current offers.

[Data and methods](https://taza.ae/research/press/dubai-rents-2026/#methods) · [Original study on GitHub](https://github.com/taza-ae/dubai-rents-2026) · [Archived study](https://doi.org/10.5281/zenodo.25798623)

© 2027 Taza Research. Original editorial material and charts are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Indicate changes. The underlying sources and brand marks retain their own rights. See the [study reuse notice](https://github.com/taza-ae/dubai-rents-2026/blob/main/LICENSE.md). No government endorsement is implied.
