const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('assert');
const doc=fs.readFileSync(process.argv[2]||path.join(__dirname,'../../../blind.html'),'utf8');
const scripts=[...doc.matchAll(/<script(?: src="([^"]+)")?>([\s\S]*?)<\/script>/g)].map(m=>m[1]?fs.readFileSync(path.join(__dirname,'../../..',m[1]),'utf8'):m[2]);
const nodes={};
for(const m of doc.matchAll(/id="(\w+)"/g))nodes[m[1]]={value:'',style:{}};
nodes.cut.value=15;nodes.geometry.value='tri5';
nodes.noise.children=[...doc.matchAll(/data-mode="(\w+)"/g)].map(m=>({dataset:{mode:m[1]},setAttribute(k,v){this[k]=v}}));
const context={document:{getElementById:k=>nodes[k]},assert,console};
vm.runInNewContext(scripts.join('\n')+`
assert.equal($('limit').textContent,'0.001');
assert.equal($('matched').textContent,'6,147 / 6,147');
assert(oldPanel.innerHTML.includes('>25<'));
assert(goldPanel.innerHTML.includes('49,176'));
assert($('checks').innerHTML.includes('48,942'));
for(const bt of $('noise').children){
 bt.onclick();assert.equal(mode,bt.dataset.mode);
 for(let n=0;n<22;n++){
  $('cut').value=n;$('cut').oninput();
  for(const panel of [oldPanel,goldPanel])assert(!/undefined|NaN/.test(panel.innerHTML));
 }
 $('reset').onclick();assert.equal($('limit').textContent,'0.001')
}
for(const [k,m] of Object.entries({fold5:'791',tri5:'6,147',split5:'791',skew5:'6,026'})){
 $('geometry').value=k;$('geometry').onchange();assert.equal($('matched').textContent,m+' / 6,147');
 assert(!/undefined|NaN/.test($('ring').innerHTML))
}
console.log('Three noise settings, 22 tolerances and four geometries passed.')
`,context);
