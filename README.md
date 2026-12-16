<p align="center">
  <a href="https://taza.ae/"><img src="img/header.png" alt="Taza: open data and maps of Dubai. Homes, metro, coast and population, ready to load, free to use with credit." width="100%"></a>
</p>

[Taza](https://taza.ae/) is a Dubai company that makes a free map of Dubai homes and publishes open data and tools
about the city. The map reads the sales and rental contracts registered with the Dubai Land Department and shows,
building by building, what homes sold for, what they rent for and what they yield. What we build and clean on the way,
we publish here.

**[Open the map](https://taza.ae/)** · [How we count](https://taza.ae/research/) · [Areas and buildings](https://taza.ae/dubai/) · [Study: net rental yields](https://taza.ae/research/dubai-net-yields-2026/) · [Hugging Face](https://huggingface.co/taza-ae) · [Kaggle](https://www.kaggle.com/tazaae)

<table>
  <tr>
    <td width="33%" valign="top"><a href="https://github.com/taza-ae/dubai-coastline"><img src="https://github.com/taza-ae/dubai-coastline/raw/main/img/palm-jumeirah.gif" alt="Palm Jumeirah appearing from the sea year by year" width="100%"></a><br><sub><a href="https://github.com/taza-ae/dubai-coastline">The shoreline, year by year</a></sub></td>
    <td width="33%" valign="top"><a href="https://github.com/taza-ae/dubai-metro"><img src="https://github.com/taza-ae/dubai-metro/raw/main/img/network-2009-2029.gif" alt="The Dubai Metro and Tram network growing station by station" width="100%"></a><br><sub><a href="https://github.com/taza-ae/dubai-metro">The metro as it opened</a></sub></td>
    <td width="33%" valign="top"><a href="https://github.com/taza-ae/dubai-growth"><img src="https://github.com/taza-ae/dubai-growth/raw/main/img/growth.webp" alt="Animated dot map: communities of Dubai growing year by year" width="100%"></a><br><sub><a href="https://github.com/taza-ae/dubai-growth">Where the city grew</a></sub></td>
  </tr>
</table>

## Open data and tools

### Homes and money

- **[dubai-net-rental-yields](https://github.com/taza-ae/dubai-net-rental-yields)**: rental yield of apartments by area, before and after the building service charge
- **[dubai-home-running-costs](https://github.com/taza-ae/dubai-home-running-costs)**: DEWA tariffs, the housing and sewerage fees, Salik and parking as data, with Python and JavaScript libraries
- **[uae-fuel-prices](https://github.com/taza-ae/uae-fuel-prices)**: petrol and diesel prices for every month since August 2015, each with its source

### The city on a map

- **[dubai-coastline](https://github.com/taza-ae/dubai-coastline)**: the shoreline year by year since 1984 and the land each island added
- **[dubai-metro](https://github.com/taza-ae/dubai-metro)**: lines and stations as GeoJSON, every station name with its dates, monthly trips per station
- **[dubai-growth](https://github.com/taza-ae/dubai-growth)**: residents and building permits of every community, year by year

### Names, codes and registers

- **[dubai-area-names](https://github.com/taza-ae/dubai-area-names)**: the official spellings of each area in English and Arabic, sent to one id
- **[dubai-property-codes](https://github.com/taza-ae/dubai-property-codes)**: the code lists of the Dubai Land Department files in English and Arabic, with a schema for each file
- **[dubai-open-property-data](https://github.com/taza-ae/dubai-open-property-data)**: where the official registers are, what their columns mean and what to watch for
- **[dubai-open-data-catalog](https://github.com/taza-ae/dubai-open-data-catalog)**: the datasets of the Dubai Data portal: who publishes them, what is in them, where they moved

### Rules and words

- **[dubai-property-rules](https://github.com/taza-ae/dubai-property-rules)**: purchase fees, mortgage caps, rent increases, Ejari and the Golden Visa as data, each with its official source
- **[dubai-property-law-timeline](https://github.com/taza-ae/dubai-property-law-timeline)**: property laws, decrees and resolutions since 2006, with what each one changed
- **[dubai-property-glossary](https://github.com/taza-ae/dubai-property-glossary)**: property and tenancy terms in English and Arabic, as the laws write them
- **[dubai-property-qa](https://github.com/taza-ae/dubai-property-qa)**: a question set that tests how well language models know Dubai property rules

### Tools

- **[makani](https://github.com/taza-ae/makani)**: Dubai Makani numbers to coordinates and back, offline, for JavaScript and Python

Every table comes with its source, its method and its licence. Wrong figures get corrected: open an issue in the repository.

## Where to load them from

```python
from datasets import load_dataset
areas = load_dataset("taza-ae/dubai-net-rental-yields", "areas", split="train")
```

```sh
npm install makani      # or: pip install makani
```

The data sets are also on [Hugging Face](https://huggingface.co/taza-ae) and [Kaggle](https://www.kaggle.com/tazaae);
the Makani converter is on [npm](https://www.npmjs.com/package/makani) and [PyPI](https://pypi.org/project/makani/),
with a [demo in the browser](https://taza-ae.github.io/makani/).

## The study on net yields

Most yield figures quoted for Dubai are gross: a year's rent divided by the price. An owner also pays the building's
service charge every year, and that charge differs a lot from one building to the next. The study measures what is left
after it, building by building, from three open registers of the Dubai Land Department: registered sales, registered
rental contracts and the service-charge register.

"After the service charge" deducts that charge only; vacancy, fees and repairs are not deducted. The current figures,
their period and their sources are on the [study page](https://taza.ae/research/dubai-net-yields-2026/) and in the
[tables](https://github.com/taza-ae/dubai-net-rental-yields); the rules are in the
[method](https://github.com/taza-ae/dubai-net-rental-yields/blob/main/METHOD.md).

## How the figures on the map are made

- **Registered deals only.** Prices come from sales registered with the Dubai Land Department, rents from registered tenancy contracts. Asking prices are not used.
- **Median, not average.** The middle deal, so one unusual home does not move the figure.
- **Like with like.** A studio is compared with studios, in the same building or area, over the same 12 months.
- **Too few deals, no figure.** A price stands on five or more sales and a rent on five or more contracts; below the thresholds a figure is not shown, or is marked as thin.
- **Nothing is paid for.** No developer, agent or owner can change a figure, a verdict or the order of a list.

The main rules, with their thresholds, are on [How we count](https://taza.ae/research/).

## What is open and what is not

- **Open here:** area and city tables, shapes, code lists and libraries, free to reuse with credit. Each repository names its licence: CC BY 4.0 or the Dubai Open Data Licence for data, MIT for code.
- **On the site:** the figures of each building, free to read on its page on [taza.ae](https://taza.ae/).
  The site is made for people; collecting it by script is not allowed by its [terms](https://taza.ae/terms/).
- **The records themselves:** published by the Dubai Land Department on the [Dubai Data portal](https://data.dubai/). Take them from the publisher.

## How to credit

> Source: Taza (https://taza.ae), name of the dataset

Articles, apps and AI products: please show this line with the link. Where a table is built on official records, its
README also names the publisher of the records.

## Corrections and contact

Found a figure that looks wrong? On the map, tell us the building and the figure at **info@taza.ae**: we check it against the register and correct it. In a dataset, open an issue in its repository.

<sub>The Dubai Land Department has not reviewed or endorsed these figures. They are information from public records, not investment, legal or tax advice and not a valuation.</sub>
