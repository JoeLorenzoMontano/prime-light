// Exercise the public viewer and the optional self-contained export.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const html=fs.readFileSync(process.argv[2]||path.join(__dirname,'../../echo.html'),'utf8');
const scripts=[...html.matchAll(/<script(?: src="([^"]+)")?>([\s\S]*?)<\/script>/g)].map(m=>m[1]?fs.readFileSync(path.join(__dirname,'../..',m[1]),'utf8'):m[2]);
const dom={},cc=new Proxy({}, {get:(t,k)=>t[k]||((...args)=>{for(const a of args)if(typeof a==='number')assert(Number.isFinite(a))})});
function el(value=''){return {value,selectedIndex:0,getContext:()=>cc,children:[],setAttribute(k,v){this[k]=v}}}
for(const m of html.matchAll(/<[a-z0-9]+ [^>]*?id="(\w+)"[^>]*?>/g))dom[m[1]]=el((m[0].match(/value="(.+?)"/)||[])[1]);
dom.tol.value='2';
dom.modes.children=[...html.matchAll(/data-key="(\w+)"/g)].map(m=>Object.assign(el(),{dataset:{key:m[1]}}));
const ctx={document:{getElementById:id=>dom[id]},window:{devicePixelRatio:2,addEventListener(){}},assert,console};
vm.runInNewContext(scripts.join('\n')+`
assert.equal($('modes').children.length,6);
for(const b of $('modes').children){
 b.onclick();
 const expect={antipode:310,third:494,three_A:310,five_A:0,asymmetric_A:0,wrong_angle:155};
 assert.equal(+$('edges').textContent,expect[key]);
 assert.equal($('inside').textContent,key==='wrong_angle'?'1,006':'1,000');
 $('all').onclick();assert(full);$('all').onclick();assert(!full);
 for(let t of [10,650,1360]){$('start').value=t;$('start').oninput()}
}
for(let t of ['2','3'])for(let i=0;i<5;i++){
 $('tol').value=t;$('cells').value=i;cells();assert(!$('bars').innerHTML.includes('NaN'))
}
assert($('bars').innerHTML.includes('1,000 / 1,000'));
for(let i=0;i<6;i++){
 $('gain').value=i;$('gain').oninput();
 assert.equal(+$('single').textContent,[0,0,0,0,66,858][i]);
 assert.equal($('kept').textContent,'2,048');assert.equal(+$('double').textContent,0)
}
console.log('Echo viewer passed 6 scans, 10 grid settings, 6 calibration levels and zoom checks.');
`,ctx);
