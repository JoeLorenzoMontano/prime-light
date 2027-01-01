const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const {archive,measure,reference,layouts}=require('../../triangles.js');
const data=fs.readFileSync(path.join(__dirname,'follow.csv'),'utf8').trim().split('\n').slice(1);
for (const line of data){
  const [r,m,fp,fn,bad,peak]=line.split(',');
  assert.deepEqual(archive[r][['equal','balanced','pair'].indexOf(m)],[+fp + +fn,+bad,+peak]);
}
for(const positions of layouts)assert.ok(Math.abs(positions.reduce((s,t)=>s+t*t,0)-4)<1e-12);
for(let n=3;n<=1001;n+=2){
  const ref=reference(n);
  assert.equal(measure(n,0,0).score,ref.count);
  assert.equal(measure(n,3.7,2).prime,ref.prime);
}
for(const [n,r,method,expected] of [[994009,3.5,0,-932.7425],[994009,3.5,1,-9.9716],
 [994009,3.5,2,.0003],[994009,3.83,1,-560.4259],[994009,3.83,2,.0223],
 [999983,3.5,0,2337.6842],[991415,3.5,2,-.0459],[998407,3.8,2,-1.03187]]){
 const error=measure(n,r,method).score-reference(n).count;
 assert.ok(Math.abs(error-expected)<.0001,JSON.stringify({n,r,method,error,expected}));
}
console.log('Live pair sums, probe norms and archived tables agree.');
const {magnitude,phaseData}=require('../../triangles.js');
for(const [period,angle] of [[3,.906741988],[27,.837545465],[81,.827780028]]){
  assert.equal(magnitude(period,0),995007);
  assert.ok(Math.abs(magnitude(period,angle)-994010)<.00001);
  assert.equal(magnitude(period,.83)<994010,period===81);
}
console.log('All three phase crossings agree.');
