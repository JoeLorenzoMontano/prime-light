"""Replay all stored witnesses and compute the planned comparisons. Run without -O."""
from math import comb,floor,inf
from statistics import median
import csv
from sympy import isprime
from collections import defaultdict

def data(name):
 with open(name) as f:
  for line in f:yield tuple(map(int,line.split()))
def valid(p):return 7<p<2**64 and isprime(p)
def lower(n):
 # Largest j with 2*P(Bin(n,1/2)<j) <= .05
 a=j=0
 for i in range(n//2):
  a+=comb(n,i)
  if 40*a>2**n:break
  j=i+1
 return j
with open('predictions.csv') as f:
 design={(int(t['j']),int(t['k'])):t for t in csv.DictReader(f)}
steps={}
for j,h,c,d in data('bands.txt'):
 assert h not in steps and c>0 and d>0 and c*c+3*d*d==h and 4**j<h<=4**(j+1) and valid(h)
 steps[h]=j,c,d
records={}
counts=defaultdict(list)
npr=0
for j,h,k,cap,a,b in data('first.txt'):
 j0,c,d=steps[h]
 assert (h,k) not in records and j==j0 and int(design[j,k]['cap'])==cap
 rad=max(a,abs(b))
 if a==0:
  assert b==0
  rad=inf
 else:
  assert 0<a<=rad<=cap
  def label(m,r):return (m*a-3*r*d)**2+3*(m*b+r*c)**2
  p,q=label(1,1),label(1,-1)
  labels=[p,q]
  for m in [5,25][:(k-2)//4]:
   row=[5*((5-i)*p+i*q)-12*h*i*(5-i) for i in range(1,5)]
   assert row==[label(m,r) for r in [3,1,-1,-3]]
   labels+=row
   p,q=row[1:3]
  assert len(set(labels+[h]))==k+1 and all(valid(x) for x in labels)
  npr+=k
 records[h,k]=rad
 counts[j,k].append(rad)
assert len(records)==9024 and len(steps)==3008
for h,(j,*_) in steps.items():
 for k in (6,10):
  a,b=records[h,k-4],records[h,k]
  if b<=int(design[j,k-4]['cap']):assert a<=b
  elif a<inf:assert a<=b
print('Verified',len(steps),'scales,',sum(v<inf for v in records.values()),'witnesses,',npr,'prime readings')
with open('results.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('j k n found cap leading central integrated observed rank lo hi count_at_floor observed_fraction predicted_fraction ratio'.split())
 for (j,k),p in design.items():
  rr=sorted(counts[j,k]);n=len(rr);i=lower(n)
  assert n==int(p['n']) and rr[n-i]<inf
  m=median(rr);r=float(p['integrated']);hit=sum(x<=floor(r) for x in rr)
  row=[j,k,n,sum(x<inf for x in rr),int(p['cap']),*[round(float(p[x]),3) for x in ('leading','central','integrated')],m,i,rr[i-1],rr[n-i],hit,round(hit/n,5),round(float(p['coverage32']),5),round(m/r,5)]
  print(*row);w.writerow(row)
