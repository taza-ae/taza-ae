# Dubai charts for Python and Jupyter

[Taza Research (taza.ae)](https://taza.ae/research/) · [Try a chart](https://taza.ae/research/press/sources/publisher.html) · [Study catalogue](https://taza.ae/research/studies/)

Generate a responsive HTML figure with an inline SVG, monthly values, credits and the original archive link. Python 3.9 or newer. Standard library only.

```sh
python -m pip install taza-research
```

```python
from pathlib import Path
from taza_research import load

chart = load("pay")
print(chart.latest, chart.unit)
Path("figure.html").write_text(chart.html(), encoding="utf-8")
```

In Jupyter, put `chart` on the last line of a cell to display it. Save `chart.markdown()` with your notebook if the viewer removes HTML. Use `chart.points` for an ordered tuple of (month, value) pairs. To work offline, use `from_data(topic, catalog, records)` with parsed JSON from the two endpoints below. The network timeout defaults to 15 seconds per request. Set it with `load("pay", timeout=8)`.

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
