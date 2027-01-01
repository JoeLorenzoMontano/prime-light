'use strict';
const $=id=>document.getElementById(id);
const fmt=n=>n.toLocaleString('en-US');
const groupWeights={
  4:[1,3,5,6,5,3,1],
  5:[1,4,10,19,29,37,40,37,29,19,10,4,1]
};
const wide=[1,5,15,33,58,85,106,114,106,85,58,33,15,5,1];
const settings=[24007,143371,42843553,347,13938803];
const tau=Math.PI*2;
function prime(n){
 if(n<2)return false;
 for(let j=2;j*j<=n;j++)if(n%j===0)return false;
 return true
}
function total(x,w,i){return w.reduce((sum,c,k)=>sum+c*x[i+k],0)}
// States encode every possible prefix. Each equation forces one binary suffix bit.
function solve(w,measurements,mod=0){
 const d=w.length-1, size=2**d;
 const scores=Array.from({length:size},(_,s)=>w.slice(0,d).reduce((v,h,i)=>v+h*((s>>(d-i-1))&1),0));
 let pool=scores.map((_,i)=>i), counts=[size];
 for(const y of measurements){
  let next=[];
  for(const s of pool){
   const b=mod?((y-scores[s])%mod+mod)%mod:y-scores[s];
   if(b===0||b===1)next.push((2*s+b)&(size-1))
  }
  pool=next;counts.push(pool.length)
 }
 return counts
}
function model(entry){
 const [a,m,ways]=entry, w=groupWeights[m], L=7*m, end=L-w.length+1;
 const truth=Array.from({length:L},(_,i)=>+prime(a+60*i));
 const vals=Array.from({length:end},(_,i)=>total(truth,w,i));
 const vacant=Array.from({length:m-1},(_,i)=>i).filter(k=>truth.every((v,i)=>!v||i%m!==k));
 const counts=solve(w,vals), mod=m===5?17:7, wrapped=solve(w,vals,mod);
 if(wrapped[end]!==1||ways!==vacant.length+1||counts[end-1]!==ways||counts[end]!==1)throw Error('Invalid progression data');
 return {a,m,ways,w,L,end,truth,vals,vacant,counts,mod,wrapped}
}
function alternative(s,k){
 const empty=s.vacant[k];
 if(empty===undefined)return s.truth.slice();
 return s.truth.map((v,i)=>v+Number(i%s.m===empty)-Number(i%s.m===s.m-1))
}
let state, read, rolled=false, swap=0, alt=0, timer, active=-1;
function pos(i,r,l){const t=i*tau/l-Math.PI/2;return [300+r*Math.cos(t),300+r*Math.sin(t)]}
function paint(){
 const c=$('sky'),ctx=c.getContext('2d'),{m,L,truth}=state;

 const phase=read*tau/L;
 ctx.setTransform(c.width/600,0,0,c.height/600,0,0);
 ctx.clearRect(0,0,600,600);
 ctx.save();ctx.translate(300,300);
 const haze=ctx.createRadialGradient(0,0,34,0,0,295);
 haze.addColorStop(0,'#0a102100');haze.addColorStop(.45,'#1d274980');haze.addColorStop(.76,'#17274f55');haze.addColorStop(1,'#0a152400');
 ctx.fillStyle=haze;ctx.fillRect(-300,-300,600,600);
 ctx.globalCompositeOperation='lighter';
 // Curves show the grouping period, not measured physical waveforms.
 const color=ctx.createLinearGradient(-170,-120,150,146);
 color.addColorStop(0,'#45e7ef');color.addColorStop(.46,'#657bf5');color.addColorStop(.86,'#c688ff');color.addColorStop(1,'#f4a8d9');
 ctx.strokeStyle=color;
 for(let k=0;k<72;k++){
  const q=k/71;ctx.beginPath();
  for(let j=0;j<=510;j++){
   const a=j*tau/510;
   const r=141+(32+17*q)*Math.cos(m*a+phase+q*3.45)+12*Math.sin(2*m*a-q*3+phase)+8*Math.sin(3*a+q*tau);
   const x=r*Math.cos(a),y=r*Math.sin(a);
   if(!j)ctx.moveTo(x,y);else ctx.lineTo(x,y)
  }
  ctx.globalAlpha=.135+q*.1;ctx.lineWidth=.65;ctx.stroke()
 }
 ctx.globalAlpha=.5;
 let seed=297;
 function rand(){seed=(seed*48271)%2147483647;return seed/2147483647}
 for(let k=0;k<490;k++){
  const a=tau*rand(), r=90+207*rand();
  ctx.fillStyle=k%4?'#998ad8':'#98f9ee';ctx.globalAlpha=.06+rand()*.5;
  ctx.beginPath();ctx.arc(Math.cos(a)*r,Math.sin(a)*r,rand()*.95+.14,0,tau);ctx.fill()
 }
 ctx.globalAlpha=1;
 for(let i=0;i<L;i++)if(truth[i]&&i<read+state.w.length-1){
  const angle=tau*i/L-Math.PI/2,x=243*Math.cos(angle),y=243*Math.sin(angle);
  const g=ctx.createRadialGradient(x,y,0,x,y,29);
  g.addColorStop(0,'#4dffdb8c');g.addColorStop(1,'#12e8dd00');ctx.fillStyle=g;ctx.fillRect(x-30,y-30,60,60)
 }
 ctx.restore()
}
function inspect(i){
 if(i<0)return;
 const s=state;
 active=i;
 const known=i<read+s.w.length-1;
 $('inspect').textContent=fmt(s.a+60*i)+'  ·  '+(known?(s.truth[i]?'Prime':'Composite')+(s.ways>1&&read<s.end&&s.truth[i]!==alternative(s,alt)[i]?'  ·  Different labels':''):'Outside this reading')
}
function orbits(){
 const s=state, phase=read+s.w.length-1, solved=s.counts[read]===1;
 const altBits=alternative(s,alt);
 let svg='';
 for(const r of [207,243,271])svg+='<circle cx="300" cy="300" r="'+r+'" fill="none" stroke="#40506e" opacity="'+(r===271?.48:.85)+'"/>';
 for(let i=0;i<140;i++){
  const p=pos(i,268,140),q=pos(i,i%5===0?278:272,140);
  svg+='<path stroke="#839ac6" opacity="'+(i%5?.34:.8)+'" d="M'+p+'L'+q+'"/>'
 }
 for(let i=0;i<s.L;i++){
  const [x,y]=pos(i,243,s.L), [u,v]=pos(i,207,s.L);
  const known=i<phase, hasAlt=!solved&&s.ways>1, diff=known&&hasAlt&&s.truth[i]!==altBits[i];
  const col=s.truth[i]&&known?'#65f8dd':'#101a2b';
  const [p,q]=pos(i,288,s.L);
  if(i%s.m===s.m-1)svg+='<text text-anchor="middle" dominant-baseline="middle" x="'+p+'" y="'+q+'">'+(i+1)+'</text>';
  svg+='<g data-slot="'+i+'" class="spot"><title>'+fmt(s.a+60*i)+'</title><path d="M'+x+','+y+'L'+u+','+v+'" stroke="'+(diff?'#a393e0':'#425478')+'" stroke-width="'+(diff?1.7:1)+'" opacity="'+(known?.76:.18)+'"/>';
  svg+='<circle cx="'+u+'" cy="'+v+'" r="'+(hasAlt&&altBits[i]&&known?6.3:4.5)+'" fill="'+(hasAlt&&altBits[i]&&known?'#c7a7ff':'#101a2b')+'" stroke="'+(hasAlt?'#937ebc':'#435370')+'" opacity="'+(hasAlt&&known?1:.3)+'"/>';
  svg+='<circle cx="'+x+'" cy="'+y+'" r="'+(s.truth[i]&&known?8.4:5.6)+'" fill="'+col+'" stroke="'+(known?s.truth[i]?'#b7fff4':'#8295b8':'#384968')+'" stroke-width="1.3"/>';
  if(i===phase-1)svg+='<circle cx="'+x+'" cy="'+y+'" r="14" fill="none" stroke="#ffbd82" stroke-width="1.8"/>';
  svg+='<path d="M'+u+','+v+'L'+x+','+y+'" stroke="transparent" stroke-width="30" stroke-linecap="round"/></g>'
 }
 $('orbits').innerHTML=svg;
 $('orbits').setAttribute('aria-label',fmt(s.counts[read])+' patterns fit. The outer ring shows the true labels.'+(!solved&&s.ways>1?' The inner ring shows one compatible alternative.':''));
 $('ways').textContent=fmt(s.counts[read]);$('wayLabel').textContent=solved?'pattern fits':'patterns fit';
 $('ways').style.fontSize=s.counts[read]>999?'clamp(1.6rem,5vw,3rem)':'';
 $('ways').style.color=solved?'var(--teal)':'';
 $('otherKey').style.opacity=solved||s.ways===1?.4:1;
 $('inspect').textContent=phase+' positions   ·   '+fmt(s.a)+' to '+fmt(s.a+60*(phase-1));
 if(active>=0)inspect(active);
 paint()
}
function showWindow(){
 const s=state,k=+$('window').value;
 $('offset').textContent=(k+1)+' / '+s.end;
 $('sum').textContent='Total '+s.vals[k];
 $('bars').innerHTML=s.w.map((w,j)=>'<div class="'+(s.truth[k+j]?'hit':'')+'" title="'+fmt(s.a+60*(k+j))+'">'+w+'<i style="height:'+(6+95*w/Math.max(...s.w))+'px"></i></div>').join('');
 $('wrap').textContent=rolled?'Restore full totals':'Keep remainders only';
 $('wrapNote').textContent='The '+s.w.length+' weights can add up to '+s.w.reduce((a,b)=>a+b,0)+'. Set the counter to return to zero at '+s.mod+'. '+('These remainders still identify the full pattern.');
 const n=rolled?s.wrapped[k+1]:s.counts[k+1];
 $('wrapResult').textContent='Stored reading '+(rolled?s.vals[k]%s.mod:s.vals[k])+'  ·  '+fmt(n)+(n===1?' pattern fits':' patterns fit')+' through window '+(k+1)+'. At the end, '+(rolled?s.wrapped[s.end]:s.counts[s.end])+' pattern fits.';
 $('weightnote').textContent='From '+fmt(s.a+60*k)+' through '+fmt(s.a+60*(k+s.w.length-1))+'. The weights in each repeating column add to '+s.w.reduce((a,b)=>a+b,0)/s.m+'. Exchanging a fully lit column with an empty one leaves a full window unchanged.'
}
function board(){
 const s=state, added=read===s.end;
 const length=s.L-(added?0:1), m=s.m, slots=swap?alternative(s,swap-1):s.truth;
 $('matrix').style.gridTemplateColumns='repeat('+m+',minmax(0,1fr))';
 const digits=String(s.a+2040).length;
 $('matrix').innerHTML=slots.slice(0,length).map((v,i)=>{
  const n=s.a+60*i,label=fmt(n)+(v?' marked prime':' marked composite');
  const cl=(v?'lit ':'')+(swap&&s.truth[i]!==v?'candidate ':'')+(i===s.L-1?'last':(!added&&i%m!==(swap?s.vacant[swap-1]:m-1)&&(s.vacant.includes(i%m)||i%m===m-1)?'vacant':''));
  return '<button class="'+cl+'" data-slot="'+i+'" title="'+label+'" aria-label="'+label+'">'+(digits>5?'+'+(60*i):n)+'</button>'
 }).join('')+(added?'':'<button class="last" id="addcell" aria-label="Include last position">+</button>');
 $('boardtitle').textContent=swap?'Alternative '+swap:'Actual primes';
 $('matrixinfo').textContent=(digits>5?'Offsets from '+fmt(s.a)+'. ':'')+'Select a cell to check its true value. '+(added?'The last slot is a multiple of 7.':s.ways>1?'Dashed borders mark the empty columns.':'');
 $('swap').disabled=added||s.ways===1;
 $('swap').textContent=swap===s.ways-1&&swap?'Show actual':'Swap columns';
 $('gap').textContent=m*60;$('empty').textContent=s.vacant.length;$('poss').textContent=added?1:s.ways;
 $('ruleTitle').textContent=added?'The missing slot matters':s.ways===1?'Why only one fit?':'How can '+s.ways+' answers fit?';
 $('rule').textContent=added?'The last column now includes '+fmt(s.a+60*(s.L-1))+', a multiple of 7. The six primes cannot fill that column anymore.':s.ways===1?'The last column is full of primes. Every other column already has at least one prime, so there is nowhere to move the full column.':swap?'The purple marks fill a previously empty column. The six original prime marks are off. Every complete window still gives the original total.':'The last column is full of primes. Turn off those six marks and light all seven slots in an empty column. The weights in each column add to the same amount in every complete window.';
 $('last').textContent='Reading '+(added?s.end:s.end-1);
 $('score').textContent=s.vals[s.end-(added?1:2)];
 const last=s.vals[s.end-1];
 $('why').textContent=added?(s.ways>1?'Every competing pattern would give '+(last+1)+' or '+(last+2)+'. Only the real pattern gives '+last+'.':'The previous readings were already enough to resolve this example.'):'This grid compares the last two stages, independent of the playback above.';
 $('extend').textContent=added?'Remove the last number':'Add the last number';
 $('window').max=s.end-1;$('window').value=s.end-(added?1:2);showWindow()
}
function update(){
 const s=state, done=read===s.end;
 $('progress').value=read;
 $('fraction').textContent=read+' / '+s.end;
 $('ticks').innerHTML=Array.from({length:s.end},(_,i)=>'<i class="'+(i<read?'done ':'')+(i===read-1?'here':'')+'"></i>').join('');
 $('take').textContent=done?'Undo last reading':'Take reading '+(read+1);
 $('outcome').textContent=done?(s.ways>1?'Only one pattern fits. The last total of '+s.vals[read-1]+' rules out every alternative.':'One pattern fits. This example was already unique.'):(read===0?'Start with every possible set of '+(s.w.length-1)+' prime or composite labels.':'Reading '+read+' gives '+s.vals[read-1]+'. '+fmt(s.counts[read])+(s.counts[read]===1?' pattern remains.':' patterns still fit.'));
 if(done)swap=0;
 orbits();board()
}
function pause(){
 clearInterval(timer);timer=null;$('playText').textContent='Play from start'
}
function choose(i){
 pause();state=model(CASES[i]);read=state.end-1;active=-1;alt=0;swap=0;
 const s=state;
 $('prevcase').disabled=i===0;$('nextcase').disabled=i===CASES.length-1;
 $('catalog').value=i;$('rank').textContent=fmt(i+1)+' / 5,020';
 $('progress').max=s.end;$('first').textContent=fmt(s.a);$('nth').textContent=s.m===5?'fifth':'fourth';
 $('ord').textContent=s.end===23?'23rd':'22nd';
 $('story').textContent=s.ways===1?'Six primes in a perfect rhythm, but only one pattern fits. Explore why these measurements are enough.':['','','Two','Three','Four','Five'][s.ways]+' different prime patterns fit the same '+(s.end-1)+' measurements. Take one more to see which survives.';
 document.querySelectorAll('[data-case]').forEach(b=>b.setAttribute('aria-pressed',String(settings[+b.dataset.case]===s.a)));
 update()
}
function selectStart(a){choose(CASES.findIndex(row=>row[0]===a))}
$('progress').oninput=()=>{pause();read=+$('progress').value;update()};
$('take').onclick=()=>{pause();read+=read===state.end?-1:1;update()};
$('play').onclick=()=>{
 if(timer){pause();$('playText').textContent='Resume';return}
 if($('playText').textContent!=='Resume'||read===state.end)read=0;
 $('playText').textContent='Pause';update();
 timer=setInterval(()=>{read++;update();if(read>=state.end)pause()},380)
};
$('prevcase').onclick=()=>choose(Math.max(0,+$('catalog').value-1));
$('nextcase').onclick=()=>choose(Math.min(CASES.length-1,+$('catalog').value+1));
$('wrap').onclick=()=>{rolled=!rolled;showWindow()};
$('catalog').oninput=()=>choose(+$('catalog').value);
$('random').onclick=()=>choose((1+Number($('catalog').value)+Math.floor(Math.random()*(CASES.length-1)))%CASES.length);
document.querySelectorAll('[data-case]').forEach(b=>b.onclick=()=>selectStart(settings[+b.dataset.case]));
$('swap').onclick=()=>{pause();swap=(swap+1)%state.ways;alt=Math.max(0,swap-1);board();orbits()};
$('extend').onclick=()=>{pause();read=state.end-(read===state.end?1:0);update()};
$('matrix').onclick=e=>{
 if(e.target.id==='addcell'){$('extend').click();return}
 const i=+e.target.dataset.slot;if(!Number.isInteger(i))return;
 const n=state.a+60*i, p=state.truth[i];
 let f=2;if(!p)while(n%f)f++;
 $('matrixinfo').textContent=fmt(n)+(p?' is prime. ':' = '+fmt(f)+' × '+fmt(n/f)+'. ')+(swap&&alternative(state,swap-1)[i]!==p?'This alternative labels it incorrectly.':'The displayed label agrees.');
 inspect(i)
};
$('window').oninput=showWindow;
$('orbits').onpointerover=$('orbits').onclick=e=>{const el=e.target.closest('[data-slot]');if(el)inspect(+el.dataset.slot)};
$('orbits').onpointerleave=()=>{active=-1};
let trace=[];
function drawTrace(){
 const row=WAVES[+$('residue').value], [a,str,v]=row, bits=Array.from(str,Number), j=+$('measure').value;
 trace=v.map((x,i)=>x/1e8-total(bits,wide,i));
 let svg='', y=d=>110-d*46, x=i=>30+495*i/285;
 svg+='<rect x="30" y="87" width="495" height="46" fill="#62efda10"/>';
 for(const t of [-2,-1,0,1,2]){
  svg+='<path d="M30 '+y(t)+'H525" stroke="#35435b"/><text x="20" y="'+(y(t)+5)+'" text-anchor="end" font-size="15" fill="#aebdd8">'+t+'</text>'
 }
 for(const v of [-.5,.5])svg+='<path d="M30 '+y(v)+'H525" stroke="#e6a876" stroke-dasharray="5 5" opacity=".7"/>';
 svg+='<path fill="none" stroke="#6cedd7" stroke-width="1.4" d="'+trace.map((d,i)=>(i?'L':'M')+x(i)+' '+y(d)).join('')+'"/>';
 trace.forEach((d,i)=>{if(Math.abs(d)>=.5)svg+='<circle cx="'+x(i)+'" cy="'+y(d)+'" r="3" fill="#ffba7f"/>'});
 svg+='<path stroke="white" d="M'+x(j)+' 6V215"/><circle cx="'+x(j)+'" cy="'+y(trace[j])+'" r="5" fill="#101726" stroke="#fff" stroke-width="2"/>';
 $('plot').innerHTML=svg;
 $('number').textContent='Center '+fmt(60000+a+(7+j)*60);
 $('dist').textContent='Error '+(trace[j]>=0?'+':'')+trace[j].toFixed(4);
 $('trace').textContent=trace.filter(d=>Math.abs(d)>=.5).length+' of 286 readings miss the rounding limit of ±0.5 (orange). This one reads '+(v[j]/1e8).toFixed(4)+' for a true total of '+total(bits,wide,j)+'.'
}
$('residue').innerHTML=WAVES.map(([a],i)=>'<option value="'+i+'">Start '+fmt(60000+a)+'</option>').join('');
$('residue').value=WAVES.length-1;$('residue').onchange=drawTrace;
$('measure').oninput=drawTrace;
$('plot').onclick=e=>{const b=$('plot').getBoundingClientRect();$('measure').value=Math.round(((e.clientX-b.left)*540/b.width-30)*285/495);drawTrace()};
function noise(){
 const n=+$('noiselevel').value, base=WAVES[15][2][0], t=base+n, tied=t===21350000000;
 $('delta').textContent='+'+(n/1e8).toFixed(8);$('actual').textContent=(t/1e8).toFixed(8);
 $('marker').style.left=((t-21300000000)/1e6)+'%';
 $('decision').textContent=tied?'Tie. Both patterns are exactly 0.5 away.':t<21350000000?'The correct label wins. The total is closer to 213.':'The flipped label wins this comparison. The total is closer to 214.'
}
$('noiselevel').oninput=noise;
$('tie').onclick=()=>{$('noiselevel').value=9261777;noise()};
$('quiet').onclick=()=>{$('noiselevel').value=0;noise()};
selectStart(24007);drawTrace();noise()

// The 18-state counterexample is a different progression from the ring.
const witness=Array.from({length:35},(_,j)=>+prime(13489+60*j));
const truthTotals=Array.from({length:23},(_,j)=>total(witness,groupWeights[5],j));
function counter(k){
 const counts=solve(groupWeights[5],truthTotals,k);
 $('mod17').setAttribute('aria-pressed',String(k===17));
 $('mod18').setAttribute('aria-pressed',String(k===18));
 $('residues').innerHTML=truthTotals.map((x,i)=>'<span title="Reading '+(i+1)+' was '+x+'">'+x%k+'</span>').join('');
 $('effect').textContent=counts[23]+(counts[23]===1?' pattern matches. The 17-state counter keeps enough information for every such start.':' patterns match. With 18 states, an alternative fits all 23 remainders. Differences divisible by 18 disappear.')
}
$('mod17').onclick=()=>counter(17);$('mod18').onclick=()=>counter(18);counter(17)
