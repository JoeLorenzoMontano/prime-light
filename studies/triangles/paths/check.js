'use strict';
const assert=require('node:assert/strict');
const fs=require('fs');
const path=require('node:path');
const {pathCounts,inspect}=require('../../../primepaths.js');
const read=s=>fs.readFileSync(path.resolve(__dirname,s),'utf8').trim();
const data=JSON.parse(read('../../../path-data.js').slice('const pathData='.length,-1));
const counts=read('counts.csv').split('\n').slice(1).map(r=>r.split(',').map(Number));
for(const example of data.examples){
  assert(inspect(example));
  const copy=JSON.parse(JSON.stringify(example));
  copy.rows[2][1]='17';
  assert(!inspect(copy));
}
for(const [d,s,a] of counts){
  const r=pathCounts(d,data);
  assert.equal(r.seven,s);
  assert.equal(r.both,a);
}
for(let d=302;d<=1000;d++){
  let cur=pathCounts(d,data);
  assert.equal(cur.both+15,pathCounts(d+3,data).both);
  assert.equal(cur.common,d+1);
}
assert.deepEqual(pathCounts(1000,data),{seven:27,both:5021,common:1001});
console.log('All four examples verified, including mutation tests, 306 CSV rows and the long-route counter.');
