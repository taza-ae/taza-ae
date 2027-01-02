"""Check output equivalence, markup, live service links and framing policy."""
import json,subprocess,concurrent.futures,os,re
from html.parser import HTMLParser
from pathlib import Path
from datetime import datetime,timezone
root = Path(__file__).resolve().parent
mount = root/'runtime/mount'
evidence = root/'evidence'
evidence.mkdir(exist_ok=True)
slugs = {'pressure':'dubai-rental-pressure-index','costs':'dubai-cost-of-living-index','yield':'dubai-net-yield-index','supply':'dubai-housing-supply-monitor','affordability':'dubai-affordability-index'}
urls = {'https://taza.ae/terms/#research-feeds','https://taza.ae/privacy/'}
class Tags(HTMLParser):
 def __init__(self):
  super().__init__()
  self.tags = []
 def handle_starttag(self,tag,attrs):
  self.tags.append((tag,dict(attrs)))
outputs = sorted(mount.glob('*-output-*.json'))
assert len(outputs)==4,outputs
raw = json.loads(outputs[0].read_text())
assert len(raw) == 45
for f in outputs:
 assert json.loads(f.read_text())==raw
for key, markup in raw.items():
 series,mode,credit = key.split('-')
 slug = slugs[series]
 parser = Tags()
 parser.feed(markup)
 anchors = [a['href'] for t,a in parser.tags if t=='a']
 media = [a for t,a in parser.tags if t in ('img','iframe')]
 refs = ['https://taza.ae/research/studies/'+slug+'/','https://creativecommons.org/licenses/by/4.0/','https://github.com/taza-ae/'+slug+'/blob/main/NOTICE.md']
 assert anchors == (refs if credit=='link' else [])
 assert all((ref in markup)==(credit!='none') for ref in refs)
 assert all(t in {'figure','figcaption','strong','br','small','a','img','iframe'} for t,a in parser.tags)
 assert bool(media)==(credit!='none' and mode!='summary')
 urls.update(anchors)
 if media:
  assert len(media)==1 and media[0]['referrerpolicy']=='no-referrer' and media[0]['loading']=='lazy'
  assert media[0]['src']=='https://taza.ae/research/desk/'+slug+'/'+('chart.png' if mode=='image' else 'embed.html')
  if mode=='frame':assert 'allow-scripts' not in media[0]['sandbox'] and media[0]['title']
  else:assert media[0]['alt']
  urls.add(media[0]['src'])
print('4 suites, 180 outputs, 45 identical variants each')
def get(url):
 cmd=['curl','--silent','--show-error','--fail','--location','--max-time','20','--retry','1','--dump-header','-','-o',os.devnull,'--write-out','%{http_code} %{content_type} %{url_effective}',url]
 c=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 ret=c.stdout.splitlines()[-1] if c.stdout else c.stderr[:90]
 policy=re.findall('^(?:x-frame-options|content-security-policy):.*$',c.stdout,flags=re.I|re.M)
 return dict(url=url,result=ret,policy=policy,ok=c.returncode==0 and ret.startswith('200 ') and (not url.endswith('embed.html') or not policy))
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 results=list(pool.map(get,sorted(urls)))
(evidence/'live.json').write_text(json.dumps(dict(utc=datetime.now(timezone.utc).isoformat(),requests=results),indent=2))
print(len(results),'URLs checked',sum(x['ok'] for x in results),'OK')
for r in results:
 if not r['ok']:print(r['url'],r['result'])
assert all(r['ok'] for r in results)
