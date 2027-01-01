// Numeric and event smoke tests, with a simulated DOM. Run with Node.
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const html=fs.readFileSync(path.join(__dirname,'../../nulls.html'),'utf8');
const data=fs.readFileSync(path.join(__dirname,'signals.js'),'utf8');
const dom={},cc=new Proxy({}, {get:(t,k)=>t[k]||((...args)=>{for(const a of args)if(typeof a==='number')assert(Number.isFinite(a))})});
function el(value=''){return {value,clientWidth:320,clientHeight:210,getContext:()=>cc,children:[],appendChild(b){this.children.push(b)},setAttribute(){}}}
for(const m of html.matchAll(/<[a-z]+ [^>]*?id="(\w+)"[^>]*?>/g))dom[m[1]]=el((m[0].match(/value="(.+?)"/)||[])[1]);
dom.shape.value='base';
const ctx={document:{getElementById:id=>dom[id],createElement:()=>el()},window:{devicePixelRatio:2,addEventListener(){}},console,assert};
const script=html.split('<script>')[1].split('</script>')[0];
vm.runInNewContext(data+script+`
assert.equal($('which').children.length,30);
$('last').onclick();assert.equal($('rank').value,1000);$('next').onclick();assert.equal($('rank').value,1000);
$('markers').onclick();assert.equal($('ref').textContent,'Hidden');$('markers').onclick();
$('close').onclick();$('worst').onclick();$('back').onclick();$('all').onclick();
const max=Math.max(...D.height.map(x=>Math.abs(signal(x[1])-x[3])));
assert(max<2e-10);
for (const i of [0,7,14,29]){
 $('which').value=i;$('shape').value='base';$('match').onclick();
 assert(+$('amp').textContent<1e-8);
 assert(Math.abs(+$('pos').textContent-D.height[i][0])<1e-6);
 $('none').onclick();assert.equal($('pos').textContent,'No dip');
 for(const s of ['up','down']){$('shape').value=s;$('low').onclick();$('high').onclick();$('match').onclick()}
}
console.log('All viewer checks passed. Maximum amplitude difference',max);
`,ctx)
