"""Assemble a single-file planner from the published Taza data snapshot."""
from pathlib import Path
import hashlib, csv, datetime as dt, json, sys
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]).resolve()
def read(name):return (here/name).read_text(encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(name):
 p=src/'data'/(name+'.csv')
 assert sha(p)+'  data/'+p.name in (src/'SHA256SUMS').read_text().splitlines()
 return list(csv.DictReader(p.open(encoding='utf-8')))
windows=load('windows');days=load('days');sums=load('summary')
assert len(windows)==13 and len(sums)==26
assert sha(src/'data/windows.csv')=='b993d313d1e94aacddd5c90d237c8d9489fb6345fd434e85b198bfb69b30e969'
out=[]
for win in sorted(windows,key=lambda r:r['first_day']):
 key=win['id'];start=dt.date.fromisoformat(win['first_day']);end=dt.date.fromisoformat(win['return_date'])
 seq=[start+dt.timedelta(days=n) for n in range((end-start).days)]
 rows=[r for r in days if r['id']==key]
 assert [(r['date'],int(r['iso_weekday']))for r in rows]==[(d.isoformat(),d.isoweekday())for d in seq]
 for field,count in [('mon_fri',5),('mon_sat',6)]:
  line,=[r for r in sums if r['id']==key and r['pattern']==field]
  assert int(line['calendar_days'])==len(seq)
  assert int(line['scheduled_days'])==sum(d.isoweekday()<=count for d in seq)==sum(int(r[field])for r in rows)
 out.append([win[k]for k in ('id','break_label','cycle','first_day','return_date','basis','source')])
s=read('template.html').replace('__CHART__',read('chart.svg')).replace('__MARK__',read('mark.svg').strip()).replace('__JS__',read('planner.js')).replace('__DATA__',json.dumps(out,ensure_ascii=False))
assert '__' not in s and s.count('<script>')==1
(here/'family-calendar.html').write_text(s,encoding='utf-8')
print(len(windows),'windows',len(days),'dated rows',len(sums),'schedules. SHA256',sha(here/'family-calendar.html'))
