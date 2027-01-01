'use strict';
// Deliberately different from the research sieve. Everything here fits exactly in JS integers.
function isPrime(n) {
  if (n < 2 || !Number.isInteger(n)) return false;
  if (n % 2 === 0) return n === 2;
  for (let j = 3; j * j <= n; j += 2) if (n % j === 0) return false;
  return true;
}
function following(p) {
  for (let n = p + 6; n <= 1200000000 + 600; n += 6) if (isPrime(n)) return n;
  throw Error('Outside the study range');
}
function point(n) {
  for (let b = 1; 3*b*b < n; ++b) {
    const a = Math.sqrt(n-3*b*b);
    if (Number.isInteger(a)) return [a % 3 === 1 ? a : -a,b];
  }
  throw Error('Point unavailable');
}
function step(p) {
  const q = following(p), r = following(q), forecast = 2*q-p+24;
  const [a,b] = point(p), [c,d] = point(q), [e,f] = point(r);
  return {p,q,r,forecast,points:[[a,b],[c,d],[e,f]],tip:[2*c-a,2*d-b],win:r===forecast};
}
if (typeof module !== 'undefined') module.exports = {isPrime,following,point,step};
if (typeof document !== 'undefined') {
  const $ = id => document.getElementById(id);
  const f = x => x.toLocaleString('en-US');
  const write = (id,v) => { $(id).textContent=v; };
  const {starts,hits,sets,chains} = angleData;
  const wins=new Set(hits), teal='#67efdb', lilac='#b9a1ff', gold='#ffbd85', white='#edf4ff';
  let position=starts.indexOf(chains[0]), scale=0, current, part=1, sector=4;
  function context(id) {
    const c=$(id), g=c.getContext('2d');
    g.setTransform(2,0,0,2,0,0);
    g.clearRect(0,0,c.width/2,c.height/2);
    return g;
  }
  function paint() {
    const {points,tip,win,p,q,r}=current, [[a,b],[c,d],[e,h]]=points;
    const g=context('plane'), sx=Math.sqrt(3);
    const line=(x,y,u,v,color,width=1)=>{
      g.strokeStyle=color;g.lineWidth=width;g.beginPath();g.moveTo(x,y);g.lineTo(u,v);g.stroke();
    };
    const dot=(x,y,rad,color)=>{
      g.beginPath();g.arc(x,y,rad,0,2*Math.PI);g.fillStyle=color;g.fill();
    };
    const mark=(x,y,color,name,up)=>{
      g.shadowBlur=20;g.shadowColor=color;dot(x,y,8,color);g.shadowBlur=0;dot(x,y,3,'#102033');
      g.font='bold 17px monospace';g.textAlign='center';g.textBaseline='middle';g.fillStyle=color;
      g.fillText(name, Math.max(42,Math.min(498,x)), y+(up?-25:26));
    };
    const nearby=Math.abs(e-c)*40<=252 && Math.abs(h-d)*40*sx<=156;
    if (scale===0) {
      const unit=40;
      for (let i=-4;i<=4;i++) for(let j=-5;j<=5;j++) {
        if((i+j)%2) continue;
        const x=270+3*i*unit,y=169-j*sx*unit;
        for(const [u,v] of [[0,2],[1,1],[1,-1]])line(x,y,x+3*u*unit,y+v*sx*unit,'#253954');
        dot(x,y,3,'#496484');
      }
      const dx=(c-a)*unit,dy=-(d-b)*unit*sx;
      const x=270-dx,y=169-dy,z=270+dx,w=169+dy;
      const dyTop=y>160;
      line(x,y,270,169,teal,3);
      if(!win)g.setLineDash([8,6]);
      line(270,169,z,w,win?teal:gold,3);g.setLineDash([]);
      mark(x,y,teal,'P',dyTop);
      mark(270,169,white,'Q',true);
      mark(z,w,win?teal:gold,win?'R':'?',w>=169);
      if(!win){
        const vx=e-c,vy=-(h-d)*sx,m=Math.hypot(vx,vy);
        const len=Math.min(252/Math.max(Math.abs(vx/m),.001),156/Math.max(Math.abs(vy/m),.001));
        const xx=270+(nearby?40:len/m)*vx,yy=169+(nearby?40:len/m)*vy;
        const along=(vx*dy===vy*dx || Math.abs(vx*dy-vy*dx)<1e-6);
        const forward=along && vx*dx+vy*dy>0;
        const origin=along?[forward?z:x,forward?w:y]:[270,169];
        line(...origin,xx,yy,lilac,2);
        if(nearby)mark(xx,yy,lilac,'R',yy>163);
        else for(const t of [-.55,.55])line(xx,yy,xx-13*Math.cos(Math.atan2(vy,vx)+t),yy-13*Math.sin(Math.atan2(vy,vx)+t),lilac,2);
      }
      $('plane').setAttribute('aria-label',win?'The three prime points are equal steps apart along a line.':'The prediction misses. Purple shows the direction of the actual next prime.');
    } else {
      const radius=223,cy=275,factor=radius/Math.sqrt(r);
      g.lineWidth=1.4;
      for(let j=1;j<=3;j++){
        g.beginPath();g.arc(270,cy,radius*j/3,Math.PI,2*Math.PI);g.strokeStyle='#354663';g.stroke();
      }
      for(let k=0;k<=12;k++){
        const angle=k*Math.PI/12;
        line(270,cy,270+radius*Math.cos(angle),cy-radius*Math.sin(angle),'#30415c');
      }
      const pt=([u,v])=>[270+u*factor,cy-v*factor*sx];
      const x=pt([c,d]), y=pt([e,h]);
      line(270,cy,...x,teal,2);
      if(!win)line(270,cy,...y,lilac,2);
      dot(270,cy,4,white);
      mark(...x,teal,win?'P Q R':'P Q',true);
      if(!win)mark(...y,lilac,'R',false);
      const turn=Math.abs(Math.atan2(d*sx,c)-Math.atan2(h*sx,e))*180/Math.PI;
      g.font='16px monospace';g.textAlign='center';g.fillStyle=white;g.fillText('Turn from Q to R   '+turn.toFixed(5)+'°',270,325);
      $('plane').setAttribute('aria-label','The angle changes by '+turn.toFixed(5)+' degrees from Q to R.');
    }
    write('plotCaption',scale===1?'P and Q overlap at this scale. The center of the circle is the origin.':
      win?'Each lit segment is the shortest possible step on the grid.':nearby?'The dotted line predicts one more step. R lands on a different point.':'The dotted line predicts one more step. The purple arrow points toward R, outside this close-up.');
  }
  function ribbon(){
    const g=context('ribbon'),columns=73;
    starts.forEach((v,i)=>{
      const x=i%columns*14+7,y=Math.floor(i/columns)*12+7;
      g.beginPath();g.arc(x,y,i===position?5.4:wins.has(v)?4.4:3.15,0,Math.PI*2);
      g.fillStyle=wins.has(v)?teal:'#445472';g.fill();
      if(i===position){g.lineWidth=2;g.strokeStyle=gold;g.stroke()}
    });
  }
  function show(i) {
    position=(i+starts.length)%starts.length;
    current=step(starts[position]);
    const {p,q,r,forecast,win}=current;
    $('pair').value=position;
    write('idx',f(position+1)+' / '+f(starts.length));
    write('left',f(p)); write('middle',f(q));write('actual',f(r));write('guess',f(forecast));
    write('firstDelta','+'+(q-p));write('secondDelta','+'+(r-q));
    write('math',(q-p)+' + 24 = '+(q-p+24));
    write('result',win?'The line continues':(isPrime(forecast)?'A prime came earlier':'The guess is composite'));
    $('result').style.color=win?teal:gold;
    $('actual').style.color=win?teal:lilac;
    write('extra',chains.includes(p)?'This run continues to '+f(following(r))+', a fourth prime with gap '+(following(r)-r)+'.':
      win?'Here the next prime lands exactly on the predicted point.':'The next prime in this sequence is '+f(r)+'. The shortest step does not repeat.');
    paint();ribbon();
  }
  $('pair').max=starts.length-1;
  $('pair').oninput=e=>show(+e.target.value);
  $('prev').onclick=()=>show(position-1);$('next').onclick=()=>show(position+1);
  $('run').onclick=()=>show(starts.indexOf(chains.find(v=>v>starts[position])||chains[0]));
  $('miss').onclick=()=>{let i=position;do{i=(i+1)%starts.length}while(wins.has(starts[i]));show(i);};
  $('winner').onclick=()=>show(starts.indexOf(hits.find(x=>x>starts[position])||hits[0]));
  $('ribbon').onclick=e=>{
    const rect=e.currentTarget.getBoundingClientRect();
    const x=Math.floor((e.clientX-rect.left)*73/rect.width),y=Math.floor((e.clientY-rect.top)*21/rect.height);
    show(y*73+x);$('experiment').scrollIntoView({block:'start'});
  };
  const tabs=(name,fn)=>{
    const buttons=[...document.querySelectorAll('[data-'+name+']')];
    buttons.forEach(b=>b.onclick=()=>{buttons.forEach(a=>a.setAttribute('aria-pressed',String(a===b)));fn(+b.dataset[name]);});
  };
  tabs('scale',k=>{scale=k;paint()});
  function drawStats(){
    const sample=sets[part],line=sample.grid[sector],total=line.reduce((x,y)=>x+y,0);
    write('population',f(sample.n));
    write('accuracy',(sample.accuracy*100).toFixed(3)+'%');
    write('angleRange',sector*15+'° – '+(sector+1)*15+'°');
    write('expected',f(Math.round(sample.expected)));
    const chart=$('sectorBars');
    chart.replaceChildren();
    line.forEach((v,k)=>{
      const bar=document.createElement('div'),pct=100*v/total;
      bar.style.setProperty('--level',pct*10+'%');
      bar.style.setProperty('--mobile',pct*9.1+'%');
      bar.textContent=pct.toFixed(2);
      bar.setAttribute('aria-label',k*15+' to '+(k+1)*15+' degrees, '+pct.toFixed(2)+' percent');
      chart.append(bar);
    });
    sample.counts.forEach(([inside,outside],i)=>{
      write('in'+i,f(inside));write('out'+i,f(outside));
    });
  }
  tabs('part',k=>{part=k;drawStats()});
  $('sector').oninput=e=>{sector=+e.target.value;drawStats()};
  show(position);drawStats();
}
