const primes=[2,3,5,7,11], pi=Math.PI
function center(n){
 let a=7,b=1000
 for(let i=0;i<55;i++){
 let t=(a+b)/2,y=t/(2*pi)
 if(y*(Math.log(y)-1)+.875<n-.5)a=t;else b=t
 }
 return (a+b)/2
}
const centers=observed.map((_,i)=>center(201+i))
function steps(arr){return arr.slice(1).map((x,i)=>x-arr[i])}
const truth=steps(observed)
function simulate(type,offset){
 if(type===0)return Array(199).fill([...truth].sort((a,b)=>a-b)[99])
 if(type===1)return steps(centers)
 const paths=type===3?[2,3,4,5,6]:primes
 return steps(centers.map(t=>t+2/Math.log(t/(2*pi))*paths.reduce((s,p)=>s+Math.sin(t*Math.log(p)*(1+offset/100))/Math.sqrt(p),0)))
}
function score(arr){return arr.reduce((s,x,i)=>s+Math.abs(truth[i]-x),0)/truth.length}
let pickModel=2,segment=0,err=0
function lab(){
 const groups=['Best fixed gap','Smooth trend','Five primes','2 through 6']
 $('models').innerHTML=groups.map((v,i)=>'<button class="'+(pickModel===i?'on':'')+'">'+v+'</button>').join('')
 Array.from($('models').children).forEach((b,i)=>b.onclick=()=>{pickModel=i;lab()})
 $('offset').disabled=pickModel<2
 $('err').textContent=pickModel<2?'No paths':err.toFixed(2)+'%'
 $('window').textContent='#'+(201+segment)+' – '+(241+segment)
 let predicted=simulate(pickModel,err),mae=score(predicted),gain=100*(1-mae/score(steps(centers)))
 $('metric').textContent=mae.toFixed(4)
 $('gain').textContent=Math.abs(gain).toFixed(1)+'% '+(gain>=0?'lower':'higher')+' error than smooth trend'
 $('desc').textContent=['A generous benchmark for a uniform cavity. We used the median of the 199 actual gaps, the best constant for this error measure. It gets to see the answers.','Estimate the center of each step in the smooth zero count. This follows the average density but misses most local variation.','Add five sine waves to each smooth estimate. Each wave uses a prime p, a delay ln p and a weight 1/√p. No measured zero heights enter this calculation.','Keep the same equation but swap 7 and 11 for 4 and 6. This changes both delays and weights. It’s one comparison, not a test against every alternative.'][pickModel]
 let path=pickModel===3?[2,3,4,5,6]:primes
 $('arm').innerHTML=pickModel<2?'':path.map(p=>{let len=600*1.55/(2*pi)*Math.log(p)*(1+err/100);return '<div class="arm"><span>'+p+'</span><i style="width:'+len/3.7+'%"></i>'+len.toFixed(2)+' μm</div>'}).join('')
 let svg=$('plot'),w=Math.max(290,svg.clientWidth),h=265,px=i=>30+i*(w-48)/40
 svg.setAttribute('viewBox','0 0 '+w+' '+h)
 let max=Math.max(3,Math.ceil(Math.max(...predicted,...truth))),min=Math.min(0,Math.floor(Math.min(...predicted))),py=v=>225-(v-min)*206/(max-min)
 let html=''
 for(let i=min;i<=max;i++)html+='<path stroke="#2a3046" d="M28 '+py(i)+'H'+w+'"/><text x="9" y="'+(py(i)+4)+'">'+i+'</text>'
 for(let i=0;i<=40;i+=w<500?10:5)html+='<text x="'+(px(i)-10)+'" y="251">'+(201+segment+i)+'</text>'
 ;[truth,predicted].forEach((r,k)=>{let col=k?'#c09aff':'#5ce9da'
 let points=r.slice(segment,segment+41).map((v,i)=>px(i)+','+py(v)).join(' ')
 html+='<polyline points="'+points+'" stroke="'+col+'" stroke-width="2" fill="none" '+(k?'stroke-dasharray="5 3"':'')+'/>'
 })
 for(let i=0;i<=40;i++){let idx=segment+i
 html+='<circle fill="#5ce9da" cx="'+px(i)+'" cy="'+py(truth[idx])+'" r="2.5"><title>#'+(201+idx)+' · observed '+truth[idx].toFixed(4)+' · model '+predicted[idx].toFixed(4)+'</title></circle>'}
 svg.innerHTML=html
}
$('offset').oninput=e=>{err=+e.target.value;lab()}
$('pan').oninput=e=>{segment=+e.target.value;lab()}
$('detune').onclick=()=>{err=0.1;$('offset').value=err;pickModel=2;lab()}
$('tune').onclick=()=>{err=0;$('offset').value=0;pickModel=2;lab()}
window.addEventListener('resize',()=>{if(!$('research').hidden)lab()})
if(location.hash==='#paths')set(3)
