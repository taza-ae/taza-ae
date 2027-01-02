"""Munich paired changes. Python 3.9+, astral==3.2, Europe/Berlin tzdata."""
import argparse
import csv
import hashlib
import io
import statistics
import urllib.request
import zipfile
from datetime import date, timedelta, timezone
from decimal import Decimal
from pathlib import Path
from astral import Observer
from astral.sun import sunrise

DWD = 'https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/10_minutes/air_temperature/historical/'
ORIGINAL = 'https://raw.githubusercontent.com/taza-ae/munich-summer-nights/3ba0f56813703c21e464441ae980d09b84240900/public/'
SOURCES = {
    'nights.csv': '874aa6606d80b99f465fb99d19248b704d1431db4a5031d755faa9c13667f049',
    '10minutenwerte_TU_01262_20100101_20191231_hist.zip': '172d6ac63a1cf5634215c003fb14f3a486d9b156c4e7ecf67ef98b96ff8a6849',
    '10minutenwerte_TU_01262_20200101_20251231_hist.zip': '521ddfd66a7f5ac69bfefb8850dc50bb55e794c5a295f1324bd0d1570b969c32',
    '10minutenwerte_TU_03379_20100101_20191231_hist.zip': '02f055f41dfae50882f66f518d2ef24dc88fd7518d851f741117fbfce2cd3b51',
    '10minutenwerte_TU_03379_20200101_20251231_hist.zip': '8feb9616512e87f7d5250c0e519d732496f06a845934e274a0799ac47f9c71b2',
}
SITES = {'stadt': Observer(48.1632, 11.5429, 0), 'airport': Observer(48.3477, 11.8134, 0)}
CREDIT = 'Taza Research · taza.ae | Deutscher Wetterdienst (DWD) · 03379 and 01262 · CC BY 4.0'


def read(name, cache):
    path = cache / name if cache else None
    src = ORIGINAL if name == 'nights.csv' else DWD
    if path and path.exists():
        data = path.read_bytes()
    else:
        with urllib.request.urlopen(src + name, timeout=60) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != SOURCES[name]:
        raise ValueError('Changed input file: ' + name)
    return data


def tenths(value):
    scaled = Decimal(value) * 10
    assert scaled == int(scaled) and -9990 < scaled < 9990
    return int(scaled)


def matched(cache):
    rows = list(csv.DictReader(io.StringIO(read('nights.csv', cache).decode())))
    chosen = []
    assert len(rows) == 1012 and sum(int(r['complete']) for r in rows) == 1007
    for r in rows:
        take = False
        if r['complete'] == '1':
            a, b = (tenths(r[k+'_16_c']) for k in SITES)
            take = min(a, b) >= 250 and abs(a-b) <= 10
        assert take == (r['matched'] == '1')
        if take:
            chosen.append(r)
    assert len(chosen) == len({r['afternoon'] for r in chosen}) == 226
    return chosen


def targets(row):
    day = date.fromisoformat(row['morning'])
    assert day - timedelta(days=1) == date.fromisoformat(row['afternoon'])
    out = {}
    for site, location in SITES.items():
        sr = sunrise(location, day, 'Europe/Berlin')
        assert sr.utcoffset() == timedelta(hours=2)
        target = sr.astimezone(timezone.utc) - timedelta(hours=1)
        lo = target.replace(minute=target.minute//10*10, second=0, microsecond=0)
        hi = lo + timedelta(minutes=10)
        weight = (target - lo).total_seconds()/600
        near = lo if weight < 0.5 else hi
        out[site] = (sr, target, lo, hi, weight, near)
    return out


def key(timestamp):
    return timestamp.strftime('%Y%m%d%H%M')


def dwd(cache, timings):
    wanted = set()
    for row in timings:
        for sr, target, lo, hi, weight, near in row.values():
            wanted.update(key(t) for t in (lo,hi,near-timedelta(hours=4)))
            wanted.update(key(target.replace(hour=h,minute=0,second=0,microsecond=0)+timedelta(minutes=m)) for h in (0,4) for m in (-10,0))
    records = {'03379': {}, '01262': {}}
    for name in SOURCES:
        if not name.endswith('.zip'):
            continue
        site = name.split('_')[2]
        with zipfile.ZipFile(io.BytesIO(read(name, cache))) as archive:
            product, = [s for s in archive.namelist() if s.startswith('produkt_zehn_min_tu_')]
            with archive.open(product) as stream:
                assert [s.strip() for s in next(stream).split(b';')][:5] == [b'STATIONS_ID', b'MESS_DATUM', b'QN', b'PP_10', b'TT_10']
                for line in stream:
                    stamp = line.split(b';',2)[1].strip().decode()
                    if stamp in wanted:
                        fields = line.decode().split(';')
                        assert int(fields[0]) == int(site) and stamp not in records[site]
                        records[site][stamp] = (tenths(fields[4].strip()),int(fields[2]))
        print('Checked',name)
    for site in records:
        assert records[site].keys() == wanted
        print(site,len(wanted),'observations, QN',sorted({q for t,q in records[site].values()}))
    return records


def combine(chosen, timings, obs):
    details = []
    for row, timing in zip(chosen,timings):
        sr, target, lo, hi, weight, nearest = timing['stadt']
        alt = timing['airport'][-1]
        def temp(station,t):
            return obs[station][key(t)][0]
        def gap(t):
            return temp('03379',t)-temp('01262',t)
        def clock(h):
            return tenths(row[f'stadt_{h:02}_c'])-tenths(row[f'airport_{h:02}_c'])
        def local(t):
            return t.astimezone(sr.tzinfo).isoformat(timespec='microseconds')
        start = target.replace(hour=0,minute=0,second=0,microsecond=0)
        end = start+timedelta(hours=4)
        # Check both thermometer values, not just their difference.
        for station, prefix in [('03379','stadt'),('01262','airport')]:
            for timestamp,h in [(start,2),(end,6)]:
                assert temp(station,timestamp-timedelta(minutes=10)) == tenths(row[f'{prefix}_{h:02}_c'])
        a,b,c = clock(2), clock(6), gap(nearest)
        t2,t6 = gap(start), gap(end)
        early = gap(nearest-timedelta(hours=4))
        est = gap(lo)*(1-weight) + gap(hi)*weight
        details.append(dict(
            afternoon=row['afternoon'],morning=row['morning'],month=row['afternoon'][5:7],
            stadt_sunrise_local=local(sr),nearest_local=local(nearest),error_seconds=round((nearest-target).total_seconds(),3),
            airport_sunrise_local=local(timing['airport'][0]),airport_nearest_local=local(alt),
            stadt_nearest_c=temp('03379',nearest)/10,airport_nearest_c=temp('01262',nearest)/10,
            gap_02_c=a/10,gap_06_c=b/10,gap_02_10min_c=t2/10,gap_06_10min_c=t6/10,gap_sun_c=c/10,gap_sun_4h_earlier_c=early/10,
            gap_lower_bracket_c=gap(lo)/10,gap_upper_bracket_c=gap(hi)/10,
            upper_weight=round(weight,9),gap_airport_anchor_c=gap(alt)/10,
            paired_02_06_c=(a-b)/10,paired_02_sun_clock_c=(t2-c)/10,paired_02_06_10min_c=(t2-t6)/10,
            paired_02_sun_c=(a-c)/10,
            paired_02_sun_linear_c=round((a-est)/10,8),
            paired_02_sun_airport_c=(a-gap(alt))/10,
            paired_sun_4h_c=(early-c)/10,paired_sun_06_c=(c-b)/10,source=CREDIT))
    return details


def summarize(rows):
    results=[]
    for month in ('06','07','08','all'):
        group = [row for row in rows if month=='all' or row['month']==month]
        for field in ('gap_02_c','gap_06_c','gap_sun_c','paired_02_06_c','paired_02_sun_c',
                      'gap_02_10min_c','gap_06_10min_c','paired_02_06_10min_c','paired_02_sun_clock_c',
                      'paired_02_sun_linear_c','paired_02_sun_airport_c','paired_sun_4h_c','paired_sun_06_c'):
            vals = [r[field] for r in group]
            q1,med,q3 = statistics.quantiles(vals,n=4,method='inclusive')
            results.append(dict(month=month,metric=field,n=len(vals),q1_c=round(q1,6),median_c=round(med,6),
                                q3_c=round(q3,6),iqr_width_c=round(q3-q1,6),source=CREDIT))
    return results


def write(path, rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description='Read published Taza and DWD files and reproduce paired comparisons.')
    p.add_argument('--input',type=Path,help='Optional local folder containing the five original files')
    p.add_argument('--out',type=Path,required=True)
    args = p.parse_args()
    chosen = matched(args.input)
    timings = [targets(r) for r in chosen]
    details = combine(chosen,timings,dwd(args.input,timings))
    print("All 904 hourly station temperatures at the two nominal hours agree with the 10-minute series at the preceding timestamp.")
    args.out.mkdir(exist_ok=True,parents=True)
    write(args.out/'paired-nights.csv',details)
    write(args.out/'paired-summary.csv',summarize(details))
