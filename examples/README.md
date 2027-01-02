# Publish a Dubai rent chart

[Explore the study](https://taza.ae/research/studies/dubai-rent-by-floor-area/) · [Try the notebook](dubai-rent.ipynb) · [Get the full chart kit](https://taza.ae/research/press/republish/#dubai-rent-by-floor-area)

How often did a new lease meet both the rent and size limits? At AED 75,000 and 70 m², the share rose from 31.2% to 34.7% of eligible one-bedroom leases across 49 matched areas. The comparison uses contracts starting in July to September 2025 and the same months in 2026.

![Three annual rent ceilings and the shares of new leases meeting a 70 m² minimum in two quarters](rent-panel-70.svg)

## Reproduce the graphic

Run `python3 room.py` in a writable directory using Python 3.9 or newer. The script downloads one [aggregate table](https://taza.ae/research/studies/dubai-rent-by-floor-area/data/grid.csv), checks the pinned edition and writes an SVG, an accessible HTML figure and a text description. Rerunning replaces matching outputs. Keep the SVG beside the HTML file. The HTML includes source and licence links.

```python
from room import load, export

data = load()  # Or load("grid.csv") for an offline copy of edition 1.0.0.
print(sorted({(row["area"], row["area_id"]) for row in data}))
svg, figure = export(data, area_id="231", minimum=60)  # Al Mamzer
```

Choose 60, 70 or 80 m². Each row uses all eligible new contracts in the selected area and quarter as its denominator. The three rent ceilings overlap. A withheld share is unknown. Never use it as zero or try to reconstruct a suppressed count. The pooled panel is already in the file. These are recorded contracts, not current listings.

## Another kind of reuse

The [rental pressure tracker](rent-tracker.md) is a standalone web page comparing changes in new leases and renewals. The [publisher guide](https://taza.ae/research/press/sources/) has 40 tables with linked credits. In [stories.json](https://taza.ae/research/press/republish/stories.json), concatenate the `stories` and `field_studies` arrays for the full chart collection. Read the study URL from `article_url`. Keep `limitations` with the findings. An SVG or iframe is optional. Cache responses and follow the [access rules](https://taza.ae/terms/#research-feeds).

## Sources and reuse

[© 2027 Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-rent-by-floor-area/). Original graphics and text under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Indicate edits. Example code under [MIT](LICENSE). Branding and trademarks remain with their owners.

Dubai Land Department, [Rent Contracts via Data Dubai](https://data.dubai/en/l/468586). The Dubai Open Data Licence applies to data and adaptations. Keep the [provider credits and modifications](https://github.com/taza-ae/dubai-rent-by-floor-area/blob/main/SOURCES.md) and [data terms](https://github.com/taza-ae/dubai-rent-by-floor-area/blob/main/LICENSE.md) with any copy. [Method](https://github.com/taza-ae/dubai-rent-by-floor-area/blob/main/METHOD.md) · [Edition 1.0.0](https://doi.org/10.5281/zenodo.25896081). The rental pressure tracker uses a separate series and includes its own provider notice.

## More tools for publishers

- [Build a chart in Python, JavaScript or WordPress](https://github.com/taza-ae/taza-ae/tree/main/examples/publish) · [Compare two satellite maps](https://taza.ae/research/press/republish/compare-earth.html) · [Plan school holidays](https://taza.ae/research/press/republish/family-calendar.html)
- [Edit five Dubai charts](charts/) with public previews, CSV files, source credits and a JSON directory.
- [Compare 42 coastal outlines](orbit/) and export a map for a chosen year.
- [Calculate the cost of moving](move/) with an offline calculator for Dubai tenants.
- [Embed five monthly indicators](embed/) or adapt a CodePen starter.

The MIT licence covers the example code. Each study identifies its sources and the terms for its data and editorial graphics.

## Weather methods

[Munich at night](munich-paired/) · Compare 226 matched nights at fixed clock times and one hour before sunrise using DWD station data.
