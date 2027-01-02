"""Offline Chromium acceptance tests. Playwright is used for tests only."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from datetime import date,timedelta
import hashlib,csv,io,re,sys
here=Path(__file__).resolve().parent
v=here/'verify';v.mkdir(exist_ok=True)
f=here/'family-calendar.html'
url=f.as_uri()
public='https://taza.ae/research/press/republish/family-calendar.html'
src=Path(sys.argv[1]).resolve()
raw=f.read_text()
assert '<script src' not in raw and not re.search(r'\b(localStorage|sessionStorage|fetch|XMLHttpRequest|sendBeacon|innerHTML|document.cookie)\b',raw)
windows=list(csv.DictReader((src/'data/windows.csv').open()))
summary=list(csv.DictReader((src/'data/summary.csv').open()))
errors=[];requests=[]
with sync_playwright() as p:
 b=p.chromium.launch(headless=True)
 print('Chromium',b.version,'SHA256',hashlib.sha256(f.read_bytes()).hexdigest())
 def setup(width,zone='Asia/Dubai',embed=False):
  page=b.new_page(viewport={'width':width,'height':870},timezone_id=zone,locale='en-GB',accept_downloads=True)
  page.set_default_timeout(2500)
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('request',lambda r:requests.append(r.url) if not r.url.startswith(('file:','blob:','data:')) else None)
  page.route('https://**/*',lambda r:r.abort())
  page.add_init_script("Object.defineProperty(navigator,'clipboard',{value:undefined})")
  page.goto(url+('#embed' if embed else ''))
  assert page.locator('#app').is_visible()
  assert page.locator('link[rel=canonical]').get_attribute('href')==public
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert page.evaluate('Array.from(document.querySelectorAll("input,select,textarea")).every(x=>x.labels.length>0)')
  assert page.evaluate('Array.from(document.querySelectorAll("[id]")).length===new Set(Array.from(document.querySelectorAll("[id]"),x=>x.id)).size')
  return page
 page=setup(1280)
 def get(id):return page.locator('#'+id)
 def check(paid,gap,total):
  pair=(get('paid').inner_text(),get('lost').inner_text(),get('total').inner_text())
  assert pair==(str(paid),str(gap),str(total)),pair
 def day(s):return page.locator('[data-day="'+s+'"]')
 def hit(id):get(id).click()
 def tap(w,i):get(w).locator('button').nth(i).click()
 def cash(n):return f'{n:,}'
 check(35,0,'5,250')
 assert 'AED 750' in get('fit').inner_text()
 assert 'Both off 5' in get('detail').inner_text()
 page.screenshot(path=v/'desktop.png',full_page=True)
 hit('apart');check(30,0,'4,500')
 assert 'Both off 0' in get('detail').inner_text()
 hit('clear');check(40,0,'6,000')
 tap('b',4);tap('b',6);check(32,0,'4,800')
 assert day('2027-07-09').is_disabled()
 get('people').select_option('1')
 assert get('bf').is_hidden() and get('mark-b').is_hidden()
 check(40,0,'6,000')
 tap('a',5);check(40,9,'6,000')
 assert 'Sat 3 Jul 2027' in get('gapdays').text_content()
 hit('mark-care');day('2027-07-03').click();check(40,8,'6,000')
 tap('c',5);check(48,0,'7,200')
 hit('mark-closed');day('2027-07-05').click();check(47,1,'7,050')
 hit('mark-a');day('2027-07-05').click();check(47,0,'7,050')
 day('2027-07-05').press('Space');check(47,1,'7,050')
 hit('mark-closed');day('2027-07-05').click();check(48,0,'7,200')
 hit('together');hit('mark-care');day('2027-07-05').click();check(35,0,'5,250')
 assert 'Both off 4' in get('detail').inner_text()
 day('2027-07-05').click();check(36,0,'5,400')
 print('PASS overlapping vs staggered leave, one adult, Sun–Thu, Saturdays, helpers, closures and keyboard toggle')
 hit('clear')
 for row in summary:
  if row['pattern']=='mon_fri':get('preset').select_option(row['id'])
  else:
   for x in 'abc':tap(x,5)
  n=int(row['scheduled_days']); check(n,0,cash(n*150))
  w=next(x for x in windows if x['id']==row['id'])
  seq=[(date.fromisoformat(w['first_day'])+timedelta(days=d)).isoformat() for d in range(int(row['calendar_days']))]
  assert page.locator('[data-day]').evaluate_all('xs=>xs.map(x=>x.dataset.day)')==seq
  assert seq[-1]!=(w['return_date'])
  if row['pattern']=='mon_sat':
   for x in 'abc':tap(x,5)
 print('PASS',len(windows),'windows, 299 dated rows and',len(summary),'schedule totals replicated in browser')
 get('preset').select_option('custom')
 def dates(a,b):
  get('start').fill(a);get('end').fill(b)
 dates('2028-02-28','2028-03-01');check(2,0,'300')
 assert day('2028-02-29').count()==1
 get('kids').fill('3');get('price').fill('108.25');get('extra').fill('10.12')
 check(2,0,'669.74')
 for id,test in [('price','-1'),('price',''),('price','12.456'),('price','1,000'),('kids','0'),('kids','21'),('kids','2.5'),('extra','0.0001')]:
  old=get(id).input_value();get(id).fill(test)
  assert get('costerror').is_visible() and get('download').is_disabled()
  check(2,0,'—')
  get(id).fill(old)
  check(2,0,'669.74')
 with page.expect_download() as result:hit('download')
 data=list(csv.DictReader(io.StringIO(result.value.path().read_text())))
 assert len(data)==2 and data[1]['date']=='2028-02-29' and data[0]['camp_estimate_aed']=='334.87'
 with page.expect_download() as result:hit('png')
 png=result.value.path().read_bytes()
 assert png.startswith(b'\x89PNG') and int.from_bytes(png[16:20],'big')==1200
 (v/'sample.png').write_bytes(png)
 assert page.locator('#graphic svg').count()==0
 assert page.evaluate('document.querySelector("#graphic g").getBoundingClientRect().height < document.querySelector("#graphic").getBoundingClientRect().height * 0.11')
 for key in ['link','credit','caption','embed','table']:
  hit(key)
  text=get('copy').input_value()
  assert public in text
  for token in ('108.25','10.12','669.74','334.87','2028-02-29','2028-02-28','custom','?','file:'):assert token not in text
  if key=='embed':
   assert 'src="'+public+'#embed"' in text
   frame_html=text
  if key=='link':assert text==public
  if key=='table':assert '<table>' in text and '4,500' in text and '5,250' in text
  if key=='caption':assert '35 days' in text and '30' in text
 for datepair in [('2027-02-11','2027-02-11'),('2027-02-11','2027-02-10'),('2027-01-01','2027-04-04'),('1999-12-31','2000-01-01')]:
  dates(*datepair);assert get('error').is_visible() and get('summary').is_hidden() and get('download').is_hidden()
 dates('2027-01-01','2027-04-03');assert page.locator('[data-day]').count()==92
 print('PASS leap day, 92-day cap, validation, integer fils, private CSV and five public-only sharing formats plus static PNG')
 page.close()
 for width in (320,375,390,620,760,861,1024,1440):
  page=setup(width,'America/Los_Angeles')
  check(35,0,'5,250')
  assert day('2027-07-03').count()==1 and day('2027-08-30').count()==0
  if width==390:page.screenshot(path=v/'mobile.png',full_page=True)
  hit('apart');check(30,0,'4,500')
  get('preset').select_option('custom')
  dates('2027-03-08','2027-03-16');check(6,0,'900')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
  page.close()
 print('PASS 8 viewport widths from 320 to 1440 px and Los Angeles DST transition')
 page=setup(350,'Pacific/Auckland',True)
 assert get('reuse').is_hidden() and get('apart').is_visible()
 hit('apart');check(30,0,'4,500')
 assert day('2027-07-03').count()==1
 page.close()
 assert not errors and not requests,(errors,requests)
 print('PASS compact mode, Auckland, zero external requests and zero uncaught browser errors')
 test=b.new_page(viewport={'width':400,'height':950})
 test.on('pageerror',lambda e:errors.append(str(e)))
 calls=[]
 def mock(r):
  calls.append(r.request.url)
  if r.request.url==public:r.fulfill(status=200,content_type='text/html',body=raw)
  elif r.request.url=='https://publisher.example/':r.fulfill(status=200,content_type='text/html',body='<!doctype html><html lang="en"><head><title>Demo</title></head><body>'+frame_html+'</body></html>')
  else:r.abort()
 test.route('**/*',mock)
 test.goto('https://publisher.example/')
 frame=test.frame_locator('iframe')
 frame.locator('#apart').click(timeout=3500)
 assert frame.locator('#total').inner_text()=='4,500'
 assert test.locator('p a').first.get_attribute('href')==public
 assert calls==['https://publisher.example/',public],calls
 assert not errors,errors
 print('PASS simulated cross-origin publisher page and canonical iframe URL, locally intercepted')
 test.close()
 b.close()
