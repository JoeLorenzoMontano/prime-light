'use strict';
const assert=require('node:assert/strict');
const {gridPrime}=require('../../../occupancy.js');
const {places,point,pairValues,chainRows}=require('../../../expansion.js');
const {scales,both}=require('../../../expansion-data.js');
const joint=places.map(args=>point(...args));
assert.equal(new Set(joint.map(x=>x.n)).size,12);
assert(joint.every(p=>gridPrime(p.n)));
const [p,q]=joint.map(x=>x.n);
assert.equal(p,42900417729319n);
assert.equal(q,42900448135513n);
for(let i=1;i<=4;i++)assert.equal(point(5,i).h+point(7,i+1).h,5479054);
for(let m=2;m<=24;m++){
  const values=pairValues(m,[Number((q-p)/6n),String(p)]).slice(2);
  assert.deepEqual(values,values.map((_,i)=>point(m,i+1).n));
  assert.equal(values.every(gridPrime),m===5||m===7);
  if(m!==5&&m!==7)assert(values.some(n=>[2n,3n,7n].some(d=>n%d===0n)));
}
const chain=chainRows();
assert.deepEqual(chain.map(row=>row.filter(gridPrime).length),[2,6,6,0]);
assert.equal(new Set(chain.slice(0,3).flat()).size,14);
assert.equal(chain[3][0]%109n,0n);
assert.equal(chain[2][5],1152123436151914903n);
assert.deepEqual(both,[]);
for(const r of scales){
  assert.equal(r.examples.length,r.scale===7?16:125);
  for(const ex of r.examples)assert(pairValues(r.scale,ex).every(gridPrime));
  assert(r.screens.every(s=>s.matched_parents===s.parents));
}
console.log('Matched wave counts, all 23 scales, both searches, third-round failure and 141 archived cases verified.');
