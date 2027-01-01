// Exercise the local page and optionally a standalone export under a simulated DOM.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const html=fs.readFileSync(process.argv[2]||path.join(__dirname,'../../lattice.html'),'utf8');
const scripts=[...html.matchAll(/<script(?: src="([^"]+)")?>([\s\S]*?)<\/script>/g)].map(m=>m[1]?fs.readFileSync(path.join(__dirname,'../..',m[1]),'utf8'):m[2]);
const dom={},cc=new Proxy({}, {get:(t,k)=>t[k]||((...args)=>{for(const a of args)if(typeof a==='number')assert(Number.isFinite(a))})});
function el(value=''){return {value,clientWidth:310,clientHeight:210,getContext:()=>cc,children:[],append(b){this.children.push(b)},setAttribute(k,v){this[k]=v}}}
for(const m of html.matchAll(/<[a-z]+ [^>]*?id="(\w+)"[^>]*?>/g))dom[m[1]]=el((m[0].match(/value="(.+?)"/)||[])[1]);
dom.window.value='Hann';
const ctx={document:{getElementById:id=>dom[id],createElement:()=>el()},window:{devicePixelRatio:2,addEventListener(){}},console,assert};
vm.runInNewContext(scripts.join('\n')+`
assert.equal($('pairs').children.length,5);
assert($('values').innerHTML.includes('0.569'));
assert($('trade').textContent.includes('4,153'));
for(const [j,pp] of pairs.entries()){
  $('pairs').children[j].onclick();$('flip').onclick();
  for(let n of pp){
    const target=lab.scores.find(r=>r[0]===n);
    const s=signs(n);
    const x=lab.waves.map((ts,k)=>ts.reduce((r,t,j)=>r+weights[k][j]*Math.cos(t*Math.log(n)),0)*(-2*Math.PI*Math.sqrt(n)/(1420*Math.log(n))));
    assert(Math.abs(x[0]-target[2])<2e-6);
    assert(Math.abs(x.reduce((r,v,k)=>r+s[k]*v/8,0)-target[3])<2e-6)
  }
}
$('show').onclick();assert(!highlight);
for(let w of ['Hann','Bartlett']){
  $('window').value=w;
  for(let i=0;i<=22;i++){$('limit').value=i;$('limit').oninput();assert(!$('trade').textContent.includes('NaN'));}
}
assert($('trade').textContent.includes('4,177'));
$('worst').onclick();assert($('delta').textContent.includes('3.163e-10'));
console.log('All five pairs, signs, continuous sums, grid controls, 46 budgets and maximum discrepancy verified.');
`,ctx);
