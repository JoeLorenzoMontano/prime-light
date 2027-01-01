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
// Two examples deliberately chosen to compare center and side edges.
const branchSeeds={5:[78066127929919n,78066144330121n],7:[51111694799881n,51111727695493n]};
function compareEdges(scale,left){
  if(![5,7].includes(scale)||!Number.isInteger(left)||left<1||left>scale-2)throw new RangeError('Bad edge');
  const start=stretch(branchSeeds[scale],scale),pair=start.slice(left-1,left+1);
  const options=[5,7].map(m=>{
    const nums=stretch(pair,m);
    return {m,nums,flags:nums.map(primeCheck)};
  });
  return {start,pair,options};
}
if(typeof module!=='undefined')Object.assign(module.exports,{compareEdges,branchSeeds});
if(typeof document!=='undefined'){
  const get=id=>document.getElementById(id),fmt=n=>n.toLocaleString('en-US');
  let scale=5,left=1;
  function pick(m,k){
    scale=m;left=k;
    const {start,options}=compareEdges(m,k);
    const mid=k===(m-1)/2;
    get('firstCount').textContent=start.length+' primes';
    get('startFive').setAttribute('aria-pressed',String(m===5));
    get('startSeven').setAttribute('aria-pressed',String(m===7));
    get('parents').textContent='Start at '+branchSeeds[m].map(fmt).join(' and ')+'.';
    const picker=get('pairPicker');
    if(picker.children.length!==m-1){
      picker.replaceChildren(...start.map((n,i)=>{
        const button=document.createElement('button');
        button.textContent=i+1;
        button.title=fmt(n);
        const j=Math.min(i+1,m-2);
        button.setAttribute('aria-label','Dot '+(i+1)+', '+fmt(n)+'. Choose dots '+j+' and '+(j+1));
        button.onclick=()=>pick(m,j);
        return button;
      }));
    }
    Array.from(picker.children).forEach((btn,i)=>btn.setAttribute('aria-pressed',String(i===k-1||i===k)));
    get('prevPair').disabled=k===1;
    get('nextPair').disabled=k===m-2;
    get('selectedPair').textContent='Dots '+k+' & '+(k+1)+(mid?' · middle':' · side');
    for(const {m:n,nums,flags} of options){
      const mark=get('new'+n);
      mark.replaceChildren(...nums.map((v,i)=>{
        const dot=document.createElement('i');
        dot.textContent=flags[i]?'●':'×';
        if(!flags[i])dot.className='cross';
        dot.title=fmt(v)+(flags[i]?' · prime':' · composite');
        dot.setAttribute('aria-label',dot.title);
        return dot;
      }));
      const count=get('count'+n);
      count.textContent=flags.filter(Boolean).length+' of '+flags.length;
      count.classList.toggle('perfect',flags.every(Boolean));
    }
    const notes=[];
    if(mid)notes.push(options[0].flags.every(Boolean)?'All four 5× dots are prime.':'No dot is divisible by 7, but other factors block this 5× row.');
    else notes.push('At 5×, dot '+(1+options[0].nums.findIndex(v=>v%7n===0n))+' is divisible by 7.');
    if(m===5)notes.push('At 7×, '+(mid?'dots 1 and 6 are':'dot '+(1+options[1].nums.findIndex(v=>v%25n===0n))+' is')+' divisible by 25.');
    else if(options[1].flags.every(Boolean))notes.push('All six 7× dots are prime. This side pair works!');
    else notes.push('Try dots 2 and 3 for another full 7× row.');
    get('reason').textContent=notes.join(' ');
  }
  get('startFive').onclick=()=>pick(5,1);
  get('startSeven').onclick=()=>pick(7,3);
  get('prevPair').onclick=()=>pick(scale,left-1);
  get('nextPair').onclick=()=>pick(scale,left+1);
  pick(5,1);
}
