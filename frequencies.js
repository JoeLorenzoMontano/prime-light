'use strict';
const mod=(x,m)=>(x%m+m)%m;
const fmt=n=>n.toLocaleString('en-US');
const allowed=(n,m)=>(m===5?[2,3]:[3,5,6]).includes(n%m);
function isPrime(n){
  if(n<2) return false;
  for(let a=2;a*a<=n;a++) if(n%a===0) return false;
  return true;
}
function findRow(n){
  for(let b=1;3*b*b<n;b++){
    const a=Math.sqrt(n-3*b*b);
    if(!Number.isInteger(a)) continue;
    for(const [u,v] of [[0,2],[3,1],[3,-1]]) for(const k of [-3,-1,1,3]){
      if(mod(2*a-k*u,35)||mod(2*b-k*v,35))continue;
      const x=(2*a-k*u)/5,y=(2*b-k*v)/5;
      const at=(m,j)=>((m*x+j*u)**2+3*(m*y+j*v)**2)/4;
      return {a,b,parents:[at(1,-1),at(1,1)],row:[-3,-1,1,3].map(j=>at(5,j))};
    }
    return {a,b};
  }
}
function initLab({lines,examples,nearby}){
  const el=id=>document.getElementById(id);
  const colors=['#62efda','#a7caff','#b8a4ff','#ffbb82'];
  const names=['Riemann','Whole grid','5× signed','7× signed'];
  const buttons=id=>Array.from(el(id).querySelectorAll('button'));
  function activate(id,attr,n){
    buttons(id).forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset[attr])===n)));
  }
  const tracks=lines.slice(0,4);
  const tones=Array.from(new Set(tracks.flat())).sort((a,b)=>a-b);
  const presets=[lines[0][0],lines[4][1],lines[2][0],lines[3][0]];
  const percent=x=>(x-10)*2.5+'%';
  const range=el('tone');
  range.max=tones.length-1;
  el('spectra').innerHTML=tracks.map((xs,i)=>`<div class="strip" style="--c:${colors[i]}"><span>${names[i]}</span><small></small>${xs.map(x=>`<i data-x="${x}" style="left:${percent(x)}"></i>`).join('')}</div>`).join('')+'<div id="pointer"></div>';
  function tune(x){
    range.value=tones.indexOf(x);
    range.setAttribute('aria-valuetext',x.toFixed(6));
    el('height').textContent=x.toFixed(6);
    el('pointer').style.left=percent(x);
    const hits=[];
    el('spectra').querySelectorAll('.strip').forEach((track,i)=>{
      const match=tracks[i].includes(x);
      if(match) hits.push(names[i]);
      track.querySelector('small').textContent=match?'Match':'';
      track.querySelectorAll('i').forEach(t=>t.classList.toggle('hit',Number(t.dataset.x)===x));
    });
    activate('tune','at',presets.indexOf(x));
    const reason=lines[0].includes(x)?'One of the original Riemann heights. The full grid includes it because the zeta function is a factor.':
      lines[4].includes(x)?'These regular stripes repeat every π / log 2 ≈ 4.53. They come from choosing a rectangular subset of the triangular grid.':
      'This crossing belongs to the additional factors in the grid formula. It does not coincide with a Riemann height in this window.';
    el('meaning').textContent=hits.join(' + ')+'. '+reason;
  }
  range.oninput=()=>tune(tones[Number(range.value)]);
  buttons('tune').forEach(b=>b.onclick=()=>tune(presets[b.dataset.at]));
  el('spectra').querySelectorAll('.strip').forEach((t,i)=>t.onclick=e=>{
    const r=t.getBoundingClientRect(),x=10+40*(e.clientX-r.left)/r.width;
    tune(tracks[i].reduce((a,b)=>Math.abs(a-x)<Math.abs(b-x)?a:b));
  });
  tune(presets[0]);

  const slider=el('prime');
  slider.max=examples.length-1;
  function pick(index){
    const [n,z,f,s]=examples[index];
    slider.value=index;
    slider.setAttribute('aria-valuetext',fmt(n));
    activate('pick','p',n);
    el('primeValue').textContent=fmt(n);
    const signed=v=>(v<0?'−':'+')+Math.abs(v).toFixed(4);
    el('signals').innerHTML=`<div class="readout" style="--c:${colors[0]}"><span>Riemann</span><span>${signed(z)}</span><b>Reference</b><small>The same wave calculation using the original 1,000 heights.</small></div>`+
      [[5,f],[7,s]].map(([m,v],i)=>{
        const ok=allowed(n,m),guess=v<0;
        return `<div class="readout" style="--c:${colors[i+2]}"><span>${m}× signed</span><span>${signed(v)}</span><b class="${guess===ok?'':'miss'}">${guess===ok?'Correct':'Miss'} · ${guess?'Yes':'No'}</b><small>${fmt(n)} ÷ ${m} leaves ${n%m}. The dot ${ok?'fits':'does not fit'} a ${m}× stretch.</small></div>`;
      }).join('');
    const tried=examples.slice(0,index+1);
    const right=(m,i)=>tried.filter(a=>(a[i]<0)===allowed(a[0],m)).length;
    el('hits').textContent=`Through ${fmt(n)}, out of ${index+1} tested, 5× got ${right(5,2)} right and 7× got ${right(7,3)} right.`;
  }
  slider.oninput=()=>pick(Number(slider.value));
  buttons('pick').forEach(b=>b.onclick=()=>pick(examples.findIndex(a=>a[0]===Number(b.dataset.p))));
  pick(examples.findIndex(a=>a[0]===97));

  function story(n){
    activate('stories','n',n);
    const {a,b,parents,row}=findRow(n);
    let html=`<h3>${fmt(n)} = ${a}² + 3 × ${b}²</h3>`;
    if(!row) html+='<p>The dot fits a 5× stretch. But its position forces a multiple of 7 among the parents or interior dots. It fails the stricter test.</p>';
    else {
      html+=`<p>Stretch the edge joining <b>${parents.map(fmt).join(' and ')}</b> by five. Here are its four interior values.</p><div class="rowlist">${row.map(p=>`<div class="${isPrime(p)?p===n?'selected':'':'bad'}">${fmt(p)}<small>${isPrime(p)?p===n?'Selected':'Prime':'Composite'}</small></div>`).join('')}</div>`;
      html+=row.every(isPrime)?'<p>Both parents and all four dots are prime. Their remainders on division by 210 are 97, 73, 73 and 97.</p>':'<p>One dot spoils the row. The value 1,333 is 31 × 43. The position test alone cannot tell us that.</p>';
    }
    el('story').innerHTML=html;
  }
  buttons('stories').forEach(b=>b.onclick=()=>story(Number(b.dataset.n)));
  story(937);
  function depth(r){
    activate('rounds','depth',r);
    const data=[[2119097,353429,54490,228],[424028,14063,541,0],[84769,546,12,0]][r-1];
    const labels=['Remainder fits','Position fits','Also avoid 5, 11, 13, 17, 19','Entire path prime'];
    el('counts').innerHTML=data.map((v,i)=>`<div style="--c:${colors[i]}"><strong>${fmt(v)}</strong><small>${labels[i]}</small></div>`).join('');
    el('upper').innerHTML='A complete path requires <b>'+(4*r+2)+' simultaneous primes</b>. Our sieve bounds the count of such paths by a constant times x / (log x)<sup>'+(4*r+2)+'</sup> at this fixed depth.';
    el('law').textContent=`About 1 in ${(data[0]/data[1]).toFixed(2)} remainder matches passed the position test. The limiting prediction is 1 in ${6*5**(r-1)}, or 1 in ${fmt(72*25**(r-1))} of all grid primes. `+(r===1?'Those 228 dots form 57 complete rows.':'The search kept the middle pair after each stretch.');
  }
  buttons('rounds').forEach(b=>b.onclick=()=>depth(Number(b.dataset.depth)));
  depth(1);
  const parts=[...nearby,[1225,0]].sort((a,b)=>a[0]-b[0]);
  el('barsNear').innerHTML=parts.map(([n])=>`<div class="numberrow ${n===1225?'centered':''}"><span>${fmt(n)}</span><i></i><span></span></div>`).join('');
  function peak(all){
    let total=0;
    el('barsNear').querySelectorAll('.numberrow').forEach((r,i)=>{
      const val=all?parts[i][1]:0;
      total+=val;
      r.querySelector('i').style.setProperty('--size',100*val+'%');
      r.lastChild.textContent=val>0&&val<.00001?'<0.00001':val.toFixed(5);
    });
    el('total').textContent=total.toFixed(7);
    el('peakText').textContent=all?'Eight nearby primes explain the peak to within 0.0000004 of the measured score of 2.2805884.':'The center contributes zero. Only powers of a single prime contribute directly to this filter. This view isolates one term in the mathematical explanation.';
    buttons('peakView').forEach(b=>b.setAttribute('aria-pressed',String((b.dataset.view==='all')===all)));
  }
  buttons('peakView').forEach(b=>b.onclick=()=>peak(b.dataset.view==='all'));
  peak(true);
}
if(typeof document==='undefined') module.exports={allowed,isPrime,findRow};
else initLab(frequencyData);
