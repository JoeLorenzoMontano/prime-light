'use strict';
const $=id=>document.getElementById(id),TAU=2*Math.PI,AQUA='#70f5db',PEACH='#ffba79',IRIS='#c19cff',INK='#9ba9c4';
let opts,calc,scan,pos,now,worker,progress,move=!matchMedia('(prefers-reduced-motion: reduce)').matches;
let zeroes=[],deep=[],spin=0,last=0,anim=null,traceData;
const db=p=>10*Math.log10(Math.max(p,1e-24)),stat=x=>x<.0001?x.toExponential(2):x.toFixed(5);
const nearest=(arr,t)=>arr.reduce((a,b)=>Math.abs(a.t-t)<=Math.abs(b.t-t)?a:b);
const M=(t,f)=>t.toFixed(f);
function box(id){
 const canvas=$(id),c=canvas.getContext('2d'),w=canvas.clientWidth,h=canvas.clientHeight,ratio=Math.min(devicePixelRatio,2)
 if(canvas.width!==Math.round(w*ratio)||canvas.height!==Math.round(h*ratio)){canvas.width=Math.round(w*ratio);canvas.height=Math.round(h*ratio)}
 c.setTransform(ratio,0,0,ratio,0,0);c.clearRect(0,0,w,h);c.font='11px monospace';c.lineWidth=1;return [c,w,h]
}
function line(c,x,y,X,Y,color){c.strokeStyle=color;c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);c.stroke()}
function dot(c,x,y,r,color){c.beginPath();c.arc(x,y,r,0,TAU);c.fillStyle=color;c.fill()}
function txt(c,x,y,s,color=INK,align='left'){c.fillStyle=color;c.textAlign=align;c.fillText(s,x,y)}
function rings(){
 if(!now)return
 const [c,w,h]=box('rings'),R=Math.min(w*.35,h*.466),a=R/2,cx=w/2,cy=h/2
 const count=Math.min(380,Math.round(a*3))
 const co=Math.cos(spin),si=Math.sin(spin)
 const colors=[PEACH,AQUA]
 c.save();c.translate(cx,cy)
 // A radial slice of the dipole. Follow the exact field on the smooth profile.
 // In the layered case, display the measured complex samples at their radii.
 let stepped=!!opts.layers,n=now.u.length-1
 for(let k=0;k<count;k++){
   let q=1+(k+.5)/count,z=q*a,j=Math.round((q-1)*n)
   let val=stepped?(now.u[j]*co-now.v[j]*si):Math.cos(spin-pos*Math.log(q))/Math.sqrt(q)
   const alpha=Math.abs(val),i=+(val>0),grad=c.createLinearGradient(-z,0,z,0)
   grad.addColorStop(0,colors[1-i]);grad.addColorStop(.5,'#10162c');grad.addColorStop(1,colors[i])
   c.globalAlpha=.055+.91*alpha*alpha;c.strokeStyle=grad;c.lineWidth=a/count+.65;c.beginPath();c.arc(0,0,z,0,TAU);c.stroke()
 }
 c.globalAlpha=1;c.lineWidth=1
 for(let r of [a,R]){
   c.strokeStyle='#c6e8ff93';c.beginPath();c.arc(0,0,r,0,TAU);c.stroke()
 }
 c.setLineDash([3,5]);line(c,-R-6,0,R+6,0,'#c4deff75');line(c,0,-R-5,0,R+5,'#becfea4d');c.setLineDash([])
 let step=Math.max(1,Math.ceil(n/20))
 for(let j=0;j<=n;j+=step){let x=a*(1+j/n);dot(c,x,0,1.45,'#fff')}
 txt(c,0,-3,'n ∝ 1/r','#d5f5ff','center');txt(c,0,13,'TE · ℓ = 1',INK,'center')
 txt(c,-R-10,4,'−x',INK,'right');txt(c,R+10,4,'+x')
 c.restore()
 txt(c,14,14,'2 → 1',AQUA);txt(c,w-14,h-6,stepped?'sampled field':(pos>200?'fine fringes*':'a → 2a'),INK,'right')
}
function chain(){
 const [c,w,h]=box('vectors'),pts=now.track
 const xs=pts.map(r=>r[0]),ys=pts.map(r=>r[1]),l=Math.min(...xs),r=Math.max(...xs),u=Math.max(...ys),b=Math.min(...ys)
 const k=Math.min((w-53)/(r-l),(h-35)/(u-b)),X=x=>w/2+k*(x-(r+l)/2),Y=y=>h/2-k*(y-(b+u)/2)
 c.setLineDash([2,5]);line(c,X(0),0,X(0),h,'#7585ab65');line(c,0,Y(0),w,Y(0),'#7585ab65');c.setLineDash([])
 txt(c,13,15,'Im');txt(c,w-16,h-7,'Re',INK,'right')
 for(let i=1;i<pts.length;i++){
   const p=pts[i-1],q=pts[i],f=i/pts.length
   const col='hsl('+(169+141*Math.sqrt(f))+',92%,74%)'
   c.lineWidth=pts.length>140?.92:1.5;c.shadowColor=col;c.shadowBlur=pts.length>140?0:4
   line(c,X(p[0]),Y(p[1]),X(q[0]),Y(q[1]),col);c.shadowBlur=0
   if(pts.length<150)dot(c,X(q[0]),Y(q[1]),1.45,col)
 }
 c.lineWidth=2;c.setLineDash([4,4]);line(c,X(0),Y(0),X(now.x),Y(now.y),PEACH);c.setLineDash([])
 c.beginPath();c.arc(X(0),Y(0),7,0,TAU);c.strokeStyle=AQUA;c.stroke();dot(c,X(now.x),Y(now.y),3.7,PEACH)
}
function graph(){
 if(!scan)return
 const [c,w,h]=box('chart'),L=37,R=w-15,T=9,D=h-24,dx=(R-L)/(opts.hi-opts.lo)
 const X=t=>L+(t-opts.lo)*dx,Y=p=>T+(20-Math.max(-80,Math.min(20,db(p))))*(D-T)/100
 for(let i=-80;i<=20;i+=20){
   let y=Y(10**(i/10));c.setLineDash(i===-20?[4,5]:[]);line(c,L,y,R,y,i===-20?'#8b96ae':'#2a2f40');txt(c,L-8,y+4,String(i),INK,'right')
 }
 c.setLineDash([])
 for(let t=opts.lo;t<=opts.hi;t+=w<620?20:10){txt(c,X(t),h-6,t,INK,'center')}
 if($('truth').checked){
  c.setLineDash([3,4]);for(let e of zeroes)line(c,X(e.t),T,X(e.t),D,'#bc97ff7a');c.setLineDash([])
 }
 // Place refined minima between the neighboring grid samples.
 const pts=traceData
 c.beginPath()
 for(let i=0;i<pts.length;i+=2)c.lineTo(X(pts[i]),Y(pts[i+1]))
 c.strokeStyle='#87c7ff';c.lineWidth=w<600?1:1.5;c.stroke()
 for(let e of deep)dot(c,X(e.t),Y(e.p),w<600?1.65:2.5,AQUA)
 c.lineWidth=1;line(c,X(pos),T,X(pos),D,PEACH);dot(c,X(pos),Y(now.p),4,PEACH)
}
function drive(v){
 if(!scan)return
 pos=Math.max(opts.lo,Math.min(opts.hi,v));$('t').value=pos;now=calc(pos,true)
 $('drive').textContent=M(pos,6)
 $('power').textContent=M(db(now.p),2)+' dB'
 $('condition').textContent=now.p<.01?'Below threshold':'Above threshold'
 $('wave').textContent='λ₀ ≈ '+M(1550*Math.hypot(750,1.5)/Math.hypot(pos,1.5),2)+' nm'
 let ref=nearest(zeroes,pos)
 $('match').textContent=$('truth').checked?'Nearest zero '+M(ref.t,6)+'  ·  Δt '+stat(Math.abs(ref.t-pos)):'Reference overlay hidden'
 chain();rings();graph()
}
function result(res,first){
 scan=res
 const seen=new Set(),errors=[]
 deep=scan.events.filter(e=>e.p<.01)
 zeroes=references[opts.lo].map(t=>({t}))
 for(let e of deep){
  const q=nearest(zeroes,e.t),err=Math.abs(q.t-e.t)
  if(err<=.05&&!seen.has(q.t)){errors.push(err);seen.add(q.t);e.reference=q.t}
 }
 const pairs=Array.from(scan.curve,(p,i)=>[opts.lo+.01*i,p])
 // Replace the original center grid point by its refined value.
 for(let e of scan.events)pairs[Math.round((e.t-opts.lo)*100)]=[e.t,e.p]
 traceData=pairs.flat()
 const avg=errors.length?stat(errors.reduce((a,b)=>a+b,0)/errors.length):'—'
 const visible=$('truth').checked
 $('stats').innerHTML=[['Matches',visible?errors.length+' / '+zeroes.length:'Hidden'],['Extra dips',visible?deep.length-errors.length:'—'],['Missed zeros',visible?zeroes.length-errors.length:'—'],['Mean |Δt|',visible?avg:'—']].map(([key,val])=>'<div><small>'+key+'</small><strong>'+val+'</strong></div>').join('')
 $('count').textContent=deep.length+' deep / '+scan.events.length+' minima'
 $('angle').textContent=opts.phase.toFixed(3)+' rad'
 $('samples').textContent=opts.size/2+1+' radial readings'
 $('context').textContent=(opts.layers?'The solver propagates the field across '+opts.layers+' constant-index layers with '+(opts.vacuum?'an outgoing free-space boundary. ':'a matched exit. '):'The smooth profile gives exact traveling waves in the model. ')+(opts.read==='taper'||opts.read==='raw'?'Adjacent virtual readings alternate in sign. ':'All virtual readings have positive receiver weights. ')+(opts.phase?'The phase error accumulates on each reuse of the outer reading. ':'')+(opts.lo===700?'*The fine fringes exceed display resolution. The detector uses the full complex values.':'')
 $('chart').style.opacity='1'
 drive(first?scan.events[0].t:pos)
}
function run(first=false){
 clearTimeout(progress);if(!Number.isFinite(pos))first=true
 const lo=+$('band').value
 $('exit').disabled=+$('layers').value===0
 if($('exit').disabled)$('exit').checked=false
 opts={lo,vacuum:$('exit').checked,hi:lo===10?100:800,phase:+$('phase').value,layers:+$('layers').value,read:$('read').value,size:+$('size').value}
 $('t').min=lo;$('t').max=opts.hi
 $('angle').textContent=opts.phase.toFixed(3)+' rad'
 if(worker)worker.terminate()
 $('count').textContent='Scanning…';$('chart').style.opacity='.5'
 scan=null;calc=ShellPhysics.model(opts)
 function fallback(){result(ShellPhysics.scan(opts),first)}
 try{
  worker=new Worker('field.js')
  worker.onmessage=e=>{worker.terminate();worker=null;result(e.data,first)}
  worker.onerror=e=>{e.preventDefault();worker.terminate();worker=null;fallback()}
  worker.postMessage(opts)
 }catch(e){fallback()}
}
function setup(hi=false,L=0,s=0,read='taper',vacuum=false){
 $('exit').checked=vacuum
 $('band').value=hi?700:10
 $('size').innerHTML=(hi?[128,256,512]:[8,16,32,64,128]).map(n=>'<option>'+n+'</option>').join('')
 $('size').value=hi?512:64
 $('layers').innerHTML=(hi?[0,256,512,1024]:[0,8,16,32,64,128]).map(n=>'<option value="'+n+'">'+(n?n+' layers':'Smooth')+'</option>').join('')
 $('layers').value=L;$('read').value=read;$('phase').value=s
 run(true)
}
$('exit').onchange=$('size').onchange=$('read').onchange=$('layers').onchange=()=>run()
$('band').onchange=()=>setup(+$('band').value===700)
$('phase').oninput=()=>{clearTimeout(progress);$('angle').textContent=(+$('phase').value).toFixed(3)+' rad';progress=setTimeout(()=>run(),130)}
$('cal').onclick=()=>{$('phase').value=0;run()}
$('truth').onchange=()=>{if(scan)result(scan,false)}
$('reset').onclick=()=>{$('truth').checked=true;setup()}
$('coarse').onclick=()=>setup(false,8)
$('air').onclick=()=>setup(false,64,0,'taper',true)
$('fine').onclick=()=>setup(false,64)
$('slip').onclick=()=>setup(false,0,.05)
$('higher').onclick=()=>setup(true)
$('oneside').onclick=()=>{$('read').value='same';run()}
$('t').oninput=()=>drive(+$('t').value)
$('find').onclick=()=>{if(scan)drive(nearest(scan.events,pos).t)}
$('prev').onclick=()=>{if(scan)drive(([...scan.events].reverse().find(e=>e.t<pos-.00001)||scan.events.at(-1)).t)}
$('nextmin').onclick=()=>{if(scan)drive((scan.events.find(e=>e.t>pos+.00001)||scan.events[0]).t)}
function seek(e){
 let r=$('chart').getBoundingClientRect()
 drive(opts.lo+(e.clientX-r.left-37)/(r.width-52)*(opts.hi-opts.lo))
}
$('chart').onpointerdown=seek
$('chart').onpointermove=e=>{if(e.buttons===1)seek(e)}
function animate(ms){
 if(!move)return
 if(ms-last>41&&now&&scan&&!document.hidden){
  spin+=Math.min(ms-last,90)*.0017;last=ms;rings()
 }
 anim=requestAnimationFrame(animate)
}
function play(){cancelAnimationFrame(anim);$('pause').textContent=move?'Ⅱ  Pause':'▶ Play';if(move)animate(0)}
$('pause').onclick=()=>{move=!move;play()}
window.onresize=()=>{if(scan)drive(pos)}
document.addEventListener('visibilitychange',()=>{if(document.hidden)cancelAnimationFrame(anim);else play()})
$('comb').innerHTML=[['Closed shell · dipole',IRIS,Array.from({length:15},(_,i)=>i*Math.PI/Math.LN2)],['Zeta zeros',AQUA,references[10]]].map(([s,col,row],k)=>'<g transform="translate(4 '+(k*54)+')"><text font-size="12" y="14" fill="'+col+'">'+s+'</text><path d="M0 35H372" stroke="#374359"/>'+row.filter(t=>t>10&&t<60).map(t=>'<path d="M'+(t-10)*7.44+' 23v24" stroke-width="2" stroke="'+col+'"/>').join('')+'</g>').join('')
$('noise').innerHTML=[[0,2000],[.001,2000],[.005,2000],[.01,1999],[.025,1328],[.05,107],[.1,0]].map(([s,n])=>'<div class="trial"><span>'+s.toFixed(3)+' rad</span><div><i style="width:'+n/20+'%"></i></div><span>'+n+' / 2000</span></div>').join('')
setup();play()
