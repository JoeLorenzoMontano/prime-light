'use strict';
const $=id=>document.getElementById(id),D=labData,mint='#6ef4d7',purple='#c4adff',orange='#ffb273',gray='#aebbd7';
const pretty=(x,k=3)=>x.toLocaleString('en-US',{minimumFractionDigits:k,maximumFractionDigits:k});
const rms=arr=>Math.sqrt(arr.reduce((a,b)=>a+b*b,0)/arr.length);
const S=(n,f)=>Array.from({length:n+1},(_,i)=>f(i/n,i));
const choices=[...document.querySelectorAll('.switches button')];
let model=0,extended=false,timer;
const open=()=>model===0||model===3;
const labels=[
 ['Open guide','14,456 distinct walls','Eleven searches found the arc','Eleven of twelve runs ended within 0.01% of a unit radius from the same circular arc, after mirroring. One settled elsewhere and missed the test tones by 612 Hz RMS.','The winning wall missed by at most 0.00234% of the radius. The known exact arc performs even better.'],
 ['Reflecting 3D cavity','8,192 initial shapes','The ceiling fit too much','The sculpted ceiling matched the eight starting tones closely. All six later predictions came in too low.','A plain rectangular box did better on the same six tones, with 2,255 Hz RMS error.'],
 ['Fixed-edge drum','5,417 distinct outlines','Similar shapes, poor predictions','Five finalists converged to similar outlines. The best nearly merged tones 8 and 9, missing a gap of about 2,339 Hz.','As a check, the same method recovered a synthetic hidden drum to 0.000635 Hz RMS on six withheld tones.'],
 ['Open guide · wider filter','Same wall and clock','The ordering breaks down','Twelve weak vibrations sit among the first fourteen selected tones. Counting them too shifts the sequence from tone 4 onward.','This setting counts positive decay rates below 1.5 in the same band. Fast transients remain excluded.']
];
function canvas(id){
 const el=$(id),w=el.clientWidth,h=el.clientHeight,px=Math.min(2,devicePixelRatio||1);
 el.width=Math.round(w*px);el.height=Math.round(h*px);
 const c=el.getContext('2d');c.scale(px,px);c.lineCap='round';c.lineJoin='round';
 function line(pts,ink,width=1,glow=0,fill=null){
  c.beginPath();pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));
  if(fill){c.fillStyle=fill;c.fill()}
  if(!ink)return;c.strokeStyle=ink;c.lineWidth=width;c.shadowBlur=glow;c.shadowColor=ink;c.stroke();c.shadowBlur=0;
 }
 function txt(x,y,t,ink=gray,align='center'){c.textAlign=align;c.fillStyle=ink;c.font='13px ui-monospace,monospace';c.fillText(t,x,y)}
 const gradient=(x,y,a,b,cols)=>{let g=c.createLinearGradient(x,y,a,b);cols.forEach((col,i)=>g.addColorStop(i/(cols.length-1),col));return g};
 return {c,w,h,line,txt,gradient};
}
function geometry(){
 let {c,w,h,line,txt,gradient}=canvas('geo'),step=+$('scrub').value;
 const mix=gradient(w*.1,h*.3,w*.9,h*.7,[mint,'#74caff',purple,'#fd9fce']);
 $('phase').textContent=step===0?'First draw':step===1?'Initial best':step<=17?'Generation '+(step-1):['Shortlist','Refine','Final wall'][step-18];
 if(open()){
  const arc=x=>Math.sqrt(1-.25*x*x),bz=(x,a)=>a.reduce((s,y,i)=>s+y*[1,5,10,10,5,1][i]*x**i*(1-x)**(5-i),0);
  const X=x=>w*(.15+.70*x),Y=y=>h*(.07+.83*(1.405-y)/.875);
  const p=x=>[X(x),Y(arc(x))];
  const winner=D.frames[11][step],curve=x=>[X(x),Y(bz(x,winner))];
  const fill=gradient(0,0,0,h,['#4fe8ff00','#3caaf225','#70ffd51a']);
  line([[X(0),0],...S(100,curve),[X(1),0]],null,1,0,fill);
  for(let j=1;j<=18;j++){
    let t=j/19;line(S(90,x=>[X(x),Y(bz(x,winner))*t]),'rgba(106,205,255,'+(.04+.18*t)+')');
  }
  for(let j=0;j<=24;j++)line([[X(j/24),0],curve(j/24)],j%24?'#84b4ec24':'#85c8ff96',j%24?1:1.6);
  for(let a of D.frames)line(S(100,x=>[X(x),Y(bz(x,a[step]))]),'#c3a5ff91',1.45,3);
  line(S(100,curve),mint,3.2,12);
  c.setLineDash([4,6]);line(S(100,p),'#ffffffcc',1.1);c.setLineDash([]);
  for(let j=0;j<6;j++){const [x,y]=curve(j/5);c.beginPath();c.arc(x,y,3.4,0,Math.PI*2);c.fillStyle=mint;c.fill()}
  txt(w*.5,17,'OPEN OUTLET','#b2ddfc');txt(w*.5,h-5,'Lower wall  ·  schematic axes');
  $('keygeo').innerHTML='<div class="key2"><span style="--k:'+mint+'">Winner</span><span style="--k:'+purple+'">Other runs</span><span style="--k:white">Unit arc</span></div>';
  if(model===3)$('keygeo').innerHTML+='<span>Filter changed</span>';
 }else if(model===1){
   let [b,v,a,q,d,e,f,g]=D.roof;
   function point(u,r,z=1){
    let x=u*2-1,y=r*2-1,P=t=>(3*t*t-1)/2;
    let height=v*Math.exp(a*x+q*y+d*x*y+e*P(x)+f*P(y)+g*P(x)*y);
    return [.83*(u-.5)-.68*b*(r-.5),.31*(u-.5)+.38*b*(r-.5)-z*height*.84];
   }
   const coords=S(50,x=>S(50,y=>point(x,y))).flat().concat([point(1,1,0)]);
   let mi=Math.min(...coords.map(p=>p[1])),ma=Math.max(...coords.map(p=>p[1])),k=Math.min(w*.67,h*.9/(ma-mi));
   const P=(u,v,z)=>{let [x,y]=point(u,v,z);return [w/2+x*k,h/2+k*(y-(mi+ma)/2)]};
   for(let f of [u=>[1,u],u=>[u,1]]){
    for(let i=0;i<=20;i++)line(S(50,t=>P(...f(t),i/20)),'#8194ff62');
    for(let i=0;i<=27;i++)line([P(...f(i/27),0),P(...f(i/27),1)],'#9acfff50');
    line(S(50,t=>P(...f(t),0)),purple,2,9);
   }
   for(let j=0;j<30;j++){
    let pts=S(50,x=>P(x,j/30,1)).concat(S(50,x=>P(1-x,(j+1)/30,1)));
    line(pts,null,1,0,'#12354b');line(S(50,x=>P(x,j/30,1)),mix,1.2);
   }
   for(let j=0;j<=30;j++)line(S(60,t=>P(j/30,t,1)),'#a3dfff77');
   for(let i of [0,1]){line(S(70,t=>P(t,i,1)),mint,1.8,9);line(S(70,t=>P(i,t,1)),purple,1.8,8)}
   $('keygeo').textContent='Winning 3D roof • oblique projection';
 }else{
  let [a,b,c0,d,e,f,g]=D.drum;
  function xy(t,r){let z=2*Math.PI*t,R=Math.exp(a*Math.cos(2*z)+b*Math.cos(3*z)+c0*Math.sin(3*z)+d*Math.cos(4*z)+e*Math.sin(4*z)+f*Math.cos(5*z)+g*Math.sin(5*z)),k=R*r*Math.min(h*.37,w*.4);return [w/2+k*Math.cos(z),h*.5-k*Math.sin(z)]}
  line(S(240,t=>xy(t,1)),mint,2,20,'#152d47');
  for(let j=1;j<=25;j++)line(S(200,t=>xy(t,j/25)),j===25?mix:'#86c9ff55',j===25?3:1);
  for(let j=0;j<60;j++)line([xy(j/60,0),xy(j/60,1)],'#b19ffb42');
  $('keygeo').textContent='Winning drum • top view at equal x and y scales';
 }
}
function stop(){clearInterval(timer);timer=null;$('play').textContent='Replay'}
$('play').onclick=()=>{
 if(timer){stop();return}
 if(+$('scrub').value===20)$('scrub').value=0;
 $('play').textContent='Pause';geometry();
 timer=setInterval(()=>{$('scrub').stepUp();geometry();if(+$('scrub').value===20)stop()},370);
};
$('scrub').oninput=()=>{stop();geometry()};
function bars(){
 const {c,w,h,line,txt}=canvas('profile'),n=extended?30:14;
 const arr=D.models[model].slice(0,n),err=arr.map((v,i)=>v-D.target[i]);
 let limit=Math.max(...err.map(Math.abs)),j=+$('which').value-1,y=h/2-6,x0=54,dx=(w-x0-5)/n;
 const x=i=>x0+(i+.5)*dx;
 c.fillStyle='#acccff13';c.fillRect(x0+dx*j,8,dx,h-12);
 for(let i of [-1,0,1]){let yy=y-i*(y-18);line([[x0,yy],[w,yy]],i?'#283550':'#607188');txt(x0-7,yy+4,i?(i>0?'+':'−')+(limit<1?limit.toFixed(2):Math.round(limit)):'0',gray,'right')}
 err.forEach((v,i)=>{let tint=i<8?purple:mint;c.fillStyle=tint;let a=(y-18)*v/limit;c.globalAlpha=i===j?1:.8;let size=dx*.5;c.beginPath();c.roundRect(x(i)-size/2,Math.min(y,y-a),size,Math.max(.9,Math.abs(a)),Math.min(4,size/2));c.fill();c.globalAlpha=1;
 if(i===j||((i===0||(i+1)%(dx>26?1:dx>13?2:5)===0)&&Math.abs(i-j)*dx>19))txt(x(i),h-4,i+1,i===j?'white':gray)});
 $('picked').textContent='Tone '+(j+1)+' · '+(j<8?'fit':j<14?'held out':'extension');
 $('delta').textContent=(err[j]>=0?'+':'−')+pretty(Math.abs(err[j]))+' Hz';
 $('landing').textContent='Target '+pretty(D.target[j])+' Hz · Prediction '+pretty(arr[j])+' Hz';
 $('which').setAttribute('aria-valuetext',$('picked').textContent);
 $('rows').innerHTML=arr.map((v,i)=>'<tr><td>'+(i+1)+'</td><td>'+pretty(D.target[i])+'</td><td>'+pretty(v)+'</td><td>'+pretty(err[i])+'</td></tr>').join('');
 $('units').textContent=extended?'Tones 9–30 · '+pretty(rms(err.slice(8)))+' Hz RMS':'Prediction minus target · Hz';
}
function redraw(){
 const [title,total,headline,note,fit]=labels[model];
 $('modelname').textContent=title;$('total').textContent=total;$('headline').textContent=headline;$('summary').textContent=note;
 const a=D.models[model].map((v,i)=>v-D.target[i]),test=rms(a.slice(8,14));
 $('score').innerHTML=pretty(test,test<1?3:1)+' <span>Hz RMS</span>';
 $('fit').textContent='Fit error on tones 1–8 was '+pretty(rms(a.slice(0,8)),2)+' Hz RMS. '+fit;
 $('timeline').hidden=!open();$('more').hidden=model!==0;
 $('more').textContent=extended?'Show first 14':'Extend to 30 tones';$('more').setAttribute('aria-pressed',String(extended));
 $('which').max=extended?30:14;
 choices.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===model)));
 geometry();bars();
}
choices.forEach((b,i)=>b.onclick=()=>{stop();model=i;extended=false;$('scrub').value=20;redraw()});
$('more').onclick=()=>{extended=!extended;$('which').max=extended?30:14;$('which').value=extended?30:9;redraw()};
$('which').oninput=bars;
$('profile').onclick=e=>{const w=$('profile').clientWidth;$('which').value=Math.floor((e.offsetX-54)/(w-59)*(extended?30:14))+1;bars()};
function pickup(){
 let {c,w,h,line,txt}=canvas('pickup'),i=+$('noise').value,n=D.noise[i],v=n.trace;
 $('snr').textContent=['None','0.0001%','0.001%','0.01%','0.1%','1%'][i];
 $('noise').setAttribute('aria-valuetext',$('snr').textContent);
 $('found').textContent=n.matched+' / '+n.n;
 let count=n.minimum===n.maximum?n.minimum:n.minimum+'–'+n.maximum;
 $('detail').textContent='The estimator found '+count+' tones in the selected band. '+(n.rmse?'Median error on tones 9–30 was '+pretty(n.rmse)+' Hz RMS.':i?'Missing tones prevent an ordered comparison.':'Tiny extra components passed the original threshold.');
 let A=Math.max(...v.map(Math.abs)),left=22,right=w-22;
 line([[left,h*.24],[right,h*.24]],'#42526e');
 line(v.map((s,j)=>[left+(right-left)*j/(v.length-1),h*(.24-.215*s/A)]),mint,1.7,5);
 let y=h*.705;line([[left,y],[right,y]],'#495975');
 for(let [a,k] of [[D.target,1],[n.first,-1]])for(let f of a){
  let x=left+(right-left)*(f-5000)/46000;line([[x,y-k*3],[x,y-k*.122*h]],k===1?mint:purple,1.9,4);
 }
 for(let f of [5,20,35,51])txt(left+(right-left)*(f-5)/46,h-8,f+'k',gray);
}
$('noise').oninput=pickup;
window.addEventListener('resize',()=>{geometry();bars();pickup()});
redraw();pickup();
