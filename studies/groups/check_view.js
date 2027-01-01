const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('assert');
const doc=fs.readFileSync(process.argv[2]||path.join(__dirname,'../../groups.html'),'utf8');
const scripts=[...doc.matchAll(/<script(?: src="([^"]+)")?>([\s\S]*?)<\/script>/g)].map(m=>m[1]?fs.readFileSync(path.join(__dirname,'../..',m[1]),'utf8'):m[2]);
const nodes={};
for(const m of doc.matchAll(/id="(\w+)"/g))nodes[m[1]]={value:'',style:{}};
nodes.rows.value=1;
const context={document:{getElementById:k=>nodes[k]},assert,console};
vm.runInNewContext(scripts.join('\n')+`
assert.equal(readings.length,8000);
assert.equal(options.length,7808);
assert.equal($('center').textContent,'40,529');
for(const r of new Set(readings.map(row=>row[0]%60))){
 const arr=sequence(r);
 assert.equal(arr.length,489);
 assert.equal(arr[0],4096);
 assert.equal(arr[488],1);
 assert(arr.every((n,i)=>i===0||n<=arr[i-1]))
}
for(let i of [0,20,2401,7755,7807]){
 $('index').value=i;$('index').oninput();
 assert.equal($('rounded').textContent,$('proposed').textContent);
 $('flip').onclick();assert.equal(Math.abs($('rounded').textContent-$('proposed').textContent),40);
 $('restore').onclick();$('solve').onclick();assert.equal($('remaining').textContent,'1');
 $('start').onclick();assert.equal($('remaining').textContent,'4,096');
 $('step').onclick();assert.equal($('used').textContent,'1 / 488')
}
$('example').onclick();
assert($('status').textContent.includes('is prime'));
assert($('status').textContent.includes('wrong side'));
assert(altBits.every(b=>b===0||b===1));
assert.equal(altBits.filter((b,i)=>b!==realBits[i]).length,13);
for(let i=0;i<22;i++)assert.equal(sumAt(realBits,i),sumAt(altBits,i));
assert.equal(sumAt(realBits,22),66);
assert.equal(sumAt(altBits.concat(0),22),67);
$('extend').onclick();assert($('verdict').textContent.includes('67 or 68'));
$('extend').onclick();assert($('verdict').textContent.includes('Both patterns'));
console.log('All 16 residue sequences, 7,808 centers and viewer controls passed.')
`,context);
