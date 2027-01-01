const assert=require('node:assert/strict');
const {listPrimes,quartet,expectedMass,latticePoint}=require('../../residues.js');
const db=require('../../residue-data.js');
assert.equal(db.groups.length,27);
for(const group of db.groups){
  assert.deepEqual(group.map(g=>g[0]%3),[1,1,1,2,2]);
  assert.deepEqual(group.slice(3).map(g=>g[2]),[0,0]);
}
for(const part of db.parts)assert.equal(part[2].reduce((a,x)=>a+x),part[0]);
assert.ok(Math.abs(Array.from({length:20},(_,i)=>expectedMass(i)).reduce((a,b)=>a+b)-1)<1e-12);
assert.deepEqual(quartet(13),{n0:10,n3:4,trace:2});
assert.equal(quartet(169).trace,-9);
const primes=listPrimes();
for(const p of primes){
  const a=quartet(p),b=quartet(p*p);
  const lattice=latticePoint(p);
  assert.equal(2*lattice.a,a.trace);
  assert.equal(lattice.a**2+3*lattice.b**2,p);
  assert.equal((lattice.a%3+3)%3,1);
  assert.equal(a.n0+a.n3,p+1);
  assert.equal(b.n0+b.n3,p*p+p+1);
  assert.equal(b.trace,a.trace*a.trace-p);
}
console.log('Checked all',primes.length,'interactive prime pairs, 27 controls and 3 distributions.');
