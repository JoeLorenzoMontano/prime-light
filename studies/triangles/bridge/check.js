'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {scanAt,rowValues,primeSmall}=require('../../../primepaths.js');
const data=JSON.parse(fs.readFileSync(path.join(__dirname,'../../../scales.js'),'utf8').trim().slice('const scaleData='.length,-1));
assert.equal(data.rows.length,610);
assert.equal(new Set(data.second.map(r=>r[0])).size,data.second.length);
for(const two of [false,true]){
  for(const [i,limit] of data.limits.entries()){
    const {points,total,lit}=scanAt(data,i,two);
    const filtered=data.second.filter(([h,a,b])=>Math.max(a,Math.abs(b))<=limit);
    assert.equal(lit,two?filtered.length:[124,284,462,584,610,610,610][i]);
    assert.equal(total,two?filtered.length:[139,379,852,1844,4244,9937,16734][i]);
    for(const {h,c,d,pair,count} of points){
      assert.equal(h,c*c+3*d*d);
      assert.equal(!!count,!!pair);
      if(!pair)continue;
      let [a,b]=pair;
      assert(a>0&&Math.max(a,Math.abs(b))<=limit);
      const rows=rowValues(a,b,c,d,two);
      assert.equal(new Set([h,...rows.flat()]).size,two?11:7);
      assert(rows.flat().every(n=>n>7&&primeSmall(n)));
      let [p,q]=rows[0];
      for(const row of rows.slice(1)){
        assert.deepEqual(row,[1,2,3,4].map(j=>25*p+5*j*(q-p-12*h)+12*h*j*j));
        [p,q]=row.slice(1,3);
      }
    }
  }
}
assert.equal(scanAt(data,6,true).lit,23);
console.log('Both lengths and all seven box limits verified, including every displayed witness.');
const wide=JSON.parse(fs.readFileSync(path.join(__dirname,'../../../wider.js'),'utf8').trim().slice('const wideData='.length,-1));
assert.deepEqual(wide.limits,[6720,13440,26880,53760,107520,215040,375718,390866]);
assert.equal(wide.starts.length,data.rows.length);
const lastIndex=wide.starts.findIndex(([a,b])=>Math.max(a,Math.abs(b))===wide.limits.at(-1));
assert.equal(data.rows[lastIndex][0],6637);
assert.equal(Math.max(...data.rows[lastIndex][4].map(Math.abs)),98);
assert.deepEqual(wide.starts[lastIndex],[384944,-390866]);
for(let i=7;i<=14;i++){
  assert.equal(scanAt(data,i,false,wide).lit,610);
  const res=scanAt(data,i,true,wide);
  assert.equal(res.lit,[36,79,146,270,457,585,609,610][i-7]);
  assert.equal(!!res.points[lastIndex].pair,i===14);
  for(const {h,c,d,pair} of res.points){
    if(!pair)continue;
    const [a,b]=pair,rows=rowValues(a,b,c,d,true);
    assert(rows.flat().every(n=>Number.isSafeInteger(n)&&n>7));
    assert.equal(new Set([h,...rows.flat()]).size,11);
    const [p,q]=rows[1].slice(1,3);
    assert.deepEqual(rows[2],[1,2,3,4].map(j=>25*p+5*j*(q-p-12*h)+12*h*j*j));
  }
}
console.log('Also verified all eight extended limits and ten-value calculations.');
const {inspect}=require('../../../primepaths.js');
for(const [j,example] of wide.extras.entries()){
  assert.equal(example.divisors.filter(Boolean).length,[4,2][j]);
  assert(inspect(example));
  const changed=JSON.parse(JSON.stringify(example));
  changed.divisors[0]=1;
  assert(!inspect(changed));
}
