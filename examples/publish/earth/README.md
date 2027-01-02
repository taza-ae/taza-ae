# Where did Dubai get greener?

[Open the comparison](https://taza.ae/research/press/republish/compare-earth.html) · [View the original satellite atlas](https://taza.ae/open-data/dubai-from-space/) · [SVG](compare-earth.svg) · [CSV](compare-earth.csv)

**The same year looks very different against two baselines.** In the mainland Dubai study area, Landsat mapped 210.18 km² of vegetation in 2026. That was 22.75 km² below [2024](https://taza.ae/research/press/republish/compare-earth.html#from=2024&to=2026&ha=1) and 28.22 km² above [2023](https://taza.ae/research/press/republish/compare-earth.html#from=2023&to=2026&ha=1). Heavy April rain preceded an unusually green 2024 season. The satellite classification includes desert plants.

Between 2024 and 2026, **210 squares each gained at least a hectare** of mapped vegetation while 794 each lost at least a hectare. Across all squares, the sum of positive changes was 9.1260 km² and the sum of negative changes was −31.8762 km². The net was −22.7502 km². These are changes in grid totals. Growth and loss inside the same square can offset each other.

[![Three maps of Dubai showing vegetation in 2024 and 2026 and the difference between them](compare-earth.svg)](https://taza.ae/research/press/republish/compare-earth.html#from=2024&to=2026&ha=1)

## Use the maps

Open `compare-earth.html` in a browser. The data and drawing code are built in. No account, API key, external scripts or network access are needed for the comparison.

1. Choose an earlier and a later year. The three panels show the same squares at the same scale. The two annual maps share a colour key. The change map uses teal for gains and orange for losses.
2. Use a minimum absolute difference of 1, 2, 5 or 10 hectares. This filters the colours and counts only. All 5,226 squares contribute to the total.
3. Select a square, enter a code such as `E330N2786`, or jump to the largest gain or loss. A marker links the same location across the maps. The downloaded figure omits the marker.
4. Download the selected SVG and CSV. Copy the matching caption, HTML credit or URL. Share links retain the two years and cut-off. They do not store a particular square.
5. Select **Embed** for an iframe and a visible credit that links to the initial comparison. On smaller screens readers switch between maps using year and change buttons.

## For publishers

For an interactive embed, paste the generated code in your article. Keep the outside caption so people can reach the data if the frame is blocked. You can also host this HTML on your own site and use its local URL in the iframe. Allow scrolling for narrow columns.

```html
<iframe src="https://taza.ae/research/press/republish/compare-earth.html#from=2024&amp;to=2026&amp;ha=1&amp;embed=1"
  title="Dubai vegetation in 2024 and 2026" width="100%" height="1260"
  loading="lazy" style="border:0;display:block;height:clamp(1160px,calc(1700px - 60vw),1510px)"></iframe>
<p>Adapted by <a href="https://taza.ae/research/press/republish/compare-earth.html#from=2024&amp;to=2026&amp;ha=1">Taza Research · taza.ae</a>
from <a href="https://taza.ae/open-data/dubai-from-space/">Taza, Dubai from space</a>
(<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>).
Landsat imagery courtesy of the U.S. Geological Survey.
Study region from geoBoundaries ARE ADM1,
<a href="https://www.openstreetmap.org/copyright">© OpenStreetMap contributors, ODbL 1.0</a>.</p>
```

For static publication, serve the SVG as an image with descriptive alt text. Add a visible link or use **HTML credit** below the image. An SVG used through an image tag cannot provide clickable internal links. Mark any edits or translations.

## For developers

The bundled example is 2024 to 2026 with a one-hectare cut-off. The UTF-8 CSV has one row per grid square. The HTML can export any of 861 ordered year pairs at four cut-offs.

| Columns | Meaning |
|---|---|
| `cell` | 1 km UTM grid ID. Easting and northing in whole kilometres at the southwest corner, WGS 84 / UTM zone 40N, EPSG:32640 |
| `lon`, `lat` | Centre point in degrees, WGS 84 |
| `region_ha` | Area sampled in this square, including any nearshore water |
| `year_a`, `year_b` | Earlier and later dry seasons |
| `green_a_ha`, `green_b_ha` | Hectares of pixels classified as vegetation in each season |
| `change_ha` | Later minus earlier, in hectares |
| `threshold_ha`, `category` | Inclusive magnitude cut-off and `gain`, `loss` or `below_threshold` |

Sum `change_ha` over the full file, then divide by 100 to get net km². Rounded annual figures can differ from this calculation by 0.01 km². A square can have more than 100 sampled hectares because pixels are assigned by centre and a 1,000 m side covers 33 or 34 centres spaced 30 m apart. Squares along the study boundary can be partial.

## Sources and interpretation

The [source release v1.0.3](https://github.com/taza-ae/dubai-from-space/tree/v1.0.3) contains the [annual totals](https://github.com/taza-ae/dubai-from-space/blob/v1.0.3/data/green_by_year.csv), [cell series](https://github.com/taza-ae/dubai-from-space/blob/v1.0.3/data/grid/green_ha_by_year.csv), [coordinates](https://github.com/taza-ae/dubai-from-space/blob/v1.0.3/data/grid/cells.csv) and [method](https://github.com/taza-ae/dubai-from-space/blob/v1.0.3/METHOD.md). [Dataset DOI](https://doi.org/10.5281/zenodo.25318870).

The study covers mainland Dubai and nearshore waters, excluding Hatta. It classifies a 30 m non-water Landsat pixel as green when its median NDVI over clear observations is above 0.20. The season runs May to October, extended to April to November in 1984, 1986 and 2003. There were no usable observations in 1985. The source harmonises sensors and carries previous classifications forward across rare observation gaps.

Rainfall, the dates of observations and mixed pixels can affect the result. Some seasonally green areas are desert shrubs. The maps cannot establish how many trees were planted, which land is publicly accessible, why a change occurred or whether it persisted. A two-year comparison alone does not establish a trend.

## Credit and reuse

Source: [Taza](https://taza.ae/), [dubai-from-space](https://taza.ae/open-data/dubai-from-space/). Taza Research adapted the tables into comparative maps, cell differences and threshold counts. Data, text and figures are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The code is [MIT](LICENSE).

Landsat imagery courtesy of the U.S. Geological Survey. Processed using Microsoft Planetary Computer. Study region from geoBoundaries ARE ADM1, [© OpenStreetMap contributors, ODbL 1.0](https://www.openstreetmap.org/copyright).
