// Taza Research · https://taza.ae/research/
const definitions = {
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
};
const root = "https://taza.ae/research/";
export const feed = root + "press/sources/indices.json";
export const topics = Object.freeze(Object.keys(definitions));
const months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
const esc = text => String(text).replace(/[&<>"']/g, ch => "&#" + ch.charCodeAt(0) + ";");
const prose = s => esc(s).replace(/[\[\]\\`*_]/g, ch => "&#" + ch.charCodeAt(0) + ";");
const fmt = (n, d) => n.toLocaleString("en-US", {minimumFractionDigits:d, maximumFractionDigits:d});
const label = m => months[Number(m.slice(5)) - 1] + " " + m.slice(0,4);
function check(ok, why) {
  if (!ok) throw new Error("Taza Research: " + why);
}
function select(topic) {
  check(topics.includes(topic), "unknown topic");
  return definitions[topic];
}
function link(url, text) {
  return '<a style="color:inherit;text-decoration:underline" href="' + esc(url) + '">' + esc(text) + '</a>';
}
function figure(s, d, provider) {
  const a = s.points, values = a.map(p => p.value);
  const lo = Math.min(...values), hi = Math.max(...values);
  const y = v => hi === lo ? 49 : 89 - 80 * (v - lo) / (hi - lo);
  const line = values.map((v,i) => (6 + 468*i/(values.length-1)).toFixed(2) + "," + y(v).toFixed(2)).join(" ");
  const zero = lo < 0 && hi > 0 ? '<path d="M6 ' + y(0) + 'h468" stroke="#9aaeb3" stroke-dasharray="4 4"/>' : "";
  const rows = a.map(p => '<tr><th scope="row">' + p.month + '</th><td>' + fmt(p.value,d.decimals) + '</td></tr>').join("");
  const range = "Range " + fmt(lo,d.decimals) + " to " + fmt(hi,d.decimals) + " " + d.unit;
  return [
    '<figure lang="en" style="box-sizing:border-box;max-width:42rem;margin:1em auto;padding:1.15em;border:1px solid #c8d6dc;border-radius:12px;background:#fff;color:#102d38;font:1rem/1.5 system-ui,sans-serif;overflow-wrap:anywhere">',
    '<strong>' + d.title + '</strong>',
    '<div style="color:#066964"><b style="font-size:1.7em">' + fmt(s.latest.value,d.decimals) + '</b> ' + d.unit + ' · ' + label(s.latest.month) + '</div>',
    d.definition,
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 98" role="img" aria-label="Monthly trend. ' + range + '. Values in the table below." style="display:block;width:100%;margin-top:.6em">',
    zero + '<polyline fill="none" stroke="#087b75" stroke-width="3" stroke-linejoin="round" points="' + line + '"/>',
    '<circle cx="474" cy="' + y(s.latest.value) + '" r="5" fill="#d74b22"/></svg>',
    '<div style="display:flex;justify-content:space-between;font-size:.85em"><span>' + label(a[0].month) + '</span><span>' + label(s.latest.month) + '</span></div>',
    '<details><summary style="cursor:pointer;padding:.4em 0">Monthly values · ' + range + '</summary><table style="width:100%;text-align:left"><thead><tr><th>Month</th><th>' + d.unit + '</th></tr></thead><tbody>' + rows + '</tbody></table></details>',
    '<figcaption style="font-size:.875em;padding-top:.75em;border-top:1px solid #d5e2e3">' + esc(s.limitations) + '<br>',
    link(s.source, "Taza Research (taza.ae)") + ' · ' + link(s.doi, 'Edition ' + s.edition) + ' · ' + link("https://creativecommons.org/licenses/by/4.0/", "CC BY 4.0") + '<br>',
    esc(provider) + ' ' + link(s.notice,"Data terms") + ' · ' + link(s.csv,"CSV") + '</figcaption></figure>'
  ].join("\n");
}
export function fromData(topic, catalog, records) {
  const d = select(topic), {slug} = d;
  const found = catalog.items.filter(item => item?._taza?.id === slug);
  check(found.length === 1, "missing or duplicate feed entry");
  const {url:source, _taza:m} = found[0];
  const {edition, doi, credit, csv, terms:notice, limitations} = m;
  check(source === root + "studies/" + slug + "/" && csv === root + "desk/" + slug + "/data.csv" &&
    notice === "https://github.com/taza-ae/" + slug + "/blob/main/NOTICE.md" &&
    m.json === root + "desk/" + slug + "/records.json", "unexpected source URL");
  check(typeof doi === "string" && /^https:\/\/doi\.org\/10\.5281\/zenodo\.\d+$/.test(doi) &&
    found[0].id === doi && typeof edition === "string" && /^\d+\.\d+\.\d+$/.test(edition), "release metadata");
  check(typeof credit === "string" && credit.includes(source) && credit.includes(doi) &&
    typeof limitations === "string" && limitations.trim() && typeof m.coverage === "string", "incomplete credit");
  const provider = credit.split("Data · ")[1]?.split("\n")[0];
  check(provider?.trim(), "missing data provider");
  check(Array.isArray(records) && records.length >= 2 && records.length <= 2400, "record count");
  let last;
  const points = Object.freeze(Array.from(records, row => {
    const month = row.month, value = row[d.field];
    check(typeof month === "string" && /^\d{4}-(0[1-9]|1[0-2])$/.test(month) &&
      Number.isFinite(value) && Math.abs(value) < 1e12, "invalid observation");
    const ordinal = Number(month.slice(0,4))*12 + Number(month.slice(5));
    check(last === undefined || ordinal === last+1, "expected contiguous months");
    last = ordinal;
    return Object.freeze({month,value});
  }));
  const latest = points[points.length-1];
  const span = m.coverage.split(" · ")[0].split(/ to | – /);
  const matches = (part, month) => part === month || part.replace(/^(\w{3})\w* /, "$1 ") === label(month);
  check(span.length === 2 && matches(span[0], points[0].month) && matches(span[1], latest.month),
    "release and table months differ");
  const series = {topic,title:d.title,unit:d.unit,definition:d.definition,source,doi,
    edition,credit,csv,notice,limitations,points,latest,
    html: () => figure(series,d,provider),
    markdown: () => "**" + d.title + "** · " + label(latest.month) + " · " + fmt(latest.value,d.decimals) + " " + d.unit +
      ". " + d.definition + " " + prose(limitations) + "\n\n[Taza Research (taza.ae)](" + source +
      ") · [Edition " + edition + "](" + doi + ") · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). " +
      prose(provider) + " [Data terms](" + notice + ")."
  };
  return Object.freeze(series);
}
export async function load(topic, {signal = AbortSignal.timeout(15000)} = {}) {
  const d = select(topic);
  const get = async url => {
    const r = await fetch(url, {credentials:"omit", referrerPolicy:"no-referrer", redirect:"error", signal});
    check(r.ok, "HTTP " + r.status);
    return r.json();
  };
  const [catalog, records] = await Promise.all([get(feed), get(root + "desk/" + d.slug + "/records.json")]);
  return fromData(topic,catalog,records);
}
