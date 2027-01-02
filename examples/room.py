"""Which Dubai leases fit both a rent ceiling and a floor area? Python 3.9+, standard library."""
from pathlib import Path
import csv
import hashlib
import html
import io
import urllib.request

STUDY = "https://taza.ae/research/studies/dubai-rent-by-floor-area/"
SHA256 = "df9d3b69c0dee6f88cb69d3b72868930c5d806ff0306984f938f59039f9a89ac"
CREDIT = '© 2027 <a href="https://taza.ae/research/studies/dubai-rent-by-floor-area/">Taza Research (taza.ae)</a> · Dubai one-bedroom rents by floor area · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> for original text and artwork. Dubai Land Department, Ejari via Data Dubai. <a href="https://data.dubai/documents/20117/0/Open+Data+License+-+English+%284%29.pdf/b4116590-0abb-ee75-5d74-ca33eca79b64?version=1.0&amp;t=1762239598209&amp;download=true">Dubai Open Data Licence</a>. <a href="https://github.com/taza-ae/dubai-rent-by-floor-area/blob/main/SOURCES.md">Sources</a> · <a href="https://github.com/taza-ae/dubai-rent-by-floor-area/blob/main/LICENSE.md">Data terms</a>'


def load(path=None):
    """Optionally read an archived grid.csv when the notebook has no network."""
    if path:
        raw = Path(path).read_bytes()
    else:
        req = urllib.request.Request(STUDY + "data/grid.csv", headers={
            "User-Agent": "TazaResearchExample/1.0 (+https://taza.ae/research/)"})
        with urllib.request.urlopen(req, timeout=30) as response:
            raw = response.read(500_000)
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("Edition changed. Check the study and use the v1.0.0 table for this chart.")
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def chart(data, area_id="panel", minimum=70):
    """Compare the same area and floor area requirement across annual rent ceilings."""
    rows = {(int(r["cap_aed"]), r["quarter"]): r for r in data
            if r["area_id"] == str(area_id) and int(r["min_m2"]) == minimum}
    if len(rows) != 6:
        raise ValueError("Use a listed area_id and a floor area of 60, 70 or 80 m².")
    area = "49 matched areas" if area_id == "panel" else next(iter(rows.values()))["area"]
    title = f"One-bedroom leases of at least {minimum} m²"
    detail = f"Dubai · {area} · Share meeting both limits among eligible new leases"
    lines = []
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="568" viewBox="0 0 960 568" role="img" aria-labelledby="title desc">',
             f'<title id="title">{html.escape(title)}</title>',
             '<rect width="960" height="568" fill="white"/>',
             '<rect width="960" height="61" fill="#102b36"/>',
             '<svg x="15" y="4" width="53" height="53" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" fill="#102b36"/><g transform="translate(28.00 25.84) scale(0.72)"><g fill="none" stroke="#E4572E" stroke-width="19" stroke-linecap="round"><path d="M68 116C58 146 28 142 25 164C23 181 45 184 45 169"/><path d="M88 126C87 152 64 160 66 179C68 192 85 189 82 178"/><path d="M132 116C142 146 172 142 175 164C177 181 155 184 155 169"/><path d="M112 126C113 152 136 160 134 179C132 192 115 189 118 178"/></g><circle cx="100" cy="80" r="56" fill="#E4572E"/><path d="M45 60Q100 40 155 60L158 80Q100 61 42 80Z" fill="#FFFFFF"/><ellipse cx="79" cy="101" rx="12" ry="12.5" fill="#FFF3E6"/><ellipse cx="121" cy="101" rx="12" ry="12.5" fill="#FFF3E6"/><rect x="71" y="98" width="16" height="7" rx="3.5" fill="#102b36"/><rect x="113" y="98" width="16" height="7" rx="3.5" fill="#102b36"/><path d="M89 120Q100 128 111 120" fill="none" stroke="#102b36" stroke-width="4" stroke-linecap="round"/></g></svg>',
             '<g font-family="Arial, sans-serif" fill="#102b36">',
             '<text x="77" y="41" font-size="34" font-weight="700" fill="white">taza.<tspan fill="#ff663c">ae</tspan></text>',
             '<text x="228" y="38" font-size="19" fill="white">RESEARCH   /   DUBAI HOUSING</text>',
             f'<text x="32" y="110" font-size="31" font-weight="700">{html.escape(title)}</text>',
             f'<text x="32" y="144" font-size="18">{html.escape(detail)}</text>']
    for i, cap in enumerate([65_000, 75_000, 85_000]):
        y = 201 + i * 92
        parts.append(f'<text x="32" y="{y+14}" font-size="22" font-weight="700">AED {cap:,}</text>')
        for j, quarter in enumerate(["2025Q3", "2026Q3"]):
            row = rows[cap, quarter]
            label = "Q3 " + quarter[:4]
            share = row["share_pct"]
            value = f"{float(share):.1f}%" if share else "Withheld"
            lines.append(f"AED {cap:,}, {label}, {value}")
            h = y + 31 * j
            color = "#7495a4" if not j else "#00756d"
            parts.append(f'<text x="218" y="{h}" font-size="18">{label}</text>')
            if share:
                width = float(share) * 4.65
                parts.append(f'<rect x="320" y="{h-16}" width="465" height="17" rx="3" fill="#edf2f3"/>')
                parts.append(f'<rect x="320" y="{h-16}" width="{width:.2f}" height="17" rx="3" fill="{color}"/>')
            parts.append(f'<text x="922" y="{h}" text-anchor="end" font-size="19" font-weight="700">{value}</text>')
    alt = f"{title}. {detail}. " + ". ".join(lines) + ". Recorded contracts do not measure current availability."
    parts.insert(2, f'<desc id="desc">{html.escape(alt)}</desc>')
    parts += ['<text x="32" y="467" font-size="17">Each full track is 100%. Withheld values are unknown. The budgets overlap.</text>',
              '<text x="32" y="495" font-size="17">Contracts starting in July to September. These figures do not measure current listings.</text>',
              '<text x="32" y="526" font-size="16">Taza Research · Dubai Land Department, Ejari via Data Dubai · Dubai Open Data Licence</text>',
              f'<a href="{STUDY}"><text x="32" y="551" font-size="16" fill="#00635e">{STUDY} · Chart CC BY 4.0</text></a>',
              '</g></svg>']
    return "\n".join(parts), alt


def export(data, area_id="panel", minimum=70):
    svg, alt = chart(data, area_id, minimum)
    name = f"rent-{area_id}-{minimum}"
    Path(name + ".svg").write_text(svg, encoding="utf-8")
    Path(name + ".txt").write_text(alt + "\n\n" + STUDY + "\nTaza Research · Dubai Land Department via Data Dubai · Dubai Open Data Licence\nhttps://github.com/taza-ae/dubai-rent-by-floor-area/blob/main/LICENSE.md\n", encoding="utf-8")
    figure = (f'<figure><img src="{name}.svg" style="max-width:100%;height:auto" '
              f'alt="{html.escape(alt)}"><figcaption>{CREDIT}</figcaption></figure>')
    Path(name + ".html").write_text('<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Dubai rents</title>'
        + figure + '</html>', encoding="utf-8")
    return svg, figure


if __name__ == "__main__":
    export(load())
