(function(){
'use strict';
const windows=__DATA__;
const DAY=86400000, defaultID='sep-27-summer', $=id=>document.getElementById(id);
const iso=n=>new Date(n).toISOString().slice(0,10);
const fmt=(n,opt)=>new Date(n).toLocaleDateString('en-GB',{timeZone:'UTC',...opt});
const date=n=>fmt(n,{day:'numeric',month:'short',year:'numeric'});
function parse(s){
 if(!/^20\d\d-\d\d-\d\d$/.test(s))return NaN;
 const ms=Date.parse(s+'T00:00:00Z');
 return Number.isFinite(ms)&&iso(ms)===s?ms:NaN;
}
function el(tag,text,cls){
 const node=document.createElement(tag);
 if(text!=null)node.textContent=text;
 if(cls)node.className=cls;
 return node;
}
function put(id,value){$(id).textContent=value}
const pressed=(btn,v)=>btn.setAttribute('aria-pressed',String(Boolean(v)));
const weekdays=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];
const money=n=>(n/100).toLocaleString('en-GB',{minimumFractionDigits:n%100?2:0,maximumFractionDigits:2});
function cents(id){
 const v=$(id).value.trim();
 if(!/^[0-9]{1,5}(?:\.[0-9]{1,2})?$/.test(v))return null;
 return Math.round(Number(v)*100);
}
const modes={a:'A off',b:'B off',care:'Other care',closed:'Camp closed'};
let marker='a', marks=new Map(), schedule={}, plan=[], rate=null;
const demo=$('preset');
for(const cycle of ['September','April']){
 const group=el('optgroup');group.label='School year starts in '+cycle;
 for(const [id,name,c]of windows.filter(w=>w[2]===cycle)){
  const opt=el('option',name+' · '+c+' start');opt.value=id;group.append(opt);
 }
 demo.append(group);
}
demo.append(new Option('My school’s own dates','custom'));
for(const id of ['a','b','c']){
 weekdays.forEach((name,index)=>{
  const b=el('button',name);
  b.addEventListener('click',()=>{schedule[id][index]=!schedule[id][index];draw()});
  $(id).append(b);
 });
}
for(const [id,name]of Object.entries(modes)){
 const b=el('button',name);
 b.id='mark-'+id;
 b.onclick=()=>{marker=id;draw()};
 $('paint').append(b);
}
function toggle(day){
 const m=marks.get(day)||{};
 if(m[marker])delete m[marker];
 else{
  if(marker==='a'||marker==='b')delete m.care;
  if(marker==='care'){delete m.a;delete m.b}
  m[marker]=true;
 }
 marks.set(day,m);
}
function example(two){
 demo.value=defaultID;$('people').value='2';
 $('kids').value='1';$('price').value='150';$('extra').value='0';
 marker='a';marks.clear();
 for(const k of ['a','b','c'])schedule[k]=[1,1,1,1,1,0,0];
 for(let i=0;i<5;i++){
  marks.set(iso(Date.UTC(2027,6,5+i)),two?{a:true}:{a:true,b:true});
  if(two)marks.set(iso(Date.UTC(2027,6,12+i)),{b:true});
 }
 draw();
}
function draw(){
 const two=$('people').value==='2';
 $('bf').hidden=$('mark-b').hidden=!two;
 if(!two&&marker==='b')marker='a';
 for(const k of ['a','b','c'])Array.from($(k).children).forEach((btn,i)=>pressed(btn,schedule[k][i]));
 for(const k of Object.keys(modes))pressed($('mark-'+k),marker===k);
 const row=windows.find(r=>r[0]===demo.value);
 $('custom').hidden=!!row;
 const start=parse(row?row[3]:$('start').value),end=parse(row?row[4]:$('end').value);
 const valid=end>start&&(end-start)<=92*DAY;
 $('error').hidden=valid;
 $('days').replaceChildren();
 for(const id of ['days','prompt','summary','fit','paint','print','download','clear','missing'])$(id).hidden=!valid;
 $('costerror').hidden=true;
 plan=[];rate=null;
 if(!valid){
  put('running','Check the dates');
  put('error','Choose a return after the first day off, up to 92 days later. Use years from 2000 to 2099.');
  put('scope','Enter the first day off and the first day back in class.');
  return;
 }
 const scope=!row?'Your dates only.':row[6]==='KHDA'?'KHDA · Dubai private schools.':'Ministry calendar. Excludes Indian, Bangladeshi and Pakistani curricula.';
 put('scope',date(start)+' – '+date(end-DAY)+' · Back in class '+date(end)+'. '+scope+(row&&row[5]==='midterm'?' Ministry curriculum only. Other schools may split this break.':''));
 const kids=/^([1-9]|1[0-9]|20)$/.test($('kids').value)?Number($('kids').value):null;
 const price=cents('price'),extra=cents('extra');
 for(const [id,n]of [['kids',kids],['price',price],['extra',extra]])$(id).setAttribute('aria-invalid',String(n===null));
 if(kids===null||price===null||extra===null){
  $('costerror').hidden=false;put('costerror','Enter 1 to 20 children and amounts from 0 to 99999.99. Use a decimal point and no commas.');
 }else rate=kids*price+extra;
 $('download').disabled=rate===null;
 $('download').title=rate===null?'Correct the costs to export the plan':'';
 const counts={camp:0,leave:0,gap:0,off:0};
 let both=0,aLeave=0,bLeave=0,helpers=0;
 const grid=$('days');
 for(let t=start;t<end;t+=DAY){
  const d=new Date(t),wd=(d.getUTCDay()+6)%7;
  if(t===start||d.getUTCDate()===1){
   grid.append(el('div',fmt(t,{month:'long',year:'numeric'}),'month'));
   for(const n of weekdays)grid.append(el('div',n,'dow'));
   for(let j=0;j<wd;j++){const pad=el('div');pad.setAttribute('aria-hidden','true');grid.append(pad)}
  }
  const id=iso(t),m=marks.get(id)||{},a=!!schedule.a[wd],b=two&&!!schedule.b[wd],need=a&&(!two||b);
  const av=need&&!!m.a,bv=need&&two&&!!m.b,help=need&&!!m.care,open=!!schedule.c[wd]&&!m.closed;
  const bucket=!need?'off':(av||bv||help)?'leave':open?'camp':'gap';
  const text=!need?'Off':help?'Help':av&&bv?'A+B':av?'A':bv?'B':open?'Camp':'Gap';
  const desc=!need?'Adult off work':help?'Other care':av&&bv?'Both adults off':av?'A off':bv?'B off':open?'Camp assumed':'Care still needed';
  counts[bucket]++;
  if(av)aLeave++;if(bv)bLeave++;if(av&&bv)both++;if(help)helpers++;
  plan.push([id,weekdays[wd],Number(a),two?Number(b):'',Number(av),two?Number(bv):'',Number(help),Number(open),desc,bucket==='camp'&&rate!==null?(rate/100).toFixed(2):'0.00']);
  const cell=el('button',String(d.getUTCDate()),bucket);
  cell.append(el('span',text));cell.dataset.day=id;
  const extraInfo=m.closed&&need?', camp closure marked':'';
  cell.setAttribute('aria-label',weekdays[wd]+' '+date(t)+', '+desc+extraInfo+(need?', toggle '+modes[marker]:''));
  cell.disabled=!need;
  if(need)pressed(cell,!!m[marker]);
  cell.onclick=()=>{
   toggle(id);
   draw();
   const next=grid.querySelector('[data-day="'+id+'"]');
   if(next)next.focus({preventScroll:true});
  };
  grid.append(cell);
 }
 const n=plan.length,work=n-counts.off;
 put('paid',counts.camp);put('lost',counts.gap);$('lost').classList.toggle('alert',!!counts.gap);
 put('total',rate===null?'—':money(rate*counts.camp));
 document.querySelectorAll('.track i').forEach((cell,i)=>{cell.style.width=[counts.off,counts.leave,counts.camp,counts.gap][i]*100/n+'%'});
 put('line',n+' days · '+counts.off+' already off · '+counts.leave+' covered by you or helpers · '+counts.camp+' camp · '+counts.gap+' still open');
 put('detail',work+(two?' shared workdays':' workdays')+' · A off '+aLeave+(two?' · B off '+bLeave+' · Both off '+both:'')+' · Other care '+helpers);
 const shift=Math.min(both,counts.camp);
 put('running',counts.camp+' camp '+(counts.camp===1?'day':'days')+(rate!==null?' · AED '+money(rate*counts.camp):' · Check costs')+(counts.gap?' · '+counts.gap+' open':''));
 $('missing').hidden=!counts.gap;
 put('gaps','Dates without care ('+counts.gap+')');
 put('gapdays',plan.filter(x=>x[8]==='Care still needed').map(x=>x[1]+' '+date(parse(x[0]))).join(' · '));
 let tip='';
 if(shift>0&&rate>0){
  tip='Moving one adult’s leave from '+shift+' shared '+(shift===1?'day':'days')+' to '+shift+' camp '+(shift===1?'day':'days')+' could cut the estimate by '+'AED '+money(rate*shift)+'.';
 }else if(rate!==null)tip=counts.camp+' camp '+(counts.camp===1?'day':'days')+' × AED '+money(rate)+' per family day = AED '+money(rate*counts.camp)+'.';
 if(counts.gap)tip+=' Days marked Gap are unpriced.';
 put('fit',tip.trim());$('fit').hidden=!tip.trim();
}
demo.addEventListener('change',()=>{
 marks.clear();
 if(demo.value==='custom'&&plan.length){$('start').value=plan[0][0];$('end').value=iso(parse(plan[plan.length-1][0])+DAY)}
 draw();
});
for(const id of ['start','end'])$(id).oninput=()=>{marks.clear();draw()};
for(const id of ['kids','price','extra'])$(id).oninput=draw;
$('people').onchange=draw;
$('together').onclick=()=>example(false);
$('apart').onclick=()=>example(true);
$('clear').onclick=()=>{marks.clear();draw()};
$('print').onclick=()=>window.print();
$('download').onclick=()=>{
 if(!plan.length||rate===null)return;
 const csv=['date,weekday,a_scheduled,b_scheduled,a_off_on_joint_workday,b_off_on_joint_workday,other_care,camp_open,cover,camp_estimate_aed',...plan.map(x=>x.join(','))].join('\r\n')+'\r\n';
 const link=el('a');
 link.download='family-calendar.csv';
 link.href=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));
 link.click();setTimeout(()=>URL.revokeObjectURL(link.href),2500);
};
const page=document.querySelector('link[rel=canonical]').href;
const credit='<a href="'+page+'">Dubai family calendar</a> by <a href="https://taza.ae/">Taza Research</a>, using KHDA and UAE Ministry of Education dates.';
const share={
 link:page,credit,
 caption:'Dubai’s 2027 summer gap on the UAE Ministry calendar spans 40 weekdays. With two Monday-to-Friday workers each taking a week off, a family could need 35 days of weekday camp if leave overlaps, or 30 if taken separately. Assumes no other time off or care. The calendar excludes Indian, Bangladeshi and Pakistani curricula. The example rate is AED 150 per child per day. Taza Research (taza.ae), using UAE Ministry of Education dates. '+page,
 table:'<figure><table><caption>Dubai school break, 3 July to 29 August 2027</caption><thead><tr><th scope="col">Leave pattern</th><th scope="col">Camp days</th><th scope="col">Camp fees (AED)</th></tr></thead><tbody><tr><th scope="row">Same week</th><td>35</td><td>5,250</td></tr><tr><th scope="row">Separate weeks</th><td>30</td><td>4,500</td></tr></tbody></table><figcaption>One child at an illustrative AED 150 per day. Two adults work Monday to Friday and each takes a week off. Assumes weekday camp, no other days off or care. The Ministry calendar excludes Indian, Bangladeshi and Pakistani curricula. '+credit+'</figcaption></figure>',
 embed:'<iframe title="Dubai school break and camp calculator" src="'+page+'#embed" width="100%" height="900" style="border:0" loading="lazy" referrerpolicy="no-referrer"></iframe>\n<p>'+credit+'</p>'
};
for(const [key,value]of Object.entries(share))$(key).onclick=async()=>{
 $('manual').hidden=true;
 try{
  await navigator.clipboard.writeText(value);
  put('feedback','Copied the public '+(key==='credit'?'HTML credit':key)+'. No personal entries included.');
 }catch{
  $('manual').hidden=false;
  $('copy').value=value;$('copy').focus();$('copy').select();
  put('feedback','Select and copy the text below.');
 }
};
$('png').onclick=async()=>{
 const file=new Blob([new XMLSerializer().serializeToString($('graphic'))],{type:'image/svg+xml;charset=utf-8'});
 const src=URL.createObjectURL(file);
 try{
  const image=new Image();image.src=src;await image.decode();
  const canvas=el('canvas');canvas.width=1200;canvas.height=675;
  canvas.getContext('2d').drawImage(image,0,0,1200,675);
  const a=el('a');a.download='taza-dubai-family-summer-2027.png';a.href=canvas.toDataURL('image/png');a.click();
  put('feedback','Public chart prepared. Please include the caption.');
 }catch{put('feedback','Chart export is unavailable here. Use the HTML table instead.')}
 finally{URL.revokeObjectURL(src)}
};
if(location.hash==='#embed'){
 document.body.classList.add('compact');
 $('title').textContent='Dubai family calendar';
}
$('app').hidden=false;$('share').hidden=false;
window.addEventListener('pageshow',e=>{if(!e.persisted)draw()});
example(false);
})();
