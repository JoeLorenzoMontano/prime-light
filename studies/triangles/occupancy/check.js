'use strict';
const assert=require('node:assert/strict');
const {checkRun,gridPrime,residues,segment}=require('../../../occupancy.js');
const {examples,stages,segments}=require('../../../occupancy-data.js');
for(let i=0;i<5000;i++){
  let prime=i>=2;
  for(let j=2;j*j<=i;j++)if(i%j===0)prime=false;
  assert.equal(gridPrime(BigInt(i)),prime);
}
assert.throws(()=>gridPrime(3317044064679887385961981n),RangeError);
assert.equal(gridPrime(318665857834031151167461n),false);
assert.deepEqual(examples.map(ex=>checkRun(ex).length),[6,10]);
assert.throws(()=>checkRun({...examples[0],a:'1'}),/Coordinate/);
assert.throws(()=>checkRun({...examples[1],extra:[]}),/intervening/);
for(const ex of examples){
  const line=ex.values.map(BigInt);
  assert.deepEqual(line.map(p=>Number(p%42n)),[19,13,31,31,13,19]);
  assert.deepEqual(line.map(p=>Number(p-line[0])),[0,36,96,180,288,420]);
}
assert.equal(stages.length,3);
for(const {cells,counts,adjacent,predicted,ratio} of stages){
  assert.equal(cells.length,99);
  const sum=i=>cells.reduce((v,r)=>v+r[i],0);
  assert.deepEqual([sum(1),sum(3)],counts.slice(0,2));
  assert.deepEqual([sum(4),sum(5)],adjacent.slice(0,2));
  assert.equal(predicted.length,5);
  for(const [g,n,pass,hits,next2,next3] of cells){
    assert(n>=pass&&pass>=hits&&hits>=next3&&n>=next2&&next2>=next3&&pass>0);
    const dot=residues(g);
    assert.equal(dot.filter(Boolean).length,[5,3,4,3,3,4,3][g%7]);
    assert.equal(dot.filter(x=>x===2).length,[3,2,2,3,1,4,1][g%7]);
    if(!dot.includes(1))assert.equal(pass,n);
  }
  assert(Math.abs(cells[1][3]/cells[1][1]/(cells[4][3]/cells[4][1])-ratio)<1e-8);
}
assert.equal(segments.length,74);
const tally=[0,0,0,0];
for(const row of segments){
  const a=segment(row,1),b=segment(row,7);
  assert.equal(b[0].n,49n*a[0].n);
  assert.equal(b[7].n,49n*a[1].n);
  assert.equal(b[1].n,BigInt(row[2]));
  assert.deepEqual(b.map(p=>p.prime),[false,true,true,true,true,true,true,false]);
  tally[Number(a[0].prime)+2*Number(a[1].prime)]++;
}
assert.deepEqual(tally,[60,8,5,1]);
console.log('Both intervals, 297 gap rows, 74 enlarged segments and all controls passed.');
