import sys,json,math,numpy as np
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from plan import R,sample
sys.path.insert(0,str(root.parent/'paired'))
from inputs import C,rates
from sympy import isprime
rows=sample()
H,c,d=rows[2]
data=[]
for s in open(sys.argv[1]):
 if s.startswith(str(H)+' ') and len(s.split())>2:
  _,a,b,*f=map(int,s.split())
  data.append((max(a,abs(b)),a,b,[int(not p) for p in f]))
data.sort()
first=next(i for i,t in enumerate(data) if all(t[3]))
r,a,b,_=data[first]
forms=[(1,-1),(1,1)]+[(m,j) for m in (5,25) for j in (-3,-1,1,3)]
p=[(m*a-3*j*d)**2+3*(m*b+j*c)**2 for m,j in forms]
assert all(isprime(n) for n in p) and len(set(p))==10 and H not in p
print(H,c,d,first,r,a,b,p,flush=True)
samp=[]
for (h,_,_),line in zip(rows,open(root/'follow.txt').read().splitlines()[1:]):
 k,n,x,rank,_,*pts=map(int,line.split());assert k==h
 z=min([max(a,abs(b)) for a,b in zip(pts[::2],pts[1::2])],default=R+1)
 samp.append(z)
s=np.array(samp)
assert len(s)==2048 and (s<=126000).sum()==1030 and (s<=252000).sum()==1837
ell=np.log([h for h,c,d in rows])
def calc(r):
 rad=np.array([r]*len(rows))
 lead=2*C*rad.astype(float)**2/ell**10
 high=rates(rows,rad,0,32)
 return [r,int((s<=r).sum()),float(-np.expm1(-lead).sum()),float(-np.expm1(-high).sum())]
out=dict(H=H,c=c,d=d,first=first,r=r,a=a,b=b,p=p,data=data,samp=samp)
assert len(data)==397 and first==128 and r==131236
from multiprocessing import Pool
with Pool(5) as pool: out['line']=pool.map(calc,range(0,252001,3000))
print(out['line'][42],out['line'][-1],flush=True)
open('data.json','w').write(json.dumps(out))
