'use strict';
const primeCheck=typeof module==='undefined'?gridPrime:require('./occupancy.js').gridPrime;
const examples=[
  {pair:[78066127929919n,78066144330121n],path:'555',tip:'All 14 dots are prime. Try one more five, or reset and build the path yourself.'},
  {pair:[6544978065889n,6544989116383n],path:'75',tip:'Six primes, then four. Undo once and compare the two possible second stretches.'},
  {pair:[479851425045829n,479851549472803n],path:'77',tip:'Two full rows of six primes. Try a third seven to find out where this pair stops.'}
];
const gapBounds=[18,18,78,78,78,390,2028,19344,89466];
function stretch(pair,scale){
  if(![5,7].includes(scale))throw new RangeError('Choose 5 or 7');
  const [p,q]=pair,m=BigInt(scale),row=[];
  for(let i=1n;i<m;i++)row.push(m*m*p+m*i*(q-p-12n)+12n*i*i);
  return row;
}
function trace(pair,path){
  const rows=[];
  let values=pair;
  for(const step of '0'+path){
    const scale=Number(step);
    if(rows.length){
      const last=rows[rows.length-1];
      if(!last.ok)throw new Error('Incomplete previous row');
      const j=values.length/2;
      values=stretch(values.slice(j-1,j+1),scale);
    }
    const flags=values.map(primeCheck);
    rows.push({values,flags,scale,ok:flags.every(Boolean)});
  }
  return rows;
}
if(typeof module!=='undefined')module.exports={examples,trace,stretch,gapBounds};
if(typeof document!=='undefined'){
  const $=id=>document.getElementById(id),fmt=n=>n.toLocaleString('en-US');
  const choices=document.querySelectorAll('[data-example]');
  let index=0,path=examples[0].path;
  function render(){
    const selected=examples[index],rows=trace(selected.pair,path),last=rows[rows.length-1];
    const blocked=path.endsWith('7')&&path.includes('5');
    choices.forEach((el,i)=>el.setAttribute('aria-pressed',String(index===i)));
    $('tip').textContent=path===selected.path?selected.tip:
      !last.ok?'Select an example to replay its successful stretches, or undo the last round to try a different step.':
      'To replay this example from the start, choose '+[...selected.path].map(m=>m+'×').join(' then ')+'.';
    $('score').textContent=rows.reduce((n,r)=>n+r.flags.filter(Boolean).length,0)+' primes';
    $('trail').replaceChildren();
    let active;
    function inspect(button,row,i,r){
      if(active)active.setAttribute('aria-pressed','false');
      active=button;
      button.setAttribute('aria-pressed','true');
      const n=row.values[i],label=r?'Round '+r:'Start';
      const info=row.flags[i]?'Prime':n%25n===0n?'Composite · 25 × '+fmt(n/25n):'Composite';
      const value=document.createElement('strong');
      value.textContent=fmt(n);
      $('reading').replaceChildren(value, label+' · Dot '+(i+1)+' · '+info);
    }
    rows.forEach((row,r)=>{
      const el=document.createElement('div');
      el.className='layer';
      const name=document.createElement('span');
      name.textContent=r?row.scale+'×':'Start';
      const strip=document.createElement('div');
      strip.className='strip';
      row.values.forEach((n,i)=>{
        const prime=row.flags[i],mid=row.ok&&Math.abs(i-(row.values.length-1)/2)<1;
        const btn=document.createElement('button');
        btn.className='dot'+(mid?' keep':'')+(prime?'':' fail');
        btn.setAttribute('aria-pressed','false');
        btn.setAttribute('aria-label',(r?'Round '+r:'Start')+', dot '+(i+1)+', '+fmt(n)+(prime?', prime':', composite')+(mid?', keep':''));
        btn.title=fmt(n);
        const icon=document.createElement('span');
        icon.textContent=prime?'':'×';
        btn.append(icon);
        btn.onclick=()=>inspect(btn,row,i,r);
        strip.append(btn);
        if(row===last&&i===(row.ok?row.values.length/2-1:row.flags.indexOf(false)))inspect(btn,row,i,r);
      });
      el.append(name,strip);
      $('trail').append(el);
    });
    $('five').disabled=$('seven').disabled=!last.ok;
    $('back').disabled=$('reset').disabled=!path;
    $('status').textContent=blocked?'The switch is blocked. Inspect the two outer dots in the last row. Both are divisible by 25.':
      !last.ok?last.flags.filter(Boolean).length+' of '+last.values.length+' new dots are prime. A single composite ends the path. Undo to try again.':
      !path?'Choose a stretch. The fivefold step creates four dots and the sevenfold step creates six.':
      'Round '+path.length+' complete. The middle pair is '+fmt(last.values[last.values.length/2]-last.values[last.values.length/2-1])+' apart. Tap any dot to see its value.';
  }
  choices.forEach((button,i)=>button.onclick=()=>{index=i;path=examples[i].path;render();});
  $('five').onclick=()=>{path+='5';render();};
  $('seven').onclick=()=>{path+='7';render();};
  $('back').onclick=()=>{path=path.slice(0,-1);render();};
  $('reset').onclick=()=>{path='';render();};
  function depth(){
    const n=Number($('depth').value);
    $('rounds').textContent=n;
    $('gap').textContent=fmt(gapBounds[n-1]);
    $('slots').textContent=2+6*n;
    $('depth').setAttribute('aria-valuetext',n+' rounds, gap at least '+fmt(gapBounds[n-1])+', requiring '+(2+6*n)+' primes');
    $('bars').replaceChildren(...gapBounds.map((g,i)=>{
      const bar=document.createElement('span');
      bar.style.height=(100*Math.log(g)/Math.log(gapBounds[8]))+'%';
      if(i===n-1)bar.className='chosen';
      return bar;
    }));
  }
  $('depth').oninput=depth;
  depth();
  render();
}
