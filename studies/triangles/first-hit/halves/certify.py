"""Enclose shuffle tails using a fixed-denominator integer recurrence."""
from math import comb
from fractions import Fraction as F
from pathlib import Path

D=1<<72
masses=[D]
covered=0
n=0
with open(Path(__file__).with_name('counts.txt')) as src:
    for row in src:
        _,a,b,c,x,*_=map(int,row.split())
        assert max(b,c)<=a and min(b,c)>=x>=0
        tot=comb(a,c)
        yes=tot-comb(a-b,c)
        up=yes*D//tot
        down=(tot-yes)*D//tot
        # Both incoming multipliers are rounded down, as is the sum.
        masses=[(u*up+v*down)//D for u,v in zip([0]+masses,masses+[0])]
        covered+=int(x>0)
        n+=1

assert n==4096 and covered==2407
loss=D-sum(masses)
assert 0<=loss<D//10**13
print('denominator total_missing_units',D,loss)
scale=10**12
def interval(k):
    return (scale*k//D, (scale*(k+loss)+D-1)//D)
lo=sum(masses[:covered+1])
hi=sum(masses[covered:])
assert lo+loss<hi and 2*(lo+loss)<D
print('tail bounds in trillionths')
print('lower_inclusive',*interval(lo))
print('upper_inclusive',*interval(hi))
print('twice_smaller',scale*2*lo//D,(scale*2*(lo+loss)+D-1)//D)
for q,k in ((F(1,40),2380),(F(39,40),2497)):
    assert sum(masses[:k])+loss<q*D<=sum(masses[:k+1])
    print('verified quantile',q,k)
