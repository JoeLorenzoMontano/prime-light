"""Exploratory low-order Taylor check for the size-dependent heuristic."""
import numpy as np
from design import intensity,forms
import csv,math
from collections import defaultdict
steps=defaultdict(list)
for line in open('bands.txt'):
 j,h,c,d=map(int,line.split())
 steps[j].append((h,c,d))
with open('correction.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('j k leading first_order central integrated max_modulus quadratic_forecast max_relative_error'.split())
 for row in csv.DictReader(open('predictions.csv')):
  j,k=map(int,[row['j'],row['k']]);C=float(row['C']);q=(k-2)//4
  vals=np.array(steps[j],float)
  h,c,d=vals.T
  cosine=(c*c-3*d*d)/h
  r=float(row['central'])
  def solve(lam):
   lo,hi=0.,r*2.
   assert -np.expm1(-lam(hi)).mean()>.5
   for it in range(54):
    x=(hi+lo)*.5
    if -np.expm1(-lam(x)).mean()>.5:hi=x
    else:lo=x
   return (hi+lo)*.5
  first=solve(lambda x:intensity(vals,q,x,C,0)/(1+(k-1)*math.log(3)/np.log(h))**2)
  maxmod=2*5**q*r/(np.sqrt(3*h.min()))
  quad=err=''
  if maxmod<.15:
   coeff=0
   for m,t in forms(q):
    if t<0:continue
    ell=np.log(3*t*t*h)
    coeff+=m*m/(t*t)*(cosine/ell+(2+cosine)/ell**2)
   def approx(x):return intensity(vals,q,x,C,1)*(1+4*x*x/(9*h)*coeff)
   quad=solve(approx)
   err=np.max(np.abs(approx(r)/intensity(vals,q,r,C,32)-1))
   assert err < max(2e-14,maxmod**4/np.log(min(h)))
  w.writerow([j,k,row['leading'],first,r,row['integrated'],maxmod,quad,err])
