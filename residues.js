'use strict';
// Count ordered pairs at complementary sums, with no prime/trace table.
function quartet(m){
  const j=(m-1)/6;
  if(!Number.isInteger(j)||m<1||m>12000001)throw new RangeError('Expected m = 6r+1 through 12000001');
  const a=[],b=[];
  for(let k=0;k*(k+1)/2<=3*j;k++){
    const t=k*(k+1)/2;
    (t%3===0?a:b).push(Math.floor(t/3));
  }
  function pairs(u,v){
    const count=new Int32Array(j+1);
    for(const x of u)for(const y of v){
      if(x+y>j)break;
      count[x+y]++;
    }
    return count;
  }
  const aa=pairs(a,a),ab=pairs(a,b),bb=pairs(b,b);
  let n0=0,n3=0;
  for(let i=0;i<=j;i++)n0+=aa[i]*aa[j-i];
  for(let i=0;i<j;i++)n3+=4*ab[i]*bb[j-1-i];
  return {n0,n3,trace:n0-2*n3};
}
function latticePoint(p){
  for(let b=1;3*b*b<p;b++){
    const u=Math.sqrt(p-3*b*b);
    if(Number.isInteger(u))return {a:u%3===1?u:-u,b};
  }
  throw new RangeError('Expected a prime congruent to 1 modulo 6');
}
function listPrimes(){
  const out=[];
  outer:for(let n=7;n<=1999;n+=6){
    for(let j=2;j*j<=n;j++)if(n%j===0)continue outer;
    out.push(n);
  }
  return out;
}
const expectedMass=i=>(Math.asin((i+1)/10-1)-Math.asin(i/10-1))/Math.PI;
if(typeof module!=='undefined')module.exports={quartet,listPrimes,expectedMass,latticePoint};
if(typeof document!=='undefined'){
  const $=id=>document.getElementById(id);
  const fmt=x=>x.toLocaleString('en-US'), minus=x=>x<0?'−'+fmt(-x):fmt(x);
  const names={prime:'Prime',nonsquare:'Composite',square:'Prime square'};
  const primeList=listPrimes();
  let current=0,selected=0,part=2;
  const btns=key=>[...document.querySelectorAll('[data-'+key+']')];
  const select=(name,value)=>btns(name).forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset[name]===value)));
  function showPrime(index){
    current=index;
    const p=primeList[index],one=quartet(p),two=quartet(p*p),abs=Math.abs(one.trace);
    $('picker').value=String(index);
    $('readPrime').textContent=fmt(p);
    $('atPrime').textContent='At '+fmt(p);
    $('atSquare').textContent='At '+fmt(p*p);
    $('firstTrace').textContent=minus(one.trace);
    $('secondTrace').textContent=minus(two.trace);
    $('prediction').textContent=(one.trace<0?'('+minus(one.trace)+')':fmt(abs))+'² − '+fmt(p)+' = '+minus(abs**2-p);
    $('check').textContent=two.trace===abs**2-p?'The two readings agree.':'The readings differ.';
    $('calc').textContent=fmt(one.n0)+' − 2 × '+fmt(one.n3)+' = '+minus(one.trace);
    $('squarecalc').textContent=fmt(two.n0)+' − 2 × '+fmt(two.n3)+' = '+minus(two.trace);
    const {a,b}=latticePoint(p);
    const x=210+172*a/Math.sqrt(p),y=203-172*b*Math.sqrt(3/p);
    $('radius').setAttribute('d','M210 203 L'+x+' '+y);
    $('legs').setAttribute('d','M210 203 H'+x+' V'+y);
    $('spot').setAttribute('cx',x);$('spot').setAttribute('cy',y);
    $('coords').textContent='A = '+minus(a)+'   ·   B = '+b;
    $('identity').textContent=fmt(p)+' = '+(a<0?'('+minus(a)+')':a)+'² + 3 × '+b+'²';
    $('twice').textContent='2A = '+minus(2*a);
    $('angle').textContent=(Math.acos(a/Math.sqrt(p))*180/Math.PI).toFixed(1)+'°';
    $('previous').disabled=index===0;$('next').disabled=index===primeList.length-1;
    $('primeIndex').textContent=fmt(index+1)+' / '+fmt(primeList.length);
    select('sample',p);
    // The highlighted spokes are the actual normalized readings a(m)/(2√m)
    // for the prime, and a(p²)/(3p) for the square (a different scale).
    const vals=[one.trace/(2*Math.sqrt(p)),two.trace/(3*p)];
    const colors=['#67efdb','#b9a1ff'];
    const g=$('plot').getContext('2d');
    g.setTransform(2,0,0,2,0,0);g.clearRect(0,0,560,405);
    for(let i=0;i<2;i++){
      const R=227-i*63;
      for(let j=0;j<=120;j++){
        const t=Math.PI*j/120,active=j<=60*(vals[i]+1),h=(j%10===0?24:12);
        g.beginPath();g.moveTo(280-(R-h/2)*Math.cos(t),283-(R-h/2)*Math.sin(t));
        g.lineTo(280-(R+h/2)*Math.cos(t),283-(R+h/2)*Math.sin(t));
        g.lineWidth=2;g.strokeStyle=active?colors[i]:'#354562';g.stroke();
      }
      const v=vals[i],t=Math.PI*(v+1)/2;
      const x=280-R*Math.cos(t),y=283-R*Math.sin(t);
      g.fillStyle=colors[i];g.shadowBlur=25;g.shadowColor=colors[i];g.beginPath();g.arc(x,y,8,0,2*Math.PI);g.fill();g.shadowBlur=0;
    }
    g.font='16px monospace';g.fillStyle='#abb9d2';g.textAlign='center';
    g.fillText('0',280,24);g.fillText('−1',83,316);g.fillText('+1',477,316);
    g.font='20px monospace';g.fillStyle='#67efdb';g.fillText('PRIME',280,229);
    g.font='64px Georgia';g.fillStyle='#f5f7fe';g.fillText(fmt(p),280,292);
    g.font='20px monospace';
    vals.forEach((v,i)=>{g.fillStyle=colors[i];g.fillText((i?'Inner  ':'Outer  ')+(v>=0?'+':'−')+Math.abs(v).toFixed(4),152+i*256,374)});
    $('plot').setAttribute('aria-label','Scaled scores for '+p+' and its square are '+vals.map(v=>v.toFixed(4)).join(' and '));
  }
  $('picker').max=primeList.length-1;
  let task;
  $('picker').oninput=e=>{const index=+e.target.value;cancelAnimationFrame(task);task=requestAnimationFrame(()=>showPrime(index))};
  $('previous').onclick=()=>showPrime(Math.max(0,current-1));
  $('next').onclick=()=>showPrime(Math.min(primeList.length-1,current+1));
  btns('sample').forEach(b=>b.onclick=()=>showPrime(primeList.indexOf(+b.dataset.sample)));
  function pickBin(i){
    const [total,,counts]=residueData.parts[part];
    selected=i;select('bin',i);
    $('interval').textContent=(i/10-1).toFixed(1)+' to '+((i+1)/10-1).toFixed(1);
    $('actual').textContent=fmt(counts[i])+' · '+(counts[i]/total*100).toFixed(2)+'%';
    $('expect').textContent=(expectedMass(i)*100).toFixed(2)+'%';
  }
  function distribution(k){
    part=k;select('part',k);
    const [total,distance,counts]=residueData.parts[k];
    $('howmany').textContent=fmt(total);
    $('distance').textContent=(distance*100).toFixed(3);
    const chart=$('chart');chart.replaceChildren();
    counts.forEach((count,i)=>{
      const col=document.createElement('button');
      col.dataset.bin=i;
      col.setAttribute('aria-label','Bin '+(i+1)+', '+fmt(count)+' primes');
      col.style.setProperty('--height',100*count/total/.16+'%');
      col.style.setProperty('--expected',100*expectedMass(i)/.16+'%');
      col.onclick=()=>pickBin(i);col.onfocus=()=>pickBin(i);
      col.onpointerenter=e=>{if(e.pointerType==='mouse')pickBin(i)};
      chart.append(col);
    });
    pickBin(selected);
  }
  btns('part').forEach(b=>b.onclick=()=>distribution(+b.dataset.part));
  function showGroup(i){
    const data=residueData.groups[i];
    $('anchor').textContent=fmt(data[2][0]);$('group').value=i;
    $('rank').textContent=(i+1)+' / '+residueData.groups.length;
    $('controls').replaceChildren();
    for(const [n,kind,v] of data){
      const row=document.createElement('div');
      row.className=kind;
      const label=document.createElement('span'),number=document.createElement('b'),track=document.createElement('div'),bar=document.createElement('i'),score=document.createElement('output');
      label.textContent=names[kind];number.textContent=fmt(n);score.textContent=v.toFixed(5);
      bar.style.width=(v*10)+'%';track.append(bar);
      row.append(label,number,track,score);$('controls').append(row);
    }
  }
  $('group').oninput=e=>showGroup(+e.target.value);
  showPrime(primeList.indexOf(13));distribution(2);showGroup(0);
}
