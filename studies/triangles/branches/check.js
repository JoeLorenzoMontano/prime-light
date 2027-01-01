'use strict';
const assert=require('node:assert/strict');
const {compareEdges,branchSeeds}=require('../../../center.js');
const {gridPrime}=require('../../../occupancy.js');
const summary=require('./four/hunt.json');
const patterns={
  5:[['1110','000001'],['1111','000000'],['0011','000000']],
  7:[['0010','000001'],['0100','111111'],['0000','000010'],['0000','100000'],['1000','000000']]
};
for(const m of [5,7]){
  assert(branchSeeds[m].every(gridPrime));
  for(let i=1;i<=m-2;i++){
    const {start,pair,options}=compareEdges(m,i);
    assert(start.every(gridPrime));
    assert.deepEqual(pair,start.slice(i-1,i+1));
    assert.deepEqual(options.map(op=>op.flags.map(Number).join('')),patterns[m][i-1]);
    if(2*i+1!==m)assert(options[0].nums.some(n=>n%7n===0n));
    if(m===5)assert(options[1].nums.some(n=>n%25n===0n));
  }
  assert.throws(()=>compareEdges(m,0),RangeError);
  assert.throws(()=>compareEdges(m,m-1),RangeError);
}
assert.equal(summary.through997.primes[18],0);
assert.equal(summary.through997.total,1119672);
assert.equal(summary.through997.primes.reduce((x,y)=>x+y),summary.through997.total);
console.log('Verified all 16 neighboring-pair continuations and displayed search counts.');
