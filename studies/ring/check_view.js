// Exercise the public viewer and the optional self-contained export.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const html=fs.readFileSync(process.argv[2]||path.join(__dirname,'../../ring.html'),'utf8');
const scripts=[...html.matchAll(/<script(?: src="([^"]+)")?>([\s\S]*?)<\/script>/g)].map(m=>m[1]?fs.readFileSync(path.join(__dirname,'../..',m[1]),'utf8'):m[2]);
const dom={},cc=new Proxy({}, {get:(t,k)=>t[k]||((...args)=>{for(const a of args)if(typeof a==='number')assert(Number.isFinite(a))})});
function el(value=''){return {value,selectedIndex:0,getContext:()=>cc,children:[],setAttribute(k,v){this[k]=v}}}
for(const m of html.matchAll(/<[a-z0-9]+ [^>]*?id="(\w+)"[^>]*?>/g))dom[m[1]]=el((m[0].match(/value="(.+?)"/)||[])[1]);
dom.noise.value='.001';
dom.sites.children=[24,60].map(x=>Object.assign(el(),{dataset:{sites:String(x)}}));
const ctx={document:{getElementById:id=>dom[id]},requestAnimationFrame(){},console,assert};
vm.runInNewContext(scripts.join('\n')+`
assert.equal($('pred').textContent,'10,151');
assert($('repeat').textContent.includes('137'));
for(const b of $('sites').children){
 b.onclick();assert.equal(m,+b.dataset.sites);
 for(let i=0;i<23;i++){
  $('height').value=i;$('height').oninput();
  assert.equal($('pred').textContent===$('obs').textContent,!(m===24&&i===2));
 }
 for(const lvl of ['.001','.01']){
  $('noise').value=lvl;$('noise').onchange();assert(!$('bars').innerHTML.includes('NaN'));
 }
 for(let i=0;i<4;i++){$('cap').selectedIndex=i;$('cap').onchange();assert(!$('compare').innerHTML.includes('undefined'))}
 for(let i of [0,500,1000]){$('time').value=i;$('time').oninput()}
 $('play').onclick();run(120);assert(playing);$('play').onclick();assert(!playing);
}
console.log('Ring viewer controls and 46 forecast comparisons passed.');
`,ctx);
