'use strict';
function pathCounts(depth, data) {
  const known=data.counts[depth-1];
  const [seven,both]=known||[[27,25,23][(depth-1)%3],5*depth+[17,21,19][depth%3]];
  return {seven,both,common:depth>=69?depth+1:null};
}
function primeSmall(n){
  if (!Number.isSafeInteger(n)||n<2) return false;
  if(n%2===0)return n===2;
  for(let j=3;j*j<=n;j+=2)if(n%j===0)return false;
  return true;
}
function inspect(example){
  const [a,b,c,d]=example.seed.map(BigInt),h=c*c+3n*d*d;
  const seen=new Set();
  let p=0n,q=0n;
  for(const [r,row] of example.rows.entries()){
    const M=5n**BigInt(r);
    for(const [i,str] of row.entries()){
      const n=BigInt(str),k=BigInt(2*i-(r?3:1)),j=BigInt(i+1);
      if(seen.has(str)||n!==(M*a-3n*d*k)**2n+3n*(M*b+c*k)**2n)return false;
      if(r&&n!==25n*p+5n*j*(q-p-12n*h)+12n*h*j*j)return false;
      if(!example.divisors.length&&!primeSmall(Number(n)))return false;
      if(r===4&&example.divisors.length&&n%BigInt(example.divisors[i])!==0n)return false;
      seen.add(str);
    }
    [p,q]=(r?row.slice(1):row).map(BigInt);
  }
  return seen.size===18&&h===BigInt(example.h)&&(!example.scalePrime||primeSmall(example.h));
}
function showLab(data){
  const get=id=>document.getElementById(id);
  const format=n=>n.toLocaleString('en-US');
  const activate=(el,active)=>el.setAttribute('aria-pressed',String(active));
  let index=0,dot=14;
  const edgeButtons=Array.from(get('edges').children);
  function light(up,focus=false){
    dot=(up+18)%18;
    const r=dot<2?0:1+Math.floor((dot-2)/4),slot=r?(dot-2)%4:dot;
    const example=data.examples[index],n=example.rows[r][slot],div=r===4?example.divisors[slot]:null;
    const label=(r?'Round '+r:'Parents')+' · Dot '+(slot+1);
    const text=div?'Composite. '+format(div)+' × '+format(BigInt(n)/BigInt(div))+' equals this value.':
      'Prime. '+(r===4?'This is a final interior dot.':!r?'The first stretch uses this pair.':slot===1||slot===2?'This dot continues into the next round.':'This dot is outside the middle pair.');
    get('dotResult').innerHTML='<span>'+label+'</span><b>'+format(BigInt(n))+'</b><p>'+text+'</p>';
    get('tree').querySelectorAll('button').forEach((b,i)=>{
      activate(b,i===dot);
      if(focus&&i===dot)b.focus();
    });
  }
  function choose(i){
    index=i;
    edgeButtons.forEach((b,j)=>activate(b,i===j));
    const ex=data.examples[i],short=ex.divisors.length>0;
    get('tree').textContent='';
    get('selectedTitle').textContent=edgeButtons[i].textContent+' · Four fives';
    get('primeCount').textContent=(short?'14':'18')+' of 18 prime';
    get('primeCount').style.color=short?'#ffab9e':'var(--teal)';
    get('scaleInfo').textContent=short?'Squared step length 12. Every fourth-round dot is composite.':
      'Squared step length 12 × '+format(ex.h)+'. '+(ex.scalePrime?'The multiplier is also prime.':'This multiplier is composite.');
    let j=0;
    ex.rows.forEach((row,r)=>{
      const rung=document.createElement('div');rung.className='rung';
      const axis=document.createElement('span');axis.className='axis';axis.textContent=r?'5× · '+r:'Start';
      const rail=document.createElement('div');rail.className='rail';
      row.forEach((n,k)=>{
        const value=j++,b=document.createElement('button');
        b.title=format(BigInt(n));
        b.setAttribute('aria-label',(r?'Round '+r:'Starting pair')+', dot '+(k+1)+', '+n);
        if(short&&r===4)b.className='failed';
        b.onclick=()=>light(value);
        b.onkeydown=e=>{
          if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
            e.preventDefault(); light(value+(e.key==='ArrowRight'?1:-1),true);
          }
        };
        rail.appendChild(b);
      });
      rung.append(axis,rail);get('tree').append(rung);
    });
    get('checkResult').textContent='Pick a dot to see its value. Positions are schematic, in row order.';
    get('verify').textContent=short?'Check divisors':'Check primes';
    light(14);
  }
  get('prev').onclick=()=>light(dot-1);
  get('next').onclick=()=>light(dot+1);
  get('verify').onclick=()=>{
    const ex=data.examples[index],pass=inspect(ex);
    get('checkResult').textContent=pass?(ex.divisors.length?'All 18 values match the geometry. The four divisors are exact. The first 14 primes have separate certificates on GitHub.':
      'All 18 values match both formulas. Trial division through each square root found no factors.'+(ex.scalePrime?' The step multiplier is prime too.':'')):'Check failed. Reload the page to refresh the data.';
  };
  edgeButtons.forEach((button,i)=>button.onclick=()=>choose(i));
  choose(0);
  const chart=get('chart'),slider=get('depth');
  const max=Math.max(...data.counts.slice(0,60).map(a=>a[1]));
  data.counts.slice(0,60).forEach((a,i)=>{
    const bar=document.createElement('button');
    bar.title=(i+1)+' rounds · '+format(a[1])+' pass';
    bar.setAttribute('aria-label',bar.title);
    bar.style.setProperty('--h',100*a[1]/max+'%');
    bar.onclick=()=>update(i+1);chart.appendChild(bar);
  });
  function update(L){
    const {seven,both,common}=pathCounts(L,data);
    const raw=2n*8n**BigInt(L-1);
    const before=L<=14?format(raw):'2 × 8<sup>'+(L-1)+'</sup>';
    slider.value=L;get('depthLabel').textContent=format(L);
    Array.from(chart.children).forEach((bar,j)=>activate(bar,j+1===L));
    Array.from(get('depths').children).forEach(b=>activate(b,b.textContent===format(L)));
    const lines=[['Before tests',before],['Routes passing',format(both)],['Of those, all sevens',format(seven)]];
    if(common)lines.push(['Most passing together',format(common)]);
    get('numbers').innerHTML=lines.map(a=>'<div><small>'+a[0]+'</small><b>'+a[1]+'</b></div>').join('');
    get('why').textContent=L>=69?
        'Only the fully centered family reaches the shared maximum of '+format(common)+'. It requires one starting edge per divisor to work for every route in that family.'+(L>=302?' Every three extra rounds add exactly 15 individual routes.':''):
        L>=41?'In all-seven routes, every choice except possibly the first two and last two has to be the same.':
        'Of the '+(5n**BigInt(L-1)).toLocaleString('en-US')+' ways to use only sevens, '+format(seven)+' pass. This count peaks at 13 rounds.';
  }
  slider.oninput=()=>update(+slider.value);
  for(const button of get('depths').children)button.onclick=()=>update(Number(button.textContent.replace(',','')));
  update(13);
}
if(typeof document==='undefined')module.exports={pathCounts,inspect,primeSmall};
else showLab(pathData);
