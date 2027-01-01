'use strict';
const assert=require('node:assert/strict');
const {examples,trace,stretch,gapBounds}=require('../../../center.js');
const hunt=require('./hunt.json');
const paths=[{'':'11','5':'1111','7':'000000','55':'1111','57':'000000','555':'1111','557':'001000','5555':'0000','5557':'000000'},
  {'':'11','5':'0000','7':'111111','75':'1111','77':'000000','755':'0010','757':'010000'},
  {'':'11','5':'0000','7':'111111','75':'0100','77':'111111','775':'0000','777':'000000'}];
const ds=[2733367n,1841749n,20737829n];
for(const [i,{pair,path}] of examples.entries()){
  const d=ds[i];
  assert.equal(pair[1]-pair[0],6n*d);
  assert(trace(pair,path).every(r=>r.ok));
  const visited=new Set();
  function walk(s){
    const r=trace(pair,s).at(-1);
    assert.equal(r.flags.map(Number).join(''),paths[i][s]);
    visited.add(s);
    const M=[...s].reduce((m,x)=>m*BigInt(x),1n);
    const t2=4n*pair[0]-3n*(d-2n)**2n;
    r.values.forEach((v,j)=>{
      const k=BigInt(2*j+1-r.values.length);
      assert.equal(4n*v,M*M*t2+3n*(M*d+2n*k)**2n);
    });
    if(s.includes('5')&&s.endsWith('7')){
      assert.equal(r.values[0]%25n,0n);
      assert.equal(r.values.at(-1)%25n,0n);
    }
    if(r.ok){walk(s+'5');walk(s+'7');}
    else assert.throws(()=>trace(pair,s+'5'),/Incomplete/);
  }
  walk('');
  assert.deepEqual([...visited].sort(),Object.keys(paths[i]).sort());
}
assert.throws(()=>stretch(examples[0].pair,3),RangeError);
assert.deepEqual(gapBounds,[18,18,78,78,78,390,2028,19344,89466]);
assert.equal(hunt.through997.total,176091);
assert.equal(hunt.through997.primes[20],0);
assert.equal(hunt.through997.primes.reduce((a,b)=>a+b),hunt.through997.total);
console.log('All 23 reachable trails, the gap chart and search totals checked.');
