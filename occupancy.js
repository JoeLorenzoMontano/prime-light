'use strict';
// Independent browser check within Sorenson–Webster, Theorem 1.1.
// All prime values stay as decimal strings or BigInt, never IEEE-754 numbers.
function gridPrime(n){
  const bases=[2n,3n,5n,7n,11n,13n,17n,19n,23n,29n,31n,37n,41n];
  if(n>=3317044064679887385961981n)throw new RangeError('Beyond the checked range');
  if(n<2n)return false;
  for(const t of bases)if(n%t===0n)return n===t;
  let d=n-1n,s=0;
  while(!(d&1n)){d>>=1n;s++;}
  next:for(let a of bases){
    let e=d,v=1n;
    while(e>0n){if(e&1n)v=v*a%n;a=a*a%n;e>>=1n;}
    if(v===1n||v===n-1n)continue;
    for(let j=1;j<s;j++){
      v=v*v%n;
      if(v===n-1n)continue next;
    }
    return false;
  }
  return true;
}
function checkRun(ex){
  const vals=ex.values.map(x=>BigInt(x)),a=BigInt(ex.a);
  if(!vals.every((p,i)=>p===a*a+12n*BigInt((i+1)**2)))throw Error('Coordinate mismatch');
  const primes=[];
  for(let p=vals[0];p<=vals[5];p++)if(gridPrime(p))primes.push(p);
  const chosen=primes.filter(p=>p%6n===1n);
  if(chosen.length!==6||chosen.some((p,i)=>p!==vals[i]))throw Error('Prime list mismatch');
  const extra=primes.filter(p=>p%6n!==1n).map(p=>Number(p-vals[0]));
  if(extra.join()!==ex.extra.join())throw Error('Unexpected intervening prime');
  return primes;
}
function residues(g){
  return Array.from({length:7},(_,s)=>{
    const bad=j=>(s*s+3*(g-2+4*j)**2)%7===0;
    return bad(0)||bad(1)?0:bad(2)?1:2;
  });
}
function segment([d,t],scale){
  if(scale!==1&&scale!==7)throw new RangeError('Choose scale 1 or 7');
  return Array.from({length:scale+1},(_,i)=>{
    const x=BigInt(scale*t),y=BigInt(scale*(d-2)+4*i);
    const n=(x*x+3n*y*y)/4n;
    return {n,prime:gridPrime(n)};
  });
}
if(typeof module!=='undefined')module.exports={checkRun,gridPrime,residues,segment};
if(typeof document!=='undefined'&&typeof gridStudy!=='undefined'){
  const $=id=>document.getElementById(id),put=(id,value)=>{$(id).textContent=value;};
  const fmt=n=>n.toLocaleString('en-US'),percent=(x,y)=>(100*x/y).toFixed(2)+'%';
  const {examples,stages}=gridStudy;
  const aqua='#69efde',lilac='#bea8ff',amber='#ffc18b',white='#f5f7fe';
  let active=2,example=0,range=2;
  function sync(key,value){
    document.querySelectorAll('[data-'+key+']').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset[key]===value)));
  }
  const canvas=$('diagram'),ctx=canvas.getContext('2d');
  function diagram(){
    const ex=examples[example],value=ex.values.map(BigInt);
    const offsets=value.map(p=>Number(p-value[0]));
    ctx.setTransform(2,0,0,2,0,0);ctx.clearRect(0,0,580,373);
    function line(x,y,u,v,color,width=1){
      ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(u,v);ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke();
    }
    function dot(x,y,r,color,glow=0){
      ctx.fillStyle=color;ctx.shadowBlur=glow;ctx.shadowColor=color;
      ctx.beginPath();ctx.arc(x,y,r,0,2*Math.PI);ctx.fill();ctx.shadowBlur=0;
    }
    function label(x,y,string,color,size=16){
      ctx.fillStyle=color;ctx.font=size+'px monospace';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(string,x,y);
    }
    const px=i=>42+99.2*i,nx=n=>42+n*496/420;
    label(290,20,'EQUAL GRID STEPS',aqua,17);
    for(let i=0;i<6;i++){
      const x=px(i);
      for(const sign of [-1,1]){
        line(x,104,x+sign*33,47,'#344f69');
        line(x,104,x+sign*33,161,'#344f69');
      }
    }
    const glow=ctx.createLinearGradient(0,104,0,291);
    glow.addColorStop(0,'#69efde');glow.addColorStop(1,'#bea8ff');
    for(const pass of [false,true])for(let i=0;i<6;i++){
      if((i===active)!==pass)continue;
      const x=px(i),y=nx(offsets[i]);
      ctx.beginPath();ctx.moveTo(x,104);ctx.bezierCurveTo(x,201,y,197,y,286);
      ctx.lineWidth=pass?3:1.6;ctx.strokeStyle=glow;ctx.globalAlpha=pass?1:.34;ctx.stroke();ctx.globalAlpha=1;
    }
    line(42,104,538,104,aqua,2);line(42,286,538,286,lilac,2);
    for(let i=0;i<6;i++){
      const x=px(i),y=nx(offsets[i]),pick=i===active;
      dot(x,104,pick?12:7,pick?white:aqua,pick?24:10);dot(x,104,3,'#102233');
      label(x,72,'P'+(i+1),pick?white:aqua,19);
      dot(y,286,pick?11:7,pick?white:lilac,pick?24:10);
      label(y,319+(i===1?15:0),i===0?'0':'+'+offsets[i],pick?white:lilac,16);
      if(i>0)label((px(i-1)+x)/2,132,'+'+(offsets[i]-offsets[i-1]),white,15);
    }
    ex.extra.forEach(n=>{const x=nx(n);line(x,255,x,280,amber,1.5);dot(x,255,4,amber,9);});
    label(290,359,'NUMBER LINE  ·  SPAN 420',lilac,17);
    canvas.setAttribute('aria-label','Six grid points mapped to offsets '+offsets.join(', ')+'. Selected offset '+offsets[active]+'. Additional primes in this interval: '+ex.extra.length);
    put('which',(active+1)+' / 6');put('offset','+'+offsets[active]);put('rem',Number(value[active]%42n)+' mod 42');
    put('pointValue',fmt(value[active]));
    sync('point',active);
  }
  function populate(i){
    example=i;sync('example',i);
    const ex=examples[i],list=$('primeList');
    list.replaceChildren();
    ex.values.forEach((v,k)=>{
      const b=document.createElement('button'),n=BigInt(v);
      b.dataset.point=k;
      const label=document.createElement('span'),suffix=document.createElement('span');
      label.className='full';label.textContent=fmt(n);
      suffix.className='compact';suffix.textContent='P'+(k+1)+'   …'+v.slice(-6);
      const gap=document.createElement('span'),res=document.createElement('span');
      gap.textContent=k?'+'+String(n-BigInt(ex.values[k-1])):'—';
      res.textContent=String(n%42n);
      b.append(label,suffix,gap,res);
      b.setAttribute('aria-label','Point '+(k+1)+', '+v+', remainder '+n%42n);
      b.onclick=()=>{active=k;diagram();};
      list.append(b);
    });
    const a=BigInt(ex.a);
    put('wave',fmt(2n*(a%3n===1n?a:-a)));
    put('explain',i?'A different example has four intervening primes. Filtering to primes with remainder 1 modulo 6 removes them.':'Select any prime to trace its position on the number line.');
    put('status','Ready');
    put('intervalMsg',i?'Gold marks the four extra primes. All leave 5 on division by 6.':'The top labels show the gaps. The lower labels show the distance from the first prime.');
    diagram();
  }
  $('verify').onclick=()=>{
    try{
      const n=checkRun(examples[example]).length;
      put('status',n+' primes found');
      put('intervalMsg','Tested all 421 integers with exact arithmetic. '+(n===6?'All six primes are consecutive.':'Six belong to this family and four fall between them.'));
    }catch(error){put('status','Check failed');put('intervalMsg',error.message);}
  };
  $('prev').onclick=()=>{active=(active+5)%6;diagram();};
  $('next').onclick=()=>{active=(active+1)%6;diagram();};
  canvas.onclick=e=>{
    const rect=canvas.getBoundingClientRect(),x=(e.clientX-rect.left)*580/rect.width;
    const top=(e.clientY-rect.top)/rect.height<.5;
    const positions=[0,36,96,180,288,420].map((o,i)=>top?42+99.2*i:42+496*o/420);
    active=positions.reduce((best,q,i)=>Math.abs(q-x)<Math.abs(positions[best]-x)?i:best,0);
    diagram();
  };
  function gap(i){
    const [g,n,pass,hits]=stages[2].cells[i];
    const pattern=residues(g),ok=pattern.filter(x=>x===2).length,first=pattern.filter(Boolean).length;
    $('gap').value=i;$('gap').setAttribute('aria-valuetext',String(6*g));
    sync('gap',g);put('gapValue',6*g);put('gapNext',6*g+24);
    const dots=$('dots');dots.replaceChildren();
    pattern.forEach((x,j)=>{
      const dot=document.createElement('span');
      dot.className=['blocked','out','alive'][x];dot.textContent=j;
      dot.setAttribute('aria-label','Remainder '+j+' '+['blocks a starting prime','blocks the third point','survives'][x]);dots.append(dot);
    });
    put('residueMsg',ok+' of '+first+' surviving choices for the first pair also pass the third check.');
    put('rate',percent(hits,n));put('rateMsg',fmt(hits)+' prime third points among '+fmt(n)+' starts.');
    put('passed',percent(pass,n));put('screened',percent(hits,pass));
  }
  function phase(i){
    range=i;sync('phase',range);
    const {counts,predicted,adjacent,adjacent_prime:pr}=stages[i],body=$('frequencies');
    body.replaceChildren();
    counts.forEach((n,k)=>{
      const row=document.createElement('tr');
      [k+2,fmt(Math.round(predicted[k])),fmt(n),fmt(adjacent[k])].forEach(v=>{
        const cell=document.createElement('td');cell.textContent=v;row.append(cell);
      });
      body.append(row);
    });
    put('primeRate',percent(pr,adjacent[0])+' vs '+percent(adjacent[1],adjacent[0]));
    put('primeVsNext','Of '+fmt(adjacent[0])+' starting pairs consecutive in this family, '+fmt(pr)+' led to a prime third point. Only '+fmt(adjacent[1])+' led to the very next prime in the family.');
  }
  document.querySelectorAll('[data-example]').forEach(b=>b.onclick=()=>populate(+b.dataset.example));
  document.querySelectorAll('[data-gap]').forEach(b=>b.onclick=()=>gap(stages[2].cells.findIndex(row=>row[0]===+b.dataset.gap)));
  document.querySelectorAll('[data-phase]').forEach(b=>b.onclick=()=>phase(+b.dataset.phase));
  $('gap').oninput=e=>gap(+e.target.value);
  const segments=gridStudy.segments;
  const match=segments.findIndex(row=>segment(row,1).every(p=>p.prime));
  let rowIndex=match,zoom=1;
  function renderSegment(index,scale){
    zoom=scale;rowIndex=index;sync('scale',scale);
    const row=segments[index],items=segment(row,zoom),rail=$('rail');
    const n=items.filter(p=>p.prime).length;
    put('scaleCount',n+' of '+items.length+' prime');
    put('lineNum',index+1);$('lineIndex').value=index+1;
    rail.replaceChildren();
    function show(i){
      const point=items[i];
      put('scaledNumber',fmt(point.n));
      const location=i===0?'Left endpoint':i===zoom?'Right endpoint':'Interior point '+i;
      put('scaleMsg',location+' · '+(point.prime?'prime':'composite')+'. '+(zoom===1?
        'The two values differ by '+fmt(6*row[0])+'. Try enlarging the pair.':
        i===0||i===7?'This value is 49 × '+fmt(point.n/49n)+'.':'All six interior values are prime in this selection.'));
      sync('node',i);
    }
    items.forEach(({n,prime},i)=>{
      const b=document.createElement('button');
      b.dataset.node=i;b.className=prime?'alive':'out';b.textContent=i;
      b.setAttribute('aria-label','Grid position '+i+', '+fmt(n)+(prime?', prime':', composite'));
      b.onclick=()=>show(i);rail.append(b);
    });
    show(scale===1?0:1);
  }
  $('lineIndex').oninput=e=>renderSegment(+e.target.value-1,zoom);
  $('both').onclick=()=>renderSegment(match,1);
  document.querySelectorAll('[data-scale]').forEach(b=>b.onclick=()=>renderSegment(rowIndex,+b.dataset.scale));
  populate(0);gap(1);phase(2);renderSegment(match,1);
}
