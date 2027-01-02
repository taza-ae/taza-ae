# Dubai charts for websites

[Taza Research (taza.ae)](https://taza.ae/research/) · [Try a chart](https://taza.ae/research/press/sources/publisher.html) · [Study catalogue](https://taza.ae/research/studies/)

Build a responsive HTML figure with a small SVG, monthly values, source credit, limitations and an archive link. No runtime dependencies, API key, tracking pixel or remote scripts. Use at build time to keep the final page independent of external requests.

```sh
npm install https://raw.githubusercontent.com/taza-ae/taza-ae/main/examples/publish/downloads/taza-research-1.0.1.tgz
```

Save as `chart.mjs` and run `node chart.mjs` with Node.js 20 or newer.

```js
import {load} from '@taza/research';
import {writeFile} from 'node:fs/promises';
const chart = await load('pay');
console.log(chart.latest, chart.unit);
await writeFile('figure.html', chart.html());
```

`chart.points` contains {month, value} observations. `chart.markdown()` gives a dated summary. To work offline, use `fromData(topic, catalog, records)` with parsed JSON from the two endpoints below. Browser users can import index.js as a module. Use a timeout signal in the optional second argument to load, for example `{signal: AbortSignal.timeout(8000)}`.

## Choose a series

| Topic | What it measures | Records |
| --- | --- | --- |
| `pressure` | [Renewal growth minus new lease growth over three months.](https://taza.ae/research/studies/dubai-rental-pressure-index/) | [JSON](https://taza.ae/research/desk/dubai-rental-pressure-index/records.json) |
| `pay` | [Income needed for a modelled new lease at 30% of monthly pay.](https://taza.ae/research/studies/dubai-affordability-index/) | [JSON](https://taza.ae/research/desk/dubai-affordability-index/records.json) |
| `cost` | [Basket with a new flat lease. January 2025 = 100.](https://taza.ae/research/studies/dubai-cost-of-living-index/) | [JSON](https://taza.ae/research/desk/dubai-cost-of-living-index/records.json) |
| `supply` | [Declared units in projects with completion dates in the trailing three months.](https://taza.ae/research/studies/dubai-housing-supply-monitor/) | [JSON](https://taza.ae/research/desk/dubai-housing-supply-monitor/records.json) |
| `yield` | [Annualised model for new leases after a fixed service charge.](https://taza.ae/research/studies/dubai-net-yield-index/) | [JSON](https://taza.ae/research/desk/dubai-net-yield-index/records.json) |

## Updates and reuse

Each load fetches the [release feed](https://taza.ae/research/press/sources/indices.json) and one monthly records file. No telemetry. If you run it in a reader’s browser, that browser contacts taza.ae. Cache the result for a daily or monthly build. Keep the last successful output if the network fails, the reported period differs or a monthly value is missing. If an edition is revised for the same month, dates alone cannot detect it. Retain the two input files and the DOI for a fixed story.

The figure is a static snapshot. Check the month and the limitations before publishing. Keep the visible source, licence and provider notice with it. Identify any changes. The code is MIT licensed. Taza’s original editorial graphics and text use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Source data carry their own terms, linked in each figure. [Permitted public files](https://taza.ae/research/press/sources/access.json) · [Terms](https://taza.ae/terms/#research-feeds).
