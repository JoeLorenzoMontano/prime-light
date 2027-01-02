from base import *
from inputs import C
a,b=map(int,sys.argv[1:3])
rows=read()
print(a,b,len(rows),C)
for v,w in zip(*np.polynomial.legendre.leggauss(b)):print(float(v),float(w))
for j,h,c,d,R,rr in rows:print(j,h,c,d,R,len(rr),min(rr,default=0))
