'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const {allowed,findRow,isPrime}=require('../../../frequencies.js');
const summary=require('./results.json');
const data=JSON.parse(fs.readFileSync(path.resolve(__dirname,'../../../frequency-data.js'),'utf8')
  .trim().slice('const frequencyData='.length,-1));
const {examples,lines,nearby}=data;
assert.equal(examples.length,610);
const primes=Array.from({length:10001},(_,i)=>i).filter(n=>n>7&&n%6===1&&isPrime(n));
assert.deepEqual(examples.map(row=>row[0]),primes);
for(const [m,i] of [[5,2],[7,3]]){
  const errors=examples.filter(row=>allowed(row[0],m)!==(row[i]<0));
  assert.equal(errors[0][0],summary.tests[m].first);
  assert.deepEqual([1000,5000,10000].map(x=>errors.filter(row=>row[0]<=x).length),summary.tests[m].errors[m]);
}
assert(lines[0].every(x=>lines[1].includes(x)&&!lines[2].includes(x)&&!lines[3].includes(x)));
assert(lines[4].every(x=>lines.slice(1,4).every(t=>t.includes(x))));
assert.equal(findRow(97).row,undefined);
assert.deepEqual(findRow(937).row.filter(p=>!isPrime(p)),[1333]);
const good=findRow(218287);
assert.deepEqual(good.parents,[8641,9103]);
assert([...good.parents,...good.row].every(isPrime));
assert(Math.abs(nearby.reduce((a,[,v])=>a+v,0)-2.280588078)<1e-9);
console.log('Verified the 610 slider primes, low spectra, row examples and peak.');
