"""Rational certificates for switch.md. Python 3 with assertions enabled."""
from fractions import Fraction as F
from math import factorial, comb

D,z,u,s=F('0.49'),F('.1'),F('.334'),F(1,7500)
assert D+68*s<F('.4995')
assert F('.48')+124*s<F('.4995')
assert 3*u>1 and 2*u+z<1 and 4*z<D<5*z and D-u>z

def up_exp(x):
    # Positive Taylor series followed by a geometric majorant.
    return sum(x**i/factorial(i) for i in range(100))+x**100/factorial(100)/(1-x/101)
def upper_block(b,r):
    return up_exp(F(20*b,19))*F(b**(2*r),factorial(2*r))/(1-F(b*b,(2*r+1)*(2*r+2)))
g=upper_block(7,16)
g2=upper_block(14,30)
assert g<F('0.000007') and g2<F('0.000007')
g=F('0.000007')
G=F('1.00001')
assert up_exp(g)<G and up_exp(g2)<G

def log_lo(x,k=20):
    h=(x-1)/(x+1)
    assert 0<=h<1
    return 2*sum(h**i/i for i in range(1,2*k,2))
def log_hi(x,k=20):
    h=(x-1)/(x+1)
    return log_lo(x,k)+2*h**(2*k+1)/(2*k+1)/(1-h*h)

# H(3+b) <= integral_0^b (x-x^2/2+x^3/3-x^4/4+x^5/5)*(1/2-x/4+x^2/8) dx.
def upper_h(b):
    if b<=0:return F(0)
    assert b<=1
    return sum(F((-1)**(i+1+j),i*2**(j+1)*(i+j+1))*b**(i+j+1) for i in range(1,6) for j in range(3))
b=D/z-4
# H(3+b) >= integral_0^b (x-x^2/2)/3 dx, and 1/(3+x)>=1/4.
base=(2/D)*(log_lo(D/z-1)+(b**3/18-b**4/72)/4)

# Principal part of the marked-divisor integral, then decreasing correction.
mark=(log_hi(u/z)+log_hi((D-z)/(D-u)))/D
grid=400
dx=(D-3*z-z)/grid
for i in range(grid):
    x=z+dx*i
    mark+=dx*upper_h((D-x)/z-3)/(x*(D-x))

# Decreasing three-factor integral.
tri=F(0)
grid=1000
dx=(1-2*u-z)/grid
for i in range(grid):
    x=z+dx*i
    tri+=dx*log_hi((1-x-u)/u,8)/(x*(1-x)*D)

# Product bins have width 1/200, with first bin starting at 1/7500.
n,l,m=23,10,200
J=int(m*D)
assert J==m*D and l<n*D
L=10**12
p=[0]*J
p[0]=L
w=[int(L*log_hi(F(1,m)/s,300))+1]+[int(L*log_hi(F(i+1,i),10))+1 for i in range(1,J)]
for _ in range(l):
    p=[(sum(p[t-i]*w[i] for i in range(t+1))+L-1)//L for t in range(J)]
    if _==8: p9=p
cap=9*sum(F(p[i],L)*max(1-F(i,J),3*z/D)*2/(3*z) for i in range(J))/(factorial(l)*comb(n,l)*(1-F(l,n)/D))
cap21=9*sum(F(p9[i],L)*max(1-F(i,J),3*z/D)*2/(3*z) for i in range(J))/(factorial(9)*comb(22,9)*(1-F(9,22)/D))
lower21=base-G*(g/z+mark+tri+cap21)
lower=base-G*(g/z+mark+tri+cap)
if not __debug__: raise RuntimeError
for key in ('base','mark','tri','cap','lower','cap21','lower21'):print(key,float(globals()[key]))
assert base>F('5.58') and mark<F('4.43') and tri<F('1.00') and cap<F('0.052')
assert lower>F('.10') and lower21>F('.05') and cap21<F('.115')
# e^gamma > 1.7 from log n + gamma >= H_n-1/n.
assert sum(F(1,i) for i in range(1,129))-F(1,128)-7*log_hi(F(2))>log_hi(F('1.7'))
# Markov probability for the Selberg square.
paircost=G/(1-2*z/F('.24'))
assert paircost<F('6.01')
v=F('.17')*s
mu=10**6
coverage=v*v/(v/mu+paircost*(s/z)**2)
print('coverage',float(coverage))
assert coverage>F('.000048')
v=F('.085')*s
coverage=v*v/(v/mu+paircost*(s/z)**2)
print('coverage 21',float(coverage))
assert coverage>F('.000012')
print('PASS')
