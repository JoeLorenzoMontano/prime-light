"""Cross-check the signed average using only counts with mixed cutoffs."""
from math import comb
from fractions import Fraction as Q

a0=a1=a2=b00=b10=b11=total=0
with open('marks.txt') as f:
    for line in f:
        h,*marks = map(int,line.split())
        clear = [10-d for d in marks]
        n = len(clear)
        a0 += n
        a1 += sum(clear)
        a2 += sum(comb(c,2) for c in clear)
        b00 += n*(n-1)
        b10 += (n-1)*sum(clear)
        b11 += sum(c*d for i,c in enumerate(clear) for j,d in enumerate(clear) if i!=j)
        u = n-sum(marks)
        total += u*(7-u)
a1,a2,b10,b11 = Q(a1,10),Q(a2,45),Q(b10,10),Q(b11,100)
first = 240*a1-144*a0-90*a2
second = 100*b11-180*b10+81*b00
assert first-second==total
print('sums A0 A1 A2',a0,a1,a2)
print('sums B00 B10 B11',b00,b10,b11)
print('single contribution, cross, difference', first,second,total)
