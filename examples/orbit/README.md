# Dubai’s coast through 42 years of satellite records

[Explore the original coast atlas](https://taza.ae/open-data/dubai-coastline/) · [Open the interactive graphic](https://taza.ae/research/press/republish/dubai-orbit.html) · [Download the compact table](dubai-orbit.csv) · [Get the static SVG](dubai-orbit.svg)

**Five years accounted for 58% of the net land gain in Dubai’s coastal study area.** On the Landsat series the study area gained 46.74 km² between 2004 and 2009, the largest of the 37 available five-year changes. The net gain from 1984 to 2026 was 80.03 km².

[![Annual outlines of the Dubai coast and estimated net land gain since 1984. Landsat measures 80.03 square kilometres in 2026 and Sentinel-2 measures 67.97.](dubai-orbit.svg)](https://taza.ae/open-data/dubai-coastline/#year=2026)

[View the five-year comparison](https://datawrapper.dwcdn.net/kerhV/1/) · [Adapt it on Datawrapper River](https://app.datawrapper.de/river/_/kerhV) · [Download the plotted values](../charts/dubai-coast-five-year.csv)

## Use this in a story

Open `dubai-orbit.html` locally or put it on your own site. It is a single file. All 42 coastlines, dates, values, styles and code are inside. The controls work without cookies, network requests or API keys. For example, add `#year=2009` to show the last year in the largest five-year gain.

Choose a year. **Save map & chart** exports an SVG containing the map, chart, credits, caveats and a link to that year in the Taza atlas. **Copy caption** and **Copy HTML credit** include the source URL. A static 2026 chart and a year-by-year table remain available with JavaScript disabled. You can also put the static image and caption in the body of a story.

```html
<figure>
  <img src="dubai-orbit.svg" alt="Net land gain from 1984 to 2026 in the Dubai coastal study area was 80.03 km² on Landsat. A gain of 46.74 km² came between 2004 and 2009." style="width:100%;height:auto">
  <figcaption>
    Simplified shorelines and calculations by
    <a href="https://taza.ae/open-data/dubai-coastline/#year=2026">Taza Research (taza.ae)</a>,
    dubai-coastline v1.1.2,
    <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.
    Landsat imagery courtesy of the U.S. Geological Survey.
    Contains modified Copernicus Sentinel data (2017–2026).
  </figcaption>
</figure>
```

## Reproduce the finding

1. Filter the [published measurements](https://github.com/taza-ae/dubai-coastline/blob/v1.1.2/land_added.csv) to the rows with `zone=all`. Use the published `land_added_km2` field. Subtracting rounded total area values can change the last decimal.
2. Keep Landsat and Sentinel-2 separate. Both compare with Landsat in 1984. Cloud obscured 1985. No date was filled in.
3. For each Landsat year with an observation exactly five calendar years earlier, subtract the earlier net figure. The largest gap is 58.41 − 11.67 = 46.74 km². That is 58.4% of 80.03 km², rounded to one decimal place.
4. In `dubai-orbit.csv`, the last column identifies the outline source. The two columns ending in `since_1984` are cumulative net changes. The five-year figures overlap. Do not sum any of these columns down the table. Empty fields indicate unavailable comparisons.

```python
import csv
from decimal import Decimal
from pathlib import Path

with Path("dubai-orbit.csv").open(encoding="utf-8") as f:
    area = {int(r["year"]): Decimal(r["landsat_net_km2_since_1984"]) for r in csv.DictReader(f)}
windows = [(area[y] - area[y - 5], y - 5, y) for y in area if y - 5 in area]
assert len(windows) == 37
assert max(windows) == (Decimal("46.74"), 2004, 2009)
print(f"{max(windows)[0] / area[2026]:.1%}")
```

## Interpretation

The observation grid includes short strips of neighbouring coasts. Canals count against net gains. Enclosed ponds fall on the land side of the shoreline. These figures do not measure buildable area. The shorelines are annual summaries. Small annual changes can reflect tides or mixed pixels. The series agree on the direction of change in only four of nine overlapping intervals.

The finer Sentinel-2 series starts in 2017 and uses same-year Landsat water frequency in cells with fewer than three valid Sentinel-2 observations. A 30 m Landsat pixel can hide a channel visible on a 10 m grid. The map uses simplified lines in a local equirectangular projection, north up. Values come from the source table, independent of the display geometry. Read the [method](https://github.com/taza-ae/dubai-coastline/blob/v1.1.2/METHOD.md) before drawing conclusions.

## Sources and reuse

[Taza (https://taza.ae)](https://taza.ae/), [dubai-coastline](https://taza.ae/open-data/dubai-coastline/). [Edition 1.1.2](https://doi.org/10.5281/zenodo.25753247) · [source outlines](https://github.com/taza-ae/dubai-coastline/tree/v1.1.2/coastline) · [licence and notices](https://github.com/taza-ae/dubai-coastline/blob/v1.1.2/LICENSE.md).

The compact table reshapes the published whole-coast series and adds five-year differences. The graphic simplifies the outlines for display. Data, prose and graphics are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Keep the credit, link to the licence and identify any changes. Example code is available under [MIT](LICENSE). No endorsement or trademark rights are implied.

Landsat imagery courtesy of the U.S. Geological Survey. Contains modified Copernicus Sentinel data (2017–2026).
