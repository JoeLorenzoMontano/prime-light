// Offline chart logic test. A minimal DOM records the table, SVG and button states.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const read = name => fs.readFileSync(path.join(__dirname, name), 'utf8');
const root = '../../../../';
const html = read(root+'primepaths.html');
const results = read('results.csv').trim().split('\n').slice(1).map(r=>r.split(','));
const buttons = [...html.matchAll(/data-size="(\d+)"/g)].map(([,size]) => ({
  dataset:{size},
  addEventListener(event,fn) { this[event] = fn; },
  setAttribute(key,value) { this[key] = value; }
}));
const choices = html.split('id="hit-band"')[1].split('</select>')[0];
const groups = [...choices.matchAll(/value="(all|\d+)"/g)].map(m=>m[1]);
assert.deepEqual(buttons.map(b=>b.dataset.size),['2','6','10']);
assert.deepEqual(groups,['all','12','18','23','26']);
const band = { value:groups[0], addEventListener(event,fn){ this[event]=fn; } };
const plot = {}, summary = {};
const table = {
  replaceChildren() { this.rows=[]; },
  insertRow() {
    const cells=[];
    this.rows.push(cells);
    return {insertCell() {const cell={}; cells.push(cell); return cell;}};
  }
};
const panel = {
  querySelectorAll(q) {assert.equal(q,'#hit-size button'); return buttons;},
  querySelector(q) {return {'#hit-band':band,'#hit-plot':plot,'#hit-explain':summary,tbody:table}[q];}
};
const document = { getElementById(id) {assert.equal(id,'first-hit'); return panel;} };
vm.runInNewContext(read(root+'first-hit-data.js')+'\n'+read(root+'first-hit.js'), {document});
assert.match(summary.textContent,/1,136 of 2,304 scales for 10 primes/);
for(const button of buttons) {
  button.click();
  for(const b of buttons) assert.equal(b['aria-pressed'],String(b===button));
  for(const j of groups) {
    band.value=j;
    band.change();
    const rows=results.filter(r=>r[0]===j&&r[1]===button.dataset.size&&r[2]==='integrated');
    assert.equal(rows.length,4);
    assert.equal(table.rows.length,4);
    const dots=[...plot.innerHTML.matchAll(/<circle cx="([^"]+)" cy="([^"]+)"/g)];
    assert.equal(dots.length,4);
    for(const [i,r] of rows.entries()) {
      const [x,n,obs,exp]=[+r[3],+r[5],+r[6],+r[7]];
      const pct=v=>(100*v/n).toFixed(1)+'%';
      assert.deepEqual(table.rows[i].map(c=>c.textContent),
        [x+'×',obs.toLocaleString('en-US'),pct(obs),pct(exp)]);
      assert.equal(+dots[i][1],50+201*x);
      assert.ok(Math.abs(+dots[i][2]-(193-174*obs/n))<1e-9);
    }
  }
}
console.log('All 15 chart selections match the 60 integrated rows.');
