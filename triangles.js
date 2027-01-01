"use strict";
// Archived follow-up data. Each entry gives decision errors, rounding errors and peak absolute error.
const archive = {"2": [[0, 311255, 131.59264877228998], [0, 0, 0.08303730888292193], [0, 0, 9.169802069664001e-06]], "2.5": [[0, 366122, 416.71347390976734], [0, 11, 0.6764509344939142], [0, 0, 0.00018509943038225174]], "3": [[138, 400237, 1319.6631324306363], [0, 25018, 4.746155952801928], [0, 0, 0.0027402506675571203]], "3.5": [[4941, 422676, 5977.687745758332], [0, 113323, 42.2779456328135], [0, 0, 0.045892996713519096]], "3.7": [[8343, 429416, 18026.836359949666], [0, 149183, 163.14147621556185], [0, 0, 0.2189938216470182]], "3.8": [[10534, 432502, 77390.54673121683], [0, 165900, 682.3950589189772], [0, 95, 1.03187484620139]], "3.83": [[11576, 433429, 1028483.5828794488], [153, 170717, 8146.614276705775], [0, 2397, 12.400289760902524]]};
// Each vector gives position relative to the RMS probe displacement.
const layouts = [
  [1,1,1,1],
  [.3940993313913268,.6274678295170785,.8714907249553080,1.6405711676836543],
  [.4088324468996886,.6682142723979081,1.2463906635416284,1.3538301334960785],
  [.18954676135435253,.3145767307336301,.7542247378630085,1.8155601203310483]
];
const endpoint = 1000001;
function radial(r){
  let v=1;
  for(let i=16;i>0;--i) v=1-r*r*v/(4*i*(i+1));
  return v;
}
// Independent of the Python FFT. Match ordered pairs of modes whose sums complement one another.
function readBin(n,rMax,layout){
  const j=(n-1)/2, delta=rMax/(4*Math.sqrt(endpoint)), t=[];
  for(let i=0;i*(i+1)/2<=j;i++)t.push(i*(i+1)/2);
  const [a,b,c,d]=layout.map(x=>t.map((_,k)=>Math.cos(x*delta*(2*k+1))));
  const left=new Float64Array(j+1),right=new Float64Array(j+1);
  for(let i=0;i<t.length;i++){
    const rest=j-t[i];
    for(let k=0;k<t.length&&t[k]<=rest;k++){
      const z=t[i]+t[k];
      left[z]+=a[i]*b[k];right[z]+=c[i]*d[k];
    }
  }
  let sum=0,comp=0;
  for(let i=0;i<=j;i++){
    const y=left[i]*right[j-i]-comp, next=sum+y;
    comp=(next-sum)-y;sum=next;
  }
  return sum;
}
function measure(n,r,method){
  const f=radial(r*Math.sqrt(n/endpoint));
  const c=method===2 ? (8*readBin(n,r,layouts[2])+5*readBin(n,r,layouts[3]))/13 : readBin(n,r,layouts[method]);
  const score=c/f, split=n+1+Math.sqrt(n)/2;
  return {score,split,prime:score<split};
}
function reference(n){
  let count=0;
  for(let d=1;d*d<=n;d++)if(n%d===0)count+=d+(d*d===n?0:n/d);
  return {count,prime:count===n+1};
}
if(typeof module!=="undefined")module.exports={archive,measure,reference,layouts};
if(typeof document!=="undefined"){
  const $=id=>document.getElementById(id), all=q=>[...document.querySelectorAll(q)];
  const fmt=(x,d=0)=>x.toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
  let n=994009, method=0, r=3.5, angle=0, frame=0, run=!matchMedia('(prefers-reduced-motion: reduce)').matches;
  const canvas=$('wheel'),g=canvas.getContext('2d');
  const colors=['#54f4d0','#57c2ff','#b69cff','#ffb28b'], tau=2*Math.PI;
  function dot(x,y,r,c){
    g.beginPath();g.arc(x,y,r,0,tau);g.fillStyle=c;g.fill();
  }
  function draw(){
    g.setTransform(1,0,0,1,560,560);g.clearRect(-560,-560,1120,1120);
    for(let k=0;k<180;k++){
      const a=k*tau/180, major=k%15===0;
      g.beginPath();g.moveTo(Math.cos(a)*466,Math.sin(a)*466);
      g.lineTo(Math.cos(a)*(major?494:476), Math.sin(a)*(major?494:476));
      g.lineWidth=major?3:1.5;g.strokeStyle=major?'#7188a6':'#354869';g.stroke();
    }
    g.globalCompositeOperation='lighter';
    const set=method===2?layouts[2]:layouts[method];
    for(let m=0;m<4;m++){
      for(let f=0;f<11;f++){
        g.beginPath();
        for(let k=0;k<=480;k++){
          const t=k*tau/480, q=(f-5);
          const rad=355+m*8+q*2+(34+12*r)*Math.sin(3*t+m*1.5+angle+.044*q)*Math.cos(2*t-angle*.7+set[m]*r*.33)+13*Math.sin(9*t+q*.09-angle);
          g.lineTo(Math.cos(t)*rad,Math.sin(t)*rad);
        }
        g.lineWidth=f===5?3:1.65;g.globalAlpha=f===5?.85:.13;g.strokeStyle=colors[m];g.stroke();
      }
    }
    g.globalAlpha=1;g.globalCompositeOperation='source-over';
    for(const i of (method===2?[2,3]:[method])){
      for(let k=0;k<4;k++){
        const a=-2.72+layouts[i][k]*r*.67;
        const radius=i===3?512:469;
        const x=radius*Math.cos(a),y=radius*Math.sin(a);
        g.shadowColor=colors[k];g.shadowBlur=25;
        dot(x,y,15,colors[k]);g.shadowBlur=0;
        if(i===3)dot(x,y,8,'#0e1929');
        if(method===0||r===0)break;
      }
    }
  }
  let last=0;
  function animate(time){
    if(!run)return;
    if(time-last>=48 && canvas.getBoundingClientRect().bottom>0){
      angle+=.015;draw();last=time;
    }
    frame=requestAnimationFrame(animate);
  }
  function motion(){
    cancelAnimationFrame(frame); $('motion').textContent=run?'Pause waves':'Play waves';
    if(run)frame=requestAnimationFrame(animate);
  }
  function update(){
    const m=measure(n,r,method), ref=reference(n), ok=m.prime===ref.prime;
    const digits=Math.abs(m.score-ref.count)<.001?5:3;
    $('candidate').value=n;$('level').value=r;$('reading').textContent=fmt(m.score,digits);
    $('radius').textContent=r.toFixed(2);
    $('call').textContent=m.prime?'Prime':'Composite';
    $('call').style.color=ok?'var(--teal)':'var(--gold)';
    $('trial').textContent='Wave prediction for '+fmt(n);
    $('true').textContent=fmt(ref.count);
    $('cut').textContent=fmt(m.split,2);
    const fact=n===994009?'994,009 is 997².':fmt(n)+(ref.prime?' is prime.':' is composite.');
    $('assessment').textContent=(ok?'Correct. ':'Wrong call. ')+fact+' '+(Math.round(m.score)===ref.count?'The reading rounds to the exact divisor sum.':(method===0?'Try spacing the probes apart.':method===1?'Try combining both layouts.':'Reduce the displacement to recover more detail.'));
    $('assessment').classList.toggle('bad',!ok);
    $('probeInfo').textContent=method===2?'Two sets of four probes · mixed 8 to 5':method===1?'Four probes · balanced spacing':'Four probes · one shared position';
    for(const el of all('[data-method]'))el.setAttribute('aria-pressed',Number(el.dataset.method)===method);
    for(const el of all('[data-n]'))el.setAttribute('aria-pressed',Number(el.dataset.n)===n);
    $('excess').textContent=fmt(ref.count-n-1);
    $('base').textContent=fmt(n+1);
    $('freq').textContent=fmt((n-1)/2);
    draw();
  }
  $('pick').onsubmit=e=>{e.preventDefault();n=Number($('candidate').value);update()};
  all('[data-method]').forEach(el=>el.onclick=()=>{method=Number(el.dataset.method);update()});
  all('[data-n]').forEach(el=>el.onclick=()=>{n=Number(el.dataset.n);update()});
  let pending;
  $('level').oninput=e=>{r=Number(e.target.value);$('radius').textContent=r.toFixed(2);cancelAnimationFrame(pending);pending=requestAnimationFrame(update)};
  $('reset').onclick=()=>{n=994009;r=3.5;method=0;update()};
  $('motion').onclick=()=>{run=!run;motion()};
  function showResults(){
    const key=$('sweep').value;
    archive[key].forEach(([errors,wrong,peak],i)=>{
      $('dec'+i).textContent=fmt(errors);$('sum'+i).textContent=fmt(wrong);
      $('peak'+i).textContent=peak<.001?peak.toExponential(2):fmt(peak,3);
      $('fill'+i).style.width=(wrong/5000)+'%';
    });
    const hits=archive[key][2][1];
    $('finding').textContent=hits?'The two layouts still give every prime decision correctly here, but '+fmt(hits)+' divisor sums round to the wrong integer.':'All 500,000 divisor sums round correctly with two layouts at this setting.';
  }
  $('sweep').onchange=showResults;
  $('try').onclick=()=>{r=Number($('sweep').value);method=2;update();$('demo').scrollIntoView({block:'start'})};
  update();motion();showResults();
}

// Ordered quartet counts grouped by the number of positive phase signs.
// The browser recomputes their coherent magnitude at each angle.
const phaseData={
  3:[663039,0,0,331968,0],
  27:[413559,207732,38184,188136,147396],
  81:[348531,243888,62316,147624,192648]
};
function magnitude(period,degrees){
  const eps=degrees*Math.PI/180;
  let re=0,im=0;
  phaseData[period].forEach((count,j)=>{
    re+=count*Math.cos((2*j-4)*eps);
    im+=count*Math.sin((2*j-4)*eps);
  });
  return Math.hypot(re,im);
}
if(typeof module!=="undefined")Object.assign(module.exports,{magnitude,phaseData});
if(typeof document!=="undefined"){
  const get=id=>document.getElementById(id), buttons=document.querySelectorAll('[data-cycle]');
  let cycle=81;
  function phaseDraw(){
    const theta=Number(get('phaseAngle').value),value=magnitude(cycle,theta),diff=value-994010;
    get('strength').textContent=value.toLocaleString('en-US',{minimumFractionDigits:3,maximumFractionDigits:3});
    get('angleText').textContent=theta.toFixed(3)+'°';
    get('phaseResult').textContent=diff>0?'Correct · composite':'Wrong call · prime';
    get('phaseResult').style.color=diff>0?'var(--teal)':'var(--gold)';
    get('delta').textContent=Math.abs(diff).toFixed(3)+(diff>0?' above':' below')+' the cutoff';
  }
  function chooseCycle(period){
    cycle=period;
    buttons.forEach(el=>el.setAttribute('aria-pressed',Number(el.dataset.cycle)===period));
    const tiles=get('phaseTiles');
    tiles.replaceChildren();
    for(let k=0;k<81;k++){
      const d=4*994009-(2*k+1)**2;
      const plus=d%3===1 || (period>=27 && d%27===18) || (period===81 && d%81===0);
      const el=document.createElement('i');el.className=plus?'plus':'minus';tiles.append(el);
    }
    phaseDraw();
  }
  buttons.forEach(el=>el.onclick=()=>chooseCycle(Number(el.dataset.cycle)));
  get('phaseAngle').oninput=phaseDraw;
  chooseCycle(cycle);
}
