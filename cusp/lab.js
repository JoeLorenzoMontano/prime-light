'use strict';
const $=id=>document.getElementById(id),TAU=Math.PI*2,aqua='#70f5db',pink='#f3a6ff',gold='#ffbc78',slate='#96acc9',ref=data.matched.map(r=>r[0]);
let run,which,selected,field,targets,theta=0,playing=!matchMedia('(prefers-reduced-motion: reduce)').matches,rotation=-.29,drag=null,anim,frameAt=0,progress=1,trigger;
function start(id){
 const el=$(id),w=el.clientWidth,h=el.clientHeight,c=el.getContext('2d'),d=Math.min(devicePixelRatio,2)
 if(el.width!==Math.round(w*d)||el.height!==Math.round(h*d)){el.width=w*d;el.height=h*d}
 c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,w,h);c.font='11px monospace';c.lineWidth=1;return [c,w,h]
}
function line(c,x,y,X,Y,col){c.strokeStyle=col;c.beginPath();c.moveTo(x,y);c.lineTo(X,Y);c.stroke()}
function dot(c,x,y,r,col){c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,TAU);c.fill()}
function txt(c,x,y,s,col=slate,align='left'){c.fillStyle=col;c.textAlign=align;c.fillText(s,x,y)}
function surface(){
 const [c,w,h]=start('surface'),cs=Math.cos(theta),sn=Math.sin(theta)
 // Columns run along log height. Rows follow x across the guide.
 const co=Math.cos(rotation),si=Math.sin(rotation),scale=Math.min(w*.70,h*1.48),yscale=h*.62
 const projected=(i,j,z)=>{
   const q=j/26,b=Math.sqrt(run.r**2-.25*q*q),v=(Math.log(b)+(Math.log(8)-Math.log(b))*i/84)/Math.log(8)-.47
   const u=(q-.5)*.64
   return [w/2+scale*(co*v-si*u),h*.5+yscale*(.88*si*v+co*u)-z*h*.24]
 }
 for(let j=0;j<=26;j+=2){const a=projected(0,j,0),b=projected(84,j,0);line(c,...a,...b,'#38436260')}
 for(let i=0;i<=84;i+=6){line(c,...projected(i,0,0),...projected(i,26,0),'#42517850')}
 const rows=[],levels=[],N=27*85
 for(let j=0;j<=26;j++){
   let pts=[],v=[]
   for(let i=0;i<85;i++){
     const idx=i*27+j,z=(field[idx]*cs-field[N+idx]*sn)/126
     pts.push(projected(i,j,z));v.push(z)
   }
   rows.push(pts);levels.push(v)
 }
 for(let j=0;j<=26;j++){
   let p=rows[j]
   if(j){
    c.fillStyle='rgba(6,13,32,.73)';c.beginPath()
    for(let pt of p)c.lineTo(...pt)
    for(let k=84;k>=0;k--)c.lineTo(...rows[j-1][k])
    c.fill()
   }
   let g=c.createLinearGradient(p[0][0],0,p[84][0],0)
   for(let i=0;i<85;i++){
     const z=levels[j][i]
     g.addColorStop(i/84,'hsl('+(236-z*84)+',96%,'+(63+Math.abs(z)*18)+'%)')
   }
   c.strokeStyle=g;c.lineWidth=j===26||j===0?2:1.2;c.beginPath()
   for(let pt of p)c.lineTo(...pt)
   c.stroke()
   if(j)for(let i=0;i<85;i+=2){
    c.lineWidth=.65;line(c,...p[i],...rows[j-1][i],i===0||i===84?'#bafcffab':'#86c9fc5e')
   }
 }
 txt(c,20,19,'BASE  R = '+run.r.toFixed(3),slate)
 txt(c,w-20,h-10,'OUTLET  y = 8',slate,'right')
}
function frame(ms){
 if(playing&&ms-frameAt>41&&!document.hidden){
    theta+=Math.min(ms-frameAt,80)*.00245;frameAt=ms;surface()
 }
 if(playing)anim=requestAnimationFrame(frame)
}
function play(){cancelAnimationFrame(anim);$('pause').textContent=playing?'Ⅱ  Pause':'▶  Play';if(playing)frame(performance.now())}
$('pause').onclick=()=>{playing=!playing;play()}
$('surface').onpointerdown=e=>{drag=[e.clientX,rotation];$('surface').setPointerCapture(e.pointerId)}
$('surface').onpointermove=e=>{if(drag){rotation=Math.max(-.5,Math.min(.5,drag[1]+(e.clientX-drag[0])*.005));surface()}}
$('surface').onlostpointercapture=()=>drag=null
function chart(){
 const [c,w,h]=start('modes'),x=t=>22+(w-44)*(t-10)/42,show=$('overlay').checked
 c.font='11px monospace'
 txt(c,22,14,show?'REFERENCE  γ':'REFERENCES HIDDEN')
 txt(c,22,83,'CIRCUIT  2 × RATE',aqua)
 for(let v=10;v<=50;v+=5){line(c,x(v),21,x(v),134,'#31374c70');txt(c,x(v),150,v,slate,'center')}
 for(let y of [55,129])line(c,22,y,w-22,y,'#414860')
 if(show)ref.forEach((t,i)=>{
   const l=x(t)
   c.lineWidth=i===which?3:1.4
   line(c,l,24,l,55,i===which?'white':slate)
   c.lineWidth=1
   line(c,l,55,x(2*targets[i][0]),93,i===which?'#ffffff99':'#7887ad77')
 })
 for(let row of run.modes){
   const l=x(row[0]*2),on=row===selected,col=row[1]>.6?aqua:gold
   c.shadowColor=col;c.shadowBlur=on?12:0;c.lineWidth=on?4:2
   line(c,l,row[1]>.6?94:112,l,129,col)
   if(on)dot(c,l,94,4,'white')
   c.shadowBlur=0
 }
}
$('modes').onpointerdown=e=>{
 let r=$('modes').getBoundingClientRect(),v=(e.clientX-r.left-22)/(r.width-44)*42+10
 let arr=targets.map(a=>Math.abs(2*a[0]-v));$('mode').value=arr.indexOf(Math.min(...arr));update()
}
function update(){
 run=runs[+$('shape').value];which=+$('mode').value;targets=run.modes.filter(a=>a[1]>.6);selected=targets[which]
 field=Int8Array.from(atob(run.maps[which]),ch=>ch.charCodeAt(0))
 let t=selected[0]*2,delta=t-ref[which],show=$('overlay').checked
 $('selected').textContent='Mode '+String(which+1).padStart(2,'0')+'   /   '+run.count+' branches'
 $('rate').textContent=selected[0].toFixed(6)+' kHz'
 $('twice').textContent=t.toFixed(6);$('ref').textContent=show?ref[which].toFixed(6):'—';$('decay').textContent=selected[1].toFixed(4)
 $('rad').textContent=run.r.toFixed(3);$('mo').textContent=(which+1)+' of 10'
 $('about').textContent=show?'Difference in height  '+(delta>0?'+':'')+(Math.abs(delta)<1e-5?delta.toExponential(2):delta.toFixed(6))+'. '+(run.r===1?'Change the base radius to break the symmetry.':'Return to the original shape to restore the alignment.'):'The circuit values remain unchanged with references hidden.'
 const hits=targets.filter((a,i)=>Math.abs(a[0]*2-ref[i])<=.05).length
 $('matched').textContent=show?hits+' / 10 selected family matches':''
 $('compare').textContent='Within ±0.05 by frequency order for the ten selected modes. '+(run.modes.length-10)+' additional slow-decay modes in this window. Faster transients are excluded.'
 document.querySelectorAll('[data-v]').forEach(b=>{b.classList.toggle('on',+b.dataset.v===+$('shape').value)})
 surface();chart()
}
for(let id of ['mode','shape','overlay'])$(id).oninput=update
for(let b of document.querySelectorAll('[data-v]'))b.onclick=()=>{$('shape').value=b.dataset.v;update()}
function trace(){
 const [c,w,h]=start('trace'),a=data['short-trace'],i0=8,mx=Math.max(...a.slice(i0).map(e=>Math.abs(e[1]))),x=i=>20+(w-42)*(i-i0)/(a.length-1-i0),y=v=>h*.45-v/mx*h*.36
 c.fillStyle='#12333390';c.fillRect(x(80),12,w-22-x(80),h-44)
 for(let i of [20,80,160,240,299]){
   line(c,x(i),12,x(i),h-31,'#4b65796e');txt(c,x(i),h-12,(a[i][0]/TAU).toFixed(2),INK,'center')
 }
 line(c,x(i0),y(0),x(299),y(0),'#577389');c.lineWidth=1.55
 let n=Math.floor(i0+progress*(299-i0))
 for(let i=i0+1;i<=n;i++)line(c,x(i-1),y(a[i-1][1]),x(i),y(a[i][1]),i>80?aqua:pink)
 dot(c,x(n),y(a[n][1]),3,'#fff')
}
const INK='#acbbcb'
$('kick').onclick=()=>{
 cancelAnimationFrame(trigger);const start=performance.now()
 function draw(t){progress=Math.max(0,Math.min(1,(t-start)/2750));trace();if(progress<1)trigger=requestAnimationFrame(draw)}
 trigger=requestAnimationFrame(draw)
}
function rates(){
 const [d,n,count,tot]=data['short-noise'][5*+$('tolerance').value + +$('noise').value]
 $('tol').textContent='±'+(d*100)+'%';$('no').textContent=(n*100)+'%'
 $('pass').textContent=count+' / '+tot
 $('bar').style.width=count/tot*100+'%'
}
$('noise').oninput=$('tolerance').oninput=rates
function table(k){
 const extended=k==='extended',wide=k==='matched'
 const titles=['#','Zero height',extended?'2 × mode rate':'2 × pulse estimate','Absolute error']
 $('results').innerHTML='<thead><tr>'+titles.map(v=>'<th>'+v+'</th>').join('')+'</tr></thead><tbody>'+data[k].map((r,i)=>{
 let v=r[wide?3:1];return '<tr><td>'+(i+1)+'</td><td>'+r[0].toFixed(8)+'</td><td class="plus">'+v.toFixed(8)+'</td><td>'+Math.abs(v-r[0]).toExponential(2)+'</td></tr>'
 }).join('')+'</tbody>'
 $('caption').textContent=extended?'Extended calculation with 73 branches and a taller geometry. We compared all 21 selected pole frequencies in the height range 10–80 directly. This table uses the circuit equations, without pulse fitting.':wide?'42 branches · ideal impulse. We recovered the first ten heights from one noiseless simulated voltage trace. Under ±0.1% independent component variation, 104 of 300 circuits retained all ten matches without extras in the pole calculation.':'16 branches · smooth pulse. These estimates use the nominal voltage trace above. The tolerance sliders affect only the trial statistics.'
 if(k.endsWith('extracted'))$('caption').textContent='Independent ngspice 44.2 check · '+(k.startsWith('smooth')?'16 branches, smooth current pulse.':'42 branches, short rectangular current pulse.')+' Estimated from the simulated voltage after the drive ended. No measured hardware data.'
 document.querySelectorAll('[data-key]').forEach(b=>b.classList.toggle('on',b.dataset.key===k))
}
for(let b of document.querySelectorAll('[data-key]'))b.onclick=()=>table(b.dataset.key)
window.onresize=()=>{surface();chart();trace()}
update();play();trace();rates();table('short-rates')
