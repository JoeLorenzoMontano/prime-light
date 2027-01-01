'use strict';
const primality=typeof module==='undefined'?gridPrime:require('./occupancy.js').gridPrime;
function point(m,i){
  const a=m*1369762+3*i,b=m*3697935+i;
  const n=BigInt(a)**2n+3n*BigInt(b)**2n;
  return {m,i,a,b,n,h:(m===5?-2:2)*a};
}
function pairValues(m,ex){
  const [d,v]=ex,p=BigInt(v);
  return [p,p+6n*BigInt(d),...Array.from({length:m-1},(_,j)=>{
    const i=j+1;
    return BigInt(m*m)*p+BigInt(6*m*i*(d-2)+12*i*i);
  })];
}
function chainRows(){
  const start=[479851425045829n,479851549472803n];
  const expand=([p,q])=>Array.from({length:6},(_,i)=>{
    const j=BigInt(i+1);
    return 49n*p+7n*j*(q-p-12n)+12n*j*j;
  });
  const first=expand(start);
  const second=expand(first.slice(2,4));
  return [start,first,second,expand(second.slice(2,4))];
}
const places=[[1,0],[1,1],[5,1],[5,2],[5,3],[5,4],[7,1],[7,2],[7,3],[7,4],[7,5],[7,6]];
if(typeof module!=='undefined')module.exports={point,pairValues,places,chainRows};
if(typeof document!=='undefined'){
  const $=id=>document.getElementById(id),fmt=n=>n.toLocaleString('en-US');
  const put=(key,txt)=>{$(key).textContent=txt;};
  const make=(tag,txt)=>{const n=document.createElement(tag);n.textContent=txt;return n;};
  const press=(key,v)=>document.querySelectorAll('[data-'+key+']').forEach(
    b=>b.setAttribute('aria-pressed',String(+b.dataset[key]===v)));
  let pos=0,record;
  function select(k){
    pos=(k+12)%12;
    const {m,i,n,a,b,h}=point(...places[pos]);
    put('where',m===1?'Original '+(i?'right':'left'):m+'×  ·  Position '+i);
    put('number',fmt(n));
    put('xy','('+fmt(a)+', '+fmt(b)+')');put('rem',n%42n);
    put('wave',fmt(h));press('prime',pos);
  }
  function balance(i){
    const a=point(5,i),b=point(7,i+1);
    put('left',fmt(a.h));put('right',fmt(b.h));put('sum','= '+fmt(a.h+b.h));
    press('match',i);
    document.querySelectorAll('[data-prime]').forEach(el=>{
      const k=Number(el.dataset.prime);
      el.classList.toggle('linked',k===i+1||k===i+6);
    });
  }
  for(let i=1;i<=4;i++){
    const b=make('button','Pair '+i);b.dataset.match=i;
    b.onclick=()=>{balance(i);select(i+1);};$('matches').append(b);
  }
  for(const m of [1,5,7]){
    const row=make('div','');row.className='segment';row.dataset.size=m;
    row.append(make('span',m+'×'));
    for(let i=0;i<=m;i++){
      const k=places.findIndex(([x,y])=>x===m&&y===i);
      const el=make(k<0?'span':'button',k<0?'◇':i+Number(m===1));
      el.style.gridColumn=String((7-m)/2+i+2);
      if(k>=0){
        el.dataset.prime=k;el.setAttribute('aria-label',m+'× prime '+fmt(point(m,i).n));
        el.onclick=()=>{
          select(k);
          if(m===5||m===7&&i>1&&i<6)balance(m===5?i:i-1);
        };
      }
      row.append(el);
    }
    $('diagram').append(row);
  }
  $('prev').onclick=()=>select(pos-1);$('next').onclick=()=>select(pos+1);
  $('verify').onclick=()=>{
    const values=places.map(a=>point(...a).n);
    put('status',values.every(primality)&&new Set(values).size===12?'12 distinct primes verified':'Check failed');
  };
  function factor(m){
    $('factor').value=m;press('factor',m);put('scaleLabel',m+'×');
    const row=$('dots');row.replaceChildren();
    const cells=Array.from({length:m-1},(_,j)=>point(m,j+1).n);
    const small=n=>[2n,3n,7n].find(p=>n%p===0n);
    function inspect(j){
      const n=cells[j],p=small(n);
      press('cell',j);
      $('testValue').replaceChildren(make('b',fmt(n)),make('span',p?'Divisible by '+p:primality(n)?'Prime':'Composite'));
    }
    cells.forEach((n,j)=>{
      const el=make('button',j+1);el.dataset.cell=j;
      el.className=primality(n)?'good':'bad';
      el.setAttribute('aria-label','Interior position '+(j+1)+(el.className==='good'?', prime':', composite'));
      el.onclick=()=>inspect(j);row.append(el);
    });
    inspect(Math.max(0,cells.findIndex(small)));
    put('why',m===7||m===5?'All interior numbers here are prime. That can happen at this scale.':
      m<7?'The first position must be divisible by 2 or 3 at this scale.':'At least one of the first seven positions must be divisible by 7.');
    $('factor').setAttribute('aria-valuetext',m+' times');
  }
  $('factor').oninput=e=>factor(+e.target.value);
  document.querySelectorAll('[data-factor]').forEach(b=>b.onclick=()=>factor(+b.dataset.factor));
  function sample(index){
    put('sampleId',(index+1)+' / '+record.examples.length);
    const list=$('examples');list.replaceChildren();
    const vals=pairValues(record.scale,record.examples[index]);
    vals.forEach((n,i)=>{
      const line=make('div','');
      line.append(make('span',i<2?'Start '+(i+1):'Interior '+(i-1)),make('b',fmt(n)));list.append(line);
    });
    put('sampleCheck','Gap between starting primes · '+fmt(vals[1]-vals[0]));
    $('audit').onclick=()=>put('sampleCheck',vals.every(primality)?'Verified all '+vals.length+' primes.':'Check failed');
  }
  function control(i){
    const r=record.screens[i];
    put('cutLabel',fmt(r.limit));$('cut').setAttribute('aria-valuetext',fmt(r.limit));
    put('remaining',fmt(r.parents));put('complete',fmt(record.prefix.at(-1)));
    put('reference',r.matched_reference.toFixed(2));
    put('controlText','Among '+fmt(r.controls)+' comparison pairs with at least one composite endpoint, '+fmt(r.control_hits)+' produced complete rows. The estimate above adjusts for how common each starting gap was in the prime group.');
  }
  function study(m){
    press('m',m);
    record=growthData.scales.find(r=>r.scale===m);
    const {prefix,expected,independent,examples}=record;
    put('expected',expected.at(-1).toFixed(2));put('observed',prefix.at(-1));
    put('pairs',fmt(prefix[0]));
    put('success','About 1 in '+fmt(Math.round(prefix[0]/prefix.at(-1)))+' starting pairs produced all '+(m-1)+' primes. A simple model treating the positions as independent forecast '+independent.toFixed(2)+' complete rows.');
    const body=$('prefix');body.replaceChildren();
    prefix.forEach((v,i)=>{
      if(!i)return;
      const row=make('tr','');
      for(const val of [i===m-1?'All '+i:'At least '+i,fmt(Math.round(expected[i])),fmt(v)])row.append(make('td',val));
      body.append(row);
    });
    $('sample').max=examples.length;$('sample').value=1;
    put('intro','Check the '+(m-1)+' interior numbers for small divisors. See how many pairs can be ruled out without losing a complete row.');
    sample(0);control(+$('cut').value);
  }
  document.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>study(+b.dataset.m));
  $('sample').oninput=e=>sample(+e.target.value-1);
  $('cut').oninput=e=>control(+e.target.value);
  const chain=chainRows();
  function depth(k){
    press('depth',k);
    put('chainText',['Two original primes. Choose First stretch to see the next six.',
      'Six primes. Positions 3 and 4 become the next starting pair.',
      'Six more primes. Use the middle two again for one last test.',
      'The pattern breaks. All six numbers are composite. The first is divisible by 109.'][k]);
    const list=$('chainList');list.replaceChildren();
    chain[k].forEach((n,i)=>{
      const row=make('div',''),middle=(k===1||k===2)&&(i===2||i===3);
      if(middle)row.className='picked';
      row.append(make('span',(i+1)+(middle?' · next pair':k===3?' · composite':'')),make('b',fmt(n)));list.append(row);
    });
  }
  document.querySelectorAll('[data-depth]').forEach(b=>b.onclick=()=>depth(+b.dataset.depth));
  $('chainVerify').onclick=()=>put('chainStatus',chain.slice(0,3).flat().every(primality)&&
    new Set(chain.slice(0,3).flat()).size===14&&chain[3].every(n=>!primality(n))?'14 primes, then 6 composites':'Check failed');
  depth(1);
  select(3);balance(2);factor(8);study(7);
}
