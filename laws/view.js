'use strict';
const el=id=>document.getElementById(id),mint='#67f2da',dim='#acbedc',violet='#c0a8ff',peach='#ffbc91',D=observations;
const seq=(n,f)=>Array.from({length:n+1},(_,i)=>f(i/n,i));
const signed=(x,k=3)=>(x<0?'−':'+')+Math.abs(x).toFixed(k);
function setup(id){
 const can=el(id),w=can.clientWidth,h=can.clientHeight,d=Math.min(2,window.devicePixelRatio||1);
 if(can.width!==Math.round(w*d)||can.height!==Math.round(h*d)){can.width=Math.round(w*d);can.height=Math.round(h*d)}
 const c=can.getContext('2d');c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,w,h);c.lineCap='round';c.lineJoin='round';
 function line(ps,color,l=1,glow=0){c.beginPath();ps.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.strokeStyle=color;c.lineWidth=l;c.shadowBlur=glow;c.shadowColor=typeof color==='string'?color:mint;c.stroke();c.shadowBlur=0}
 function label(x,y,s,col=dim,align='center',k=13){c.font=k+'px ui-monospace,monospace';c.fillStyle=col;c.textAlign=align;c.fillText(s,x,y)}
 function gradient(x,y,t,u,colors){let g=c.createLinearGradient(x,y,t,u);colors.forEach((k,i)=>g.addColorStop(i/(colors.length-1),k));return g}
 return {c,w,h,line,label,gradient};
}
let P=.9999675790030694,choice=0,playing=!matchMedia('(prefers-reduced-motion: reduce)').matches,elapsed=0,last=0,raf;
function travel(a,b,p){return p===1?Math.log(b/a):Math.expm1((1-p)*Math.log(b/a))*Math.pow(a,1-p)/(1-p)}
function position(a,t,p){return p===1?a*Math.exp(t):a*Math.exp(Math.log1p((1-p)*t/Math.pow(a,1-p))/(1-p))}
const pList=[.9999675790030694,0,1];
function race(){
 const {c,w,h,line,label,gradient}=setup('race'),Y=y=>h-23-(h-45)*(y-1)/3;
 const t=(elapsed/3500%1)*1.25*travel(2,4,P);
 for(let i=1;i<=4;i++){let y=Y(i);line([[43,y],[w-20,y]],'#32436980');label(27,y+4,i)}
 const tone=y=>'hsl('+(271-36*(Math.pow(y,P)-1))+',92%,74%)';
 for(let i=1;i<=2;i++){
   const b=i*2,travelled=position(i,Math.min(t,travel(i,b,P)),P);
   const x=w*(i===1?.37:.72),length=w*.093;
   let ink=gradient(x,Y(i),x,Y(b),[tone(i),tone((i+b)/2),tone(b)]);
   c.globalAlpha=.11;c.fillStyle=ink;c.fillRect(x-length,Y(b),2*length,Y(i)-Y(b));c.globalAlpha=1;
   for(let j=0;j<22;j++){let y=i+(b-i)*j/22;line([[x-length,Y(y)],[x+length,Y(y)]],'#a8cdfa19')}
   for(let a of [-1,1])line([[x+a*length,Y(i)],[x+a*length,Y(b)]],'#91bbdf4d',1);
   line([[x,Y(i)],[x,Y(travelled)]],ink,2.4,10);
   let y=Y(travelled),col=tone(travelled);
   let beam=gradient(x-length,y,x+length,y,['#48e7ff00',col,'white',col,'#48e7ff00']);
   line([[x-length,y],[x+length,y]],beam,3.5,12);
   c.beginPath();c.arc(x,y,4,0,Math.PI*2);c.fillStyle='#fff';c.shadowBlur=17;c.shadowColor=col;c.fill();c.shadowBlur=0;
   label(x,Y(b)-10,i+' to '+b,travelled>=b-1e-8?mint:'#e6ecff');
 }
 label(w*.36,h*.27,'Height',dim);
}
function frame(time){if(!playing)return;if(last)elapsed+=Math.min(100,time-last);last=time;race();raf=requestAnimationFrame(frame)}
function start(){cancelAnimationFrame(raf);last=0;el('animate').textContent=playing?'Pause':'Play';if(playing)raf=requestAnimationFrame(frame);else race()}
el('animate').onclick=()=>{playing=!playing;start()};
const speeds=[...document.querySelectorAll('#speeds button')];
function setLaw(i){
 P=pList[i];choice=i;speeds.forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
 el('one').textContent=travel(1,2,P).toFixed(6);el('two').textContent=travel(2,4,P).toFixed(6);
 el('law').textContent=['v(y) = y^0.999968','v(y) = 1','v(y) = y'][i];
 el('explanation').textContent=['The second trip is twice as long in space. It takes only 0.00225% longer because the pulse speeds up as it climbs.','At constant speed, the second trip takes twice as much time. The two arrivals separate.','Both trips take exactly ln 2 time units. This is the ideal profile the fitted law nearly recovers.'][i];
 elapsed=playing?0:2000;race()
}
speeds.forEach((b,i)=>b.onclick=()=>setLaw(i));
function wall(x,c){return c.reduce((s,y,j)=>s+[1,5,10,10,5,1][j]*y*x**j*(1-x)**(5-j),0)}
function family(){
 const k=+el('bend').value,row=D.family[k];
 el('current').textContent='q = '+(row.q?signed(row.q,4):'0');
 el('bend').setAttribute('aria-valuetext',el('current').textContent);
 document.querySelectorAll('[data-pick]').forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.pick===k)));
 el('first').textContent=row.fit_1_8.toFixed(5)+' Hz';el('next').textContent=row.rms_9_14.toFixed(3)+' Hz';
 el('speedNote').textContent='Speed at height 2 is '+row.speed_at_2.toFixed(5)+' · exponent p = '+row.p.toFixed(5);
 el('score').textContent='The eight decay rates vary by '+(100*row.decay_cv).toFixed(4)+'% around their mean (relative standard deviation).';
 const {c,w,h,line,label}=setup('walls'),X=t=>48+(w-74)*t,Y=y=>15+(h-37)*(1.16-y)/.46;
 for(const y of [.75,.85,.95,1.05,1.15]){label(39,Y(y)+4,y.toFixed(2),dim,'right');line([[X(0),Y(y)],[X(1),Y(y)]],'#42597e55')}
 for(let i=0;i<=5;i++)label(X(i/5),h-3,(i/10).toFixed(1));
 const all=D.family.map(q=>seq(90,x=>[X(x),Y(wall(x,q.c))]));
 all.forEach(ps=>line(ps,'#b4a1ff52',1.1));
 line(all[k],mint,3,10);c.setLineDash([4,5]);line(seq(90,t=>[X(t),Y(Math.sqrt(1-.25*t*t))]),'#fff',1.45);c.setLineDash([]);
 let {c:pen,w:W,h:H,line:L,label:T}=setup('errors'),errs=row.err.slice(8),unit=Math.max(...errs.map(Math.abs)),base=H*.475;
 L([[5,base],[W-5,base]],'#536786');
 errs.forEach((v,j)=>{let x=(.5+j)*W/6,y=base-v*(base-25)/unit;
  pen.fillStyle=v<0?peach:mint;pen.beginPath();pen.roundRect(x-W*.04,Math.min(base,y),W*.08,Math.max(1,Math.abs(y-base)),3);pen.fill();
  T(x,v<0?y+15:y-7,signed(v,unit>9?1:2),v<0?peach:mint);T(x,H-4,j+9)
 });
}
el('bend').oninput=family;
document.querySelectorAll('[data-pick]').forEach(b=>b.onclick=()=>{el('bend').value=b.dataset.pick;family()});
function topChange(){
 let s=D.sweep[+el('top').value];el('top').setAttribute('aria-valuetext',s.h.toFixed(1));
 el('heightValue').textContent=s.h.toFixed(1);el('countgood').textContent=s.n+' / 30';
 el('ratio').textContent='Nominal index ratio '+s.contrast.toFixed(2)+' to 1';
 const {w,h,c,line,gradient,label}=setup('chamber'),X=w*.42,Y=y=>h-17-(h-36)*(y-.65)/9.35;
 const gap=Math.min(40,w*.14),floor=t=>Y(Math.sqrt(1-.25*t*t)),contour=seq(60,t=>[X-gap+2*gap*t,floor(t)]);
 for(let i of [2,4,6,8,10]){label(X-gap-20,Y(i)+4,i);line([[X-gap-5,Y(i)],[X+gap+6,Y(i)]],'#364e76')}
 const g=gradient(0,Y(1),0,Y(s.h),['#b285f8c9','#4972e3b0','#68ffdb4d']);
 c.beginPath();c.moveTo(X-gap,Y(s.h));contour.forEach(([x,y])=>c.lineTo(x,y));c.lineTo(X+gap,Y(s.h));c.closePath();c.fillStyle=g;c.fill();
 line(contour,mint,2.5,10);
 for(const i of [-1,1])line([[X+gap*i,Y(s.h)],[X+gap*i,floor((i+1)/2)]],violet,1.3);
 line([[X-gap-4,Y(s.h)],[X+gap+4,Y(s.h)]],mint,2.5,7);
 label(X+gap+12,Y(s.h)+5,'H = '+s.h.toFixed(1),mint,'left');
 for(let i=1.15;i<s.h;i*=1.13)line([[X-gap,Y(i)],[X+gap,Y(i)]],'#d1effe5c');
 const box=el('modebar');box.replaceChildren();
 const inspect=i=>el('modeinfo').textContent='Tone '+(i+1)+' · '+signed(s.err[i])+' Hz';
 s.err.forEach((err,i)=>{
   let a=document.createElement('span');a.textContent=i+1;a.className=(Math.abs(err)>1?'fail ':'')+(i<8?'fitted':'');
   a.tabIndex=0;a.setAttribute('aria-label','Tone '+(i+1)+' error '+signed(err,4)+' Hz');a.onfocus=a.onmouseenter=a.onclick=()=>inspect(i);box.appendChild(a);
 });
 inspect(Math.min(29,s.n));
}
el('top').oninput=topChange;
setLaw(0);start();family();topChange();
window.addEventListener('resize',()=>{race();family();topChange()});
