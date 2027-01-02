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
      if(r===4&&example.divisors[i]){
        const f=BigInt(example.divisors[i]);
        if(f<=1n||f>=n||n%f!==0n)return false;
      }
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
    const ex=data.examples[i],short=ex.h===1,fails=ex.divisors.filter(Boolean).length;
    get('tree').textContent='';
    get('selectedTitle').textContent=edgeButtons[i].textContent+' · Four fives';
    get('primeCount').textContent=(18-fails)+' of 18 prime';
    get('primeCount').style.color=fails?'#ffab9e':'var(--teal)';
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
        if(r===4&&ex.divisors[k])b.className='failed';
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
    get('verify').textContent=fails?'Check divisors':'Check primes';
    light(14);
  }
  get('prev').onclick=()=>light(dot-1);
  get('next').onclick=()=>light(dot+1);
  get('verify').onclick=()=>{
    const ex=data.examples[index],pass=inspect(ex);
    get('checkResult').textContent=pass?(ex.divisors.length?('All 18 values match the geometry. Verified '+ex.divisors.filter(Boolean).length+' proper divisors. The primes have separate checks on GitHub.'):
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
function rowValues(a,b,c,d,two){
  const rows=[];
  for(const m of (two?[1,5,25]:[1,5])){
    const ks=m===1?[-1,1]:[-3,-1,1,3];
    rows.push(ks.map(k=>(m*a-3*k*d)**2+3*(m*b+k*c)**2));
  }
  return rows;
}
function scanAt(data,box,two,wide){
  const ext=new Map();
  const expanded=box>=data.limits.length;
  const limit=expanded?wide.limits[box-data.limits.length]:data.limits[box];
  for(const [h,a,b] of data.second){
    if(Math.max(a,Math.abs(b))<=limit)ext.set(h,[a,b]);
  }
  const points=data.rows.map(([h,c,d,counts,pair],i)=>{
    if(expanded){
      const start=two?wide.starts[i]:pair;
      const ok=Math.max(start[0],Math.abs(start[1]))<=limit;
      return {h,c,d,count:ok?1:0,pair:ok?start:null};
    }
    const count=two?Number(ext.has(h)):counts[box];
    return {h,c,d,count,pair:count?(two?ext.get(h):pair):null};
  });
  return {points,limit,lit:points.filter(p=>p.count).length,total:points.reduce((s,p)=>s+p.count,0)};
}
function showScales(data,wide){
  const get=id=>document.getElementById(id),fmt=n=>n.toLocaleString('en-US');
  const box=get('box'),pick=get('pick'),board=get('lights'),ctx=board.getContext('2d');
  const rounds=Array.from(get('rounds').children);
  const index=h=>data.rows.findIndex(r=>r[0]===h);
  let two=true;
  pick.value=index(2467);
  function draw(){
    const i=+pick.value,{points,limit,lit,total}=scanAt(data,+box.value,two,wide);
    const {h,c,d,count,pair}=points[i];
    rounds.forEach((b,j)=>b.setAttribute('aria-pressed',String(j===Number(two))));
    get('boxVal').textContent=fmt(limit);
    box.setAttribute('aria-valuetext',fmt(limit));
    get('pickVal').textContent=fmt(h);
    pick.setAttribute('aria-valuetext',fmt(h));
    get('coverage').textContent=lit+' of 610 lit';
    get('starts').textContent=+box.value>=data.limits.length?'First hits':fmt(total)+(total===1?' start':' starts');
    ctx.clearRect(0,0,board.width,board.height);
    for(const [j,p] of points.entries()){
      const x=9+j%61*18,y=9+Math.floor(j/61)*18;
      ctx.fillStyle=p.count?(two?'#ffc18f':'#65f6dd'):'#344868';
      ctx.beginPath();ctx.arc(x,y,p.count?6.6:4.9,0,2*Math.PI);ctx.fill();
    }
    ctx.strokeStyle='#fff';ctx.lineWidth=3.5;
    ctx.beginPath();ctx.arc(9+i%61*18,9+Math.floor(i/61)*18,9,0,2*Math.PI);ctx.stroke();
    let html='<b>'+fmt(h)+' = '+c+'² + 3 × '+d+'²</b> · '+(+box.value>=data.limits.length?(count?'Found':'Outside box'):count+(count===1?' start':' starts'));
    if(pair){
      const [a,b]=pair;
      html+='<p>Midpoint ('+fmt(a)+', '+fmt(b)+') · First at '+fmt(Math.max(a,Math.abs(b)))+'</p>';
      for(const [r,row] of rowValues(a,b,c,d,two).entries()){
        html+='<div><small>'+(r?'Round '+r:'Parents')+'</small><span>'+row.map(fmt).join(' · ')+'</span></div>';
      }
    }else{
      const goal=two?wide.starts[i]:data.rows[i][4];
      html+='<p>First success at '+fmt(Math.max(goal[0],Math.abs(goal[1])))+'. Try a larger box.</p>';
    }
    get('exampleValues').innerHTML=html;
  }
  rounds.forEach((btn,j)=>btn.onclick=()=>{two=!!j;draw();});
  board.onclick=e=>{
    const r=board.getBoundingClientRect();
    const x=Math.max(0,Math.min(60,Math.floor((e.clientX-r.left)*61/r.width)));
    const y=Math.max(0,Math.min(9,Math.floor((e.clientY-r.top)*10/r.height)));
    pick.value=61*y+x;draw();
  };
  box.oninput=pick.oninput=draw;
  const [last,ten,random]=get('quick').children;
  last.onclick=()=>{
    two=true;
    box.value=data.limits.length+wide.limits.length-1;
    pick.value=wide.starts.findIndex(([a,b])=>Math.max(a,Math.abs(b))===wide.limits.at(-1));
    draw();
  };
  ten.onclick=()=>{two=true;box.value=6;pick.value=index(2467);draw();};
  random.onclick=()=>{
    const choices=scanAt(data,+box.value,two,wide).points.filter(p=>p.count&&p.h!==data.rows[+pick.value][0]);
    if(choices.length)pick.value=index(choices[Math.floor(Math.random()*choices.length)].h);
    else {box.value=6;pick.value=index(9643);}
    draw();
  };
  draw();
}
if(typeof document==='undefined')module.exports={pathCounts,inspect,primeSmall,scanAt,rowValues};
else {showLab({...pathData,examples:pathData.examples.concat(wideData.extras)});showScales(scaleData,wideData);}
