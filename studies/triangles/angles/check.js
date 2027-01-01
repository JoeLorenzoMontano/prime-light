'use strict';
const assert=require('node:assert/strict');
const {step,isPrime,following}=require('../../../angles.js');
const {sets,starts,hits,chains,matched}=require('../../../angle-data.js');
const expected=new Set(hits);
assert.equal(starts.length,1533);
assert.equal(expected.size,65);
assert.equal(matched,70.118925);
const repeated=[];
let composite=0,skipped=0;
for (const [i,p] of starts.entries()){
  assert(p>240000000 && isPrime(p) && p%6===1);
  if(i)assert(starts[i-1]<p);
  const {points,forecast,tip,q,r,win}=step(p);
  const [[a,b],[c,d],[e,h]]=points;
  assert.equal((c-a)**2+3*(d-b)**2,12);
  assert.equal((e-c)**2+3*(h-d)**2===12,win);
  assert.equal(win,expected.has(p));
  assert.equal(tip[0]**2+3*tip[1]**2,forecast);
  assert(r<=1200000000);
  for(const [j,[x,y]] of points.entries()) {
    assert.equal(x*x+3*y*y,[p,q,r][j]);
    assert((x-1)%3===0 && y>0);
  }
  if(win){
    assert.deepEqual([e,h],tip);
    if(expected.has(q)){
      repeated.push(p);
      assert.equal(following(r),2*r-q+24);
    }
  }else if(isPrime(forecast)){
    ++skipped;
    assert(r<forecast);
  }else ++composite;
}
assert.deepEqual(repeated,chains);
assert.equal(chains.length,4);
assert.equal(composite+skipped,1468);
assert.equal(sets[0].n+sets[1].n,4799467);
for(const set of sets){
  assert.equal(set.grid.flat().reduce((a,b)=>a+b),set.n);
  assert.equal(set.counts[0][1],0);
  assert.equal(set.counts[2][1],0);
  for(const row of set.grid){
    const n=row.reduce((a,b)=>a+b);
    assert(row.every(x=>x*10<n));
  }
}
console.log('Checked all 1,533 starts by trial division and integer coordinates.',{composite,skipped});
