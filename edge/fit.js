'use strict';
// Small tensor-product interpolation stencil. Positions are in grid units.
const clip=(x,a,b)=>Math.max(a,Math.min(b,x))
function stencil(v) {
 const first=clip(Math.floor(v)-1,0,9),t=v-first
 return [first,[-(t-1)*(t-2)*(t-3)/6,t*(t-2)*(t-3)/2,-t*(t-1)*(t-3)/2,t*(t-1)*(t-2)/6]]
}
function rates(r,k){
 const [i,a]=stencil((r-.98)*300),[j,b]=stencil((k-.94)*100)
 const z=[0,0,0,0,0,0]
 for(let x=0;x<4;x++)for(let y=0;y<4;y++){
  const v=atlas.grid[i+x][j+y],w=a[x]*b[y]
  for(let p=0;p<6;p++)z[p]+=w*v[p]
 }
 return z
}
function best(train,free){
 let bestErr=Infinity,ans
 function test(r,k){
  let a=0,b=0,e=0
  const v=rates(r,k)
  for(let i=0;i<train.length;i++){a+=train[i]*v[i];b+=v[i]*v[i]}
  const scale=free?clip(a/b,900,1100):1000
  for(let i=0;i<train.length;i++)e+=(scale*v[i]-train[i])**2
  if(e<bestErr){bestErr=e;ans=[r,k,scale]}
 }
 for(let i=0;i<=40;i++)for(let j=0;j<=(free?40:0);j++)test(.98+i*.001,free?.94+j*.003:1)
 let dr=.001,dk=.003
 for(let m=0;m<15;m++){
   let [r,k]=ans
   dr/=2;dk/=2
   for(let i=-4;i<=4;i++)for(let j=free?-4:0;j<=(free?4:0);j++)
    test(clip(r+i*dr,.98,1.02),free?clip(k+j*dk,.94,1.06):1)
 }
 return ans
}
// UI
const $=id=>document.getElementById(id),knobs=['r','k','s'].map($)
let mode=0,shown=false
function draw(r,k,goal){
 const c=$('arc'),dpr=Math.min(devicePixelRatio||1,2),w=c.clientWidth,h=c.clientHeight
 c.width=Math.round(w*dpr);c.height=Math.round(h*dpr)
 const g=c.getContext('2d');g.scale(dpr,dpr)
 const unit=Math.min((w-70)/.5,(h-32)/.36),left=(w-.5*unit)/2,hi=1.17
 const X=x=>left+unit*x,Y=y=>14+(hi-y)*unit
 const base=(x,r,k)=>Math.sqrt(r*r-k*x*x)
 function edge(a,b,dy=0){
  const p=new Path2D()
  for(let j=0;j<=100;j++){let x=j/200;p.lineTo(X(x),Y(base(x,a,b)+dy))}
  return p
 }
 function line(x1,y1,x2,y2,col,width=1){
  g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.strokeStyle=col;g.lineWidth=width;g.stroke()
 }
 g.textAlign='right';g.font='11px monospace'
 for(let n=85;n<=115;n+=5){let y=Y(n/100);line(X(0)-5,y,X(.5)+5,y,'#263554');g.fillStyle='#8d9dbb';g.fillText((n/100).toFixed(2),X(0)-10,y+3)}
 for(let j=0;j<=5;j++)line(X(j*.1),12,X(j*.1),Y(.81),'#232e49')
 let p=edge(r,k);p.lineTo(X(.5),5);p.lineTo(X(0),5);p.closePath()
 const fill=g.createLinearGradient(0,0,0,h);fill.addColorStop(0,'#0c173000');fill.addColorStop(.62,'#3469aa45');fill.addColorStop(1,'#6eeed949')
 g.fillStyle=fill;g.fill(p)
 g.save();g.clip(p)
 for(let n=1;n<31;n++){
  g.lineWidth=1;g.strokeStyle='rgba(77,193,249,'+(.64*Math.exp(-n*.102))+')'
  g.stroke(edge(r,k,n*.012))
 }
 g.restore()
 for(let x of [0,.5]){line(X(x),Y(hi),X(x),Y(base(x,r,k)),'#8fb6e7',2);g.fillStyle='#8fb6e7';g.textAlign='center';g.fillText('x = '+x,X(x),h-6)}
 g.save();g.shadowColor='#5bf7e2';g.shadowBlur=12;g.strokeStyle='#75ffe4';g.lineWidth=3;g.stroke(edge(r,k));g.restore()
 if(shown){g.strokeStyle='#dda3ff';g.lineWidth=2;g.setLineDash([7,5]);g.stroke(edge(goal.r,goal.k));g.setLineDash([])}
 g.fillStyle='#96aac7';g.textAlign='center';g.fillText('↑ OPEN END ↑',w/2,23)
}
function refresh(){
 const goal=atlas.cases[mode],n=mode?4:3,[r,k,s]=knobs.map(e=>Number(e.value))
 $('rv').textContent=r.toFixed(6);$('kv').textContent=k.toFixed(6);$('sv').textContent=s.toFixed(3)+' Hz'
 const pred=rates(r,k).map(f=>s*f),d=pred.map((x,i)=>x-goal.f[i]),lim=Math.max(1,...d.slice(0,shown?6:n).map(Math.abs))
 $('errlabel').textContent='RMS mismatch · first '+n+' tones'
 $('tally').textContent=Math.sqrt(d.slice(0,n).reduce((a,b)=>a+b*b,0)/n).toFixed(3)+' Hz'
 $('mystery').textContent=shown?'Original revealed':(6-n)+' tones hidden'
 $('key2').textContent=shown?'┄ Original curve':'┄ Original hidden'
 $('reveal').textContent=shown?'Hide check':'Reveal check'
 $('rows').innerHTML=pred.map((f,i)=>{
   const hide=i>=n&&!shown,L=hide?0:50*d[i]/lim
   return '<tr class="'+(i>=n?'verify':'')+'"><td>'+(i>=n?'Check ':'Fit ')+(i+1)+'</td><td>'+(hide?'?':goal.f[i].toFixed(mode===2?3:0))+'</td><td>'+f.toFixed(3)+'</td><td>'+(hide?'—':(d[i]>0?'+':'')+d[i].toFixed(3))+'</td><td class="bar"><div><i style="width:'+Math.abs(L)+'%;margin-left:'+(50+Math.min(L,0))+'%"></i></div></td></tr>'
 }).join('')
 $('outcome').textContent=shown?'Original R = '+goal.r+'  ·  k = '+goal.k+'  ·  scale = '+goal.scale+' Hz. Largest held-out error = '+Math.max(...d.slice(n).map(Math.abs)).toFixed(4)+' Hz.':'The purple rows are predictions. Their true values stay out of the fit. Bars show relative errors on a shared scale.'
 draw(r,k,goal)
}
function assign(v){knobs.forEach((e,i)=>e.value=v[i]);refresh()}
function choose(j){
 mode=j;shown=false
 document.querySelectorAll('[data-idx]').forEach((e,i)=>e.setAttribute('aria-pressed',i===mode))
 $('rname').textContent=mode?'Left height R':'Radius R'
 $('k').disabled=$('s').disabled=!mode
 $('hint').textContent=['Only the radius can move. The sides, circular shape and clock are known.','Four tones constrain two shape parameters and the clock. Try moving the sliders together.','Fit four known zero heights, converted at 500 Hz per unit. Can the same curve predict the next two?'][mode]
 assign([mode===2?.989:1,mode===2?1.04:1,1000])
}
knobs.forEach(e=>e.oninput=refresh)
document.querySelectorAll('[data-idx]').forEach((e,i)=>e.onclick=()=>choose(i))
$('fit').onclick=()=>assign(best(atlas.cases[mode].f.slice(0,mode?4:3),mode>0))
$('reveal').onclick=()=>{shown=!shown;refresh()}
$('reset').onclick=()=>choose(mode)
window.addEventListener('resize',refresh)
choose(0)
