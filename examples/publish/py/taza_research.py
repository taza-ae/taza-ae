"""Dubai housing data and self-contained figures. https://taza.ae/research/"""
import html
import json
import math
import re
import urllib.request
from dataclasses import dataclass

_DEFS = {
  "pressure": {
    "slug": "dubai-rental-pressure-index",
    "title": "Dubai rental pressure",
    "field": "pressure_pp",
    "unit": "percentage points",
    "decimals": 2,
    "definition": "Renewal growth minus new lease growth over three months."
  },
  "pay": {
    "slug": "dubai-affordability-index",
    "title": "Monthly pay for a Dubai one-bedroom flat",
    "field": "pay_30_aed_month",
    "unit": "AED per month",
    "decimals": 0,
    "definition": "Income needed for a modelled new lease at 30% of monthly pay."
  },
  "cost": {
    "slug": "dubai-cost-of-living-index",
    "title": "Dubai renter cost of living",
    "field": "flat_new",
    "unit": "index points",
    "decimals": 2,
    "definition": "Basket with a new flat lease. January 2025 = 100."
  },
  "supply": {
    "slug": "dubai-housing-supply-monitor",
    "title": "Dubai project units",
    "field": "project_units",
    "unit": "units",
    "decimals": 0,
    "definition": "Declared units in projects with completion dates in the trailing three months."
  },
  "yield": {
    "slug": "dubai-net-yield-index",
    "title": "Dubai apartment yield after service charges",
    "field": "net_yield_pct",
    "unit": "%",
    "decimals": 2,
    "definition": "Annualised model for new leases after a fixed service charge."
  }
}
TOPICS = tuple(_DEFS)
_ROOT = "https://taza.ae/research/"
FEED = _ROOT + "press/sources/indices.json"
_MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def _label(m):
    return _MONTHS[int(m[5:])-1] + " " + m[:4]


def _check(ok, why):
    if not ok:
        raise ValueError("Taza Research: " + why)


def _prose(text):
    return re.sub(r"[\[\]\\`*_]", lambda c: f"&#{ord(c.group())};", html.escape(text))


def _a(url, text):
    return f'<a style="color:inherit;text-decoration:underline" href="{html.escape(url)}">{html.escape(text)}</a>'


@dataclass(frozen=True)
class Series:
    """A fixed edition. All points have the same unit."""
    topic: str
    title: str
    unit: str
    definition: str
    source: str
    doi: str
    edition: str
    credit: str
    csv: str
    notice: str
    limitations: str
    provider: str
    points: tuple

    @property
    def latest(self):
        return self.points[-1]

    def _fmt(self, v):
        return format(v, f",.{_DEFS[self.topic]['decimals']}f")

    def markdown(self):
        m, v = self.latest
        return (f"**{self.title}** · {_label(m)} · {self._fmt(v)} {self.unit}. "
                f"{self.definition} {_prose(self.limitations)}\n\n"
                f"[Taza Research (taza.ae)]({self.source}) · [Edition {self.edition}]({self.doi}) · "
                f"[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). "
                f"{_prose(self.provider)} [Data terms]({self.notice}).")

    def html(self):
        """A standalone HTML figure for a notebook, report or CMS."""
        vals = [v for _, v in self.points]
        lo, hi = min(vals), max(vals)

        def y(v):
            return 49 if lo == hi else 89 - 80 * (v - lo) / (hi - lo)

        line = " ".join(f"{6 + 468*i/(len(vals)-1):.2f},{y(v):.2f}" for i, v in enumerate(vals))
        zero = f'<path d="M6 {y(0)}h468" stroke="#9aaeb3" stroke-dasharray="4 4"/>' if lo < 0 < hi else ""
        rows = "".join(f'<tr><th scope="row">{m}</th><td>{self._fmt(v)}</td></tr>' for m, v in self.points)
        span = f"Range {self._fmt(lo)} to {self._fmt(hi)} {self.unit}"
        m, v = self.latest
        unit, title = html.escape(self.unit), html.escape(self.title)
        return f"""<figure lang="en" style="box-sizing:border-box;max-width:42rem;margin:1em auto;padding:1.15em;border:1px solid #c8d6dc;border-radius:12px;background:#fff;color:#102d38;font:1rem/1.5 system-ui,sans-serif;overflow-wrap:anywhere">
<strong>{title}</strong>
<div style="color:#066964"><b style="font-size:1.7em">{self._fmt(v)}</b> {unit} · {_label(m)}</div>
{html.escape(self.definition)}
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 98" role="img" aria-label="Monthly trend. {html.escape(span)}. Values in the table below." style="display:block;width:100%;margin-top:.6em">
{zero}<polyline fill="none" stroke="#087b75" stroke-width="3" stroke-linejoin="round" points="{line}"/>
<circle cx="474" cy="{y(v)}" r="5" fill="#d74b22"/></svg>
<div style="display:flex;justify-content:space-between;font-size:.85em"><span>{_label(self.points[0][0])}</span><span>{_label(m)}</span></div>
<details><summary style="cursor:pointer;padding:.4em 0">Monthly values · {html.escape(span)}</summary><table style="width:100%;text-align:left"><thead><tr><th>Month</th><th>{unit}</th></tr></thead><tbody>{rows}</tbody></table></details>
<figcaption style="font-size:.875em;padding-top:.75em;border-top:1px solid #d5e2e3">{html.escape(self.limitations)}<br>
{_a(self.source, 'Taza Research (taza.ae)')} · {_a(self.doi, 'Edition ' + self.edition)} · {_a('https://creativecommons.org/licenses/by/4.0/', 'CC BY 4.0')}<br>
{html.escape(self.provider)} {_a(self.notice, 'Data terms')} · {_a(self.csv, 'CSV')}</figcaption></figure>"""

    def _repr_html_(self):
        return self.html()


def from_data(topic, catalog, records):
    """Read already downloaded JSON objects. No network calls."""
    _check(topic in TOPICS, "unknown topic")
    d = _DEFS[topic]
    slug = d["slug"]
    found = [item for item in catalog["items"] if item.get("_taza", {}).get("id") == slug]
    _check(len(found) == 1, "missing or duplicate feed entry")
    meta, src = found[0]["_taza"], found[0]["url"]
    desk = _ROOT + "desk/" + slug + "/"
    _check(src == _ROOT + "studies/" + slug + "/" and meta["csv"] == desk + "data.csv"
           and meta["json"] == desk + "records.json"
           and meta["terms"] == "https://github.com/taza-ae/" + slug + "/blob/main/NOTICE.md", "unexpected source URL")
    doi, edition, credit = meta["doi"], meta["edition"], meta["credit"]
    _check(re.fullmatch(r"https://doi\.org/10\.5281/zenodo\.[0-9]+", doi) and found[0]["id"] == doi
           and re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", edition), "release metadata")
    _check(src in credit and doi in credit and meta["limitations"].strip(), "incomplete credit")
    provider = credit.partition("Data · ")[2].partition("\n")[0]
    _check(provider.strip(), "missing data provider")
    _check(isinstance(records, list) and 2 <= len(records) <= 2400, "record count")
    points, prev = [], None
    for row in records:
        m, v = row["month"], row[d["field"]]
        _check(re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", m) and type(v) in (int, float)
               and abs(v) < 1e12 and math.isfinite(v), "invalid observation")
        month = int(m[:4])*12 + int(m[5:])
        _check(prev is None or month == prev + 1, "expected contiguous months")
        points.append((m, v))
        prev = month
    span = re.split(" to | – ", meta["coverage"].split(" · ")[0])
    bounds = (points[0][0], points[-1][0])
    _check(len(span) == 2 and all(
        re.sub(r"^(\w{3})\w* ", r"\1 ", part) in (month, _label(month))
        for part, month in zip(span, bounds)
    ), "release and table months differ")
    return Series(topic, d["title"], d["unit"], d["definition"], src, doi, edition, credit,
                  meta["csv"], meta["terms"], meta["limitations"], provider, tuple(points))


class _Direct(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def load(topic, *, timeout=15):
    """Fetch the public release catalogue and one data series from taza.ae."""
    _check(topic in TOPICS, "unknown topic")
    opener = urllib.request.build_opener(_Direct())
    opener.addheaders = [("User-Agent", "Taza-Research-Python/1.0.1 (+https://taza.ae/research/)"), ("Accept", "application/json")]

    def get(url):
        with opener.open(url, timeout=timeout) as response:
            raw = response.read(2000001)
            _check(len(raw) <= 2000000, "unexpected file size")
            return json.loads(raw)

    return from_data(topic, get(FEED), get(_ROOT + "desk/" + _DEFS[topic]["slug"] + "/records.json"))
