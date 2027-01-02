import assert from 'node:assert/strict';
import {load,topics,fromData,feed} from '@taza/research';
const catalog = await (await fetch(feed)).json();
const rows = {};
for (const key of topics) {
  const series=await load(key);
  const item=catalog.items.find(x=>x.url===series.source);
  const data=await (await fetch(item._taza.json)).json();
  assert.deepEqual(fromData(key,catalog,data).points,series.points);
  assert.ok(series.html().includes(series.source) && series.markdown().includes(series.doi));
  assert.ok(series.html().includes(series.notice) && !series.html().includes('<script'));
  for(const bad of [data.slice(1),data.slice(0,-1),data.slice().reverse(),[...data,data.at(-1)],data.slice(0,1),data.filter((_,i)=>i!==1)]) {
    assert.throws(()=>fromData(key,catalog,bad));
  }
  assert.throws(()=>fromData(key,{items:[item,item]},data));
  const copy=structuredClone(item);
  copy._taza.terms='https://example.org';
  assert.throws(()=>fromData(key,{items:[copy]},data));
  rows[key]=[series.points.map(p=>[p.month,p.value]),series.source,series.doi,series.csv,series.markdown()];
}
await assert.rejects(load('unknown'));
console.log(JSON.stringify(rows));
