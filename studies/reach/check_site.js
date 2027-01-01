// Run with Node. Exercise the actual browser solver on all archived cases.
const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('node:assert/strict');
const read=p=>fs.readFileSync(path.join(__dirname,p),'utf8');
const html=read('../../index.html');
const nodes={};
const gradient={addColorStop(){}};
const stub=new Proxy({},{get:()=>()=>gradient});
for(const m of html.matchAll(/id="(\w+)"/g))nodes[m[1]]={value:'0',style:{},setAttribute(){},getContext:()=>stub,width:1100,height:1100};
const document={getElementById:k=>nodes[k],querySelectorAll:()=>[]};
const code=read('waves.js')+'\n'+read('../../patterns.js')+'\n';
vm.runInNewContext(code+`
assert.equal(state.a,24007);assert.equal(state.counts[read],2);
$('take').onclick();assert.equal(state.counts[read],1);assert.equal(state.vals[read-1],66);
$('window').value=9;$('window').oninput();$('wrap').onclick();
assert($('wrapResult').textContent.startsWith('Stored reading 8 '));
$('mod18').onclick();assert(parseInt($('effect').textContent)>1);
$('mod17').onclick();assert.equal(parseInt($('effect').textContent),1);
$('tie').onclick();assert.equal($('actual').textContent,'213.50000000');
$('quiet').onclick();assert.equal($('actual').textContent,'213.40738223');
let misses=0;
for(let i=0;i<16;i++){
 $('residue').value=i;drawTrace();
 misses+=trace.filter(v=>Math.abs(v)>=.5).length
}
assert.equal(misses,450);
for(const a of settings){
 selectStart(a);
 if(state.ways>1){$('swap').onclick();assert.equal(swap,1)}
 $('extend').onclick();assert.equal($('poss').textContent,1);
 $('extend').onclick();assert.equal($('poss').textContent,state.ways)
}
let ambiguous=0;
for(const row of CASES){
 const s=model(row);
 if(s.ways>1)ambiguous++;
 assert.equal(s.counts[s.end],1);assert.equal(s.wrapped[s.end],1);
 for(let i=0;i<s.vacant.length;i++){
  const x=alternative(s,i);
  assert(x.slice(0,-1).every(v=>v===0||v===1));
  assert.equal(x[s.L-1],-1);
  for(let j=0;j<s.end-1;j++)assert.equal(total(x,s.w,j),s.vals[j]);
  x[s.L-1]=0;assert.equal(total(x,s.w,s.end-1),s.vals[s.end-1]+1);
 }
}
assert.equal(ambiguous,3262);assert.equal(CASES.length,5020);
console.log('5,020 progressions, 3,262 ambiguous runs, every competing swap, modular totals, 16 wave rows and controls passed.');
`,{document,console,assert,clearInterval,setInterval});
