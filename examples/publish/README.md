# Dubai data for websites and notebooks

[Open the chart builder](https://taza.ae/research/press/sources/publisher.html) · [Monthly release feed](https://taza.ae/research/press/sources/indices.json) · [Taza Research (taza.ae)](https://taza.ae/research/)

[Satellite graphics and data for reuse](satellite/) · [School break planner](https://taza.ae/research/press/republish/family-calendar.html)

Pick the monthly measure you need. Keep a dated copy of the figure in a news story or regenerate it when you build your dashboard. Each figure includes the month, units, limitations, links to the source study and archive, provider credits and a table of values.

| Use case | Start here |
| --- | --- |
| Article or newsletter | [Copy the HTML or Markdown](https://taza.ae/research/press/sources/publisher.html) |
| Self-hosted WordPress | [Try the demo](https://playground.wordpress.net/?blueprint-url=https%3A%2F%2Fraw.githubusercontent.com%2Ftaza-ae%2Ftaza-ae%2Fmain%2Fexamples%2Fpublish%2Fwordpress%2Fblueprint.json) · [Instructions](wordpress/) · [Installable ZIP](https://raw.githubusercontent.com/taza-ae/taza-ae/main/examples/publish/downloads/taza-index-charts.zip) |
| Python or Jupyter | [Examples](py/) · [PyPI](https://pypi.org/project/taza-research/) |
| JavaScript | [Examples](js/) · [Package archive](downloads/taza-research-1.0.1.tgz) |
| Interactive feature | [Vegetation change](earth/) · [School holidays and camp budgets](family/) |

## Start with one figure

```sh
python -m pip install taza-research==1.0.1
```

```python
from taza_research import load
print(load("pay").markdown())
```

For Node.js 20 or later use [@taza/research on npm](https://www.npmjs.com/package/@taza/research) or download the exact release archive. Check the [file hashes](downloads/SHA256SUMS) before deploying.

```sh
npm install @taza/research@1.0.1
node --input-type=module -e "import {load} from '@taza/research'; console.log((await load('pay')).markdown())"
```

The tests in this directory use live public data. After installing both packages locally, run `node tests/test.mjs` and `python tests/test.py`. Each prints the full numeric series and sources for comparison.

## Rights and privacy

Each project has its own licence. The JavaScript and Python libraries use MIT. The WordPress plugin uses GPL v2 or later. Check the provider notice on each chart for redistribution terms. Attribute original editorial graphics to [Taza Research (taza.ae)](https://taza.ae/research/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), link the individual study and mark adaptations. No analytics or advertising code is bundled. Hosted media and live data requests contact taza.ae.
