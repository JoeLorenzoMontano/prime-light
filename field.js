// Radial TE dipole. All lengths are relative to the inner radius a.
// No references or prime tables are used in this module.
const ShellPhysics=(()=>{
 const {cos,sin,log,sqrt,PI}=Math;
 function model({size:N,read,layers:L,phase:shift,vacuum=false}){
  const Q=N/2,S=Math.max(L,Q),B=Math.log2(N)
  const X=n=>new Float64Array(n)
  const u=X(Q+1),v=X(Q+1),fw=X(N),tap=X(N),oct=X(N),logs=X(Q+1),atten=X(Q+1)
  const ar=X(B+1),ai=X(B+1)
  ar[0]=1
  const flip=read==='raw'||read==='taper',smooth=read==='same'||read==='taper'
  for(let i=0;i<=Q;i++){logs[i]=log(1+i/Q);atten[i]=1/sqrt(1+i/Q)}
  for(let n=1;n<=N;n++){
   const k=Math.floor(Math.log2(n)),r=2**k
   tap[n-1]=(n-r)*Q/r;oct[n-1]=k
   fw[n-1]=(flip&&n%2===0?-1:1)*(smooth?(1+cos(PI*Math.max(0,2*n/N-1)))/2:1)
  }
  function shell(t){
   if(!L){
    for(let i=0;i<=Q;i++){const w=-t*logs[i];u[i]=atten[i]*cos(w);v[i]=atten[i]*sin(w)}
    return
   }
   // Propagate U=rho E inwards by exact homogeneous TE l=1 transfer.
   // At rho=2, U'/U=(1/2-it)/2, with a matched ideal continuation.
   let R=1,I=0,P=.25,J=-t/2
   const K=sqrt(t*t+2.25)
   // Optionally match the outgoing l=1 spherical wave in free space instead.
   if(vacuum){P=-.5/(K*K+1);J=-K/2+K/(2*(K*K+1))}
   u[Q]=.5;v[Q]=0
   for(let j=S-1;j>=0;j--){
    const r=1+j/S,b=K/(1+(Math.floor(j*L/S)+.5)/L)
    const d=b/S,c=cos(d),s=sin(d),z=1/(r*b),w=1/((r+1/S)*b)
    // M(z) rot(d) inv(M(w)), M(x) = [[1,x],[-x,1-x²]]
    const a=c*(1-w*w)-s*w, h=-c*w-s, f=s*(1-w*w)+c*w,g=c-s*w
    const A=a+z*f,D=h+z*g,C=(f-z*A)*b,F=g-z*D
    let rr=A*R+D*P/b,ii=A*I+D*J/b
    P=C*R+F*P;J=C*I+F*J;R=rr;I=ii
    if(j%(S/Q)===0){let j0=j*Q/S;u[j0]=R/r;v[j0]=I/r}
   }
   const a=R/(R*R+I*I),b=I/(R*R+I*I)
   for(let j=0;j<=Q;j++){const r=u[j];u[j]=a*r+b*v[j];v[j]=a*v[j]-b*r}
  }
  function calc(t,trace=false){
   shell(t)
   const zr=u[Q]*cos(shift)-v[Q]*sin(shift),zi=u[Q]*sin(shift)+v[Q]*cos(shift)
   for(let i=1;i<=B;i++){
    ar[i]=ar[i-1]*zr-ai[i-1]*zi;ai[i]=ar[i-1]*zi+ai[i-1]*zr
   }
   let x=0,y=0
   const track=trace?[[0,0]]:null
   for(let n=0;n<N;n++){
    const k=oct[n],i=tap[n]
    x+=fw[n]*(ar[k]*u[i]-ai[k]*v[i])
    y+=fw[n]*(ar[k]*v[i]+ai[k]*u[i])
    if(trace)track.push([x,y])
   }
   return trace?{x,y,track,u:Array.from(u),v:Array.from(v),p:x*x+y*y}:x*x+y*y
  }
  return calc
 }
 function scan(opts){
  const calc=model(opts),{lo,hi}=opts,curve=new Float64Array((hi-lo)*100+1),events=[]
  for(let i=0;i<curve.length;i++)curve[i]=calc(lo+i*.01)
  for(let j=1;j<curve.length-1;j++){
    if(curve[j]>=curve[j-1]||curve[j]>curve[j+1])continue
    let a=lo+(j-1)*.01,b=a+.02
    for(let i=0;i<43;i++){
     const l=(a+a+b)/3,r=(a+b+b)/3
     if(calc(l)<calc(r))b=r;else a=l
    }
    const t=(a+b)/2
    events.push({t,p:calc(t)})
  }
  return {curve,events}
 }
 return {model,scan}
})()
if(typeof module!=='undefined')module.exports=ShellPhysics
if(typeof WorkerGlobalScope!=='undefined' && self instanceof WorkerGlobalScope)
 self.onmessage=e=>self.postMessage(ShellPhysics.scan(e.data))
