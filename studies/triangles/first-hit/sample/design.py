import csv,random,math
import numpy as np
from sympy import isprime
from intensity import intensity_constant, forms
from functools import lru_cache
bands={10:1024,16:1024,22:640,28:320}
def sample():
 rng=random.Random(20270101371)
 for j,n in bands.items():
  S=1<<j
  a={}
  while len(a)<n:
   c=rng.randint(1,2*S); d=rng.randint(1,math.isqrt(4*S*S//3))
   h=c*c+3*d*d
   if S*S<h<=4*S*S and isprime(h):a[h]=(c,d)
  for h in sorted(a): yield j,h,*a[h]
@lru_cache(None)
def rule(nodes):
 u,w=np.polynomial.legendre.leggauss(nodes)
 return np.repeat((1+u)/2,nodes),np.tile(u,nodes),np.multiply.outer(w,w).ravel()/4
def intensity(steps,q,R,C,mode):
 k=4*q+2
 h,c,d=steps.T
 if mode==0:return 2*R**2*C/np.log(h)**k
 base=2*R**2*C*((h-1)/(h-k))
 if mode==1:return base/np.log(3*h)**(2*q+2)/np.log(27*h)**(2*q)
 a,b,w=rule(mode)
 a=a[None,:]*R;b=b[None,:]*R
 v=[]
 for start in range(0,len(h),96):
  H,C0,D=steps[start:start+96].T[:,:,None]
  prob=np.ones((len(H),len(w)))
  for m,r in forms(q):
   val=(m*a-3*r*D)**2+3*(m*b+r*C0)**2
   prob/=np.log(np.maximum(val,11.))
  v.extend(np.sum(prob*w,axis=1))
 return base*np.array(v)
def predict():
 steps=list(sample())
 assert len(set(t[1] for t in steps))==sum(bands.values())
 out=open('bands.txt','w')
 for row in steps:print(*row,file=out)
 out.close()
 cst=[intensity_constant(forms(q),500000) for q in range(3)]
 with open('predictions.csv','w') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow('j k n C leading central integrated coverage32 coverage64 cap'.split())
  for j,n in bands.items():
   batch=np.array([t[1:] for t in steps if t[0]==j],float)
   for q,C in enumerate(cst):
    def frac(R,mode):return -np.expm1(-intensity(batch,q,R,C,mode)).mean()
    meds=[]
    for mode in (0,1,32):
     lo,hi=0.,(50,20000,1500000)[q]
     assert frac(hi,mode)>.5
     for _ in range(25):
      mid=(lo+hi)/2
      if frac(mid,mode)<.5: lo=mid
      else:hi=mid
     meds.append((lo+hi)/2)
    r=math.floor(meds[-1]);cap=max(30,math.ceil(1.6*meds[-1]))
    row=[j,4*q+2,n,C,*meds,frac(r,32),frac(r,64),cap]
    print(*row,flush=True);w.writerow(row)
if __name__=='__main__': predict()
