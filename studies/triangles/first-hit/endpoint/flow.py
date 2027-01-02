"""Retrospective finite calibration and propagation on the 3,072 saved lists."""
from collections import Counter
from math import ceil, comb, fsum, log
from pathlib import Path

from score import BANDS, ROOT, forms, sample
from sympy import isprime


def power_bounds(x, m):
    """Integer enclosure [lo,hi] times 2**shift, using outward rounding."""
    lo,hi,shift = 1,1,0
    for bit in bin(m)[2:]:
        lo,hi,shift = lo*lo,hi*hi,2*shift
        if bit == '1':
            lo,hi = lo*x,hi*x
        cut = max(0,hi.bit_length()-128)
        lo,hi = lo >> cut,-(-hi >> cut)
        shift += cut
    return lo,hi,shift


def at_most(p,v,j):
    # Test p**10000 <= v**j. Fall back to the full powers when necessary.
    if j == 5000:
        return p*p <= v
    l,h,s = power_bounds(p,10000)
    a,b,r = power_bounds(v,j)
    common = min(s,r)
    s,r = s-common,r-common
    if (h << s) <= (a << r):
        return True
    if (l << s) > (b << r):
        return False
    return p**10000 <= v**j


def read():
    # A row is the list of its failed positions' first exclusion intervals.
    # Genuine rows have an empty list. This uses the verified lists from score.py.
    scales = {}
    rows = {}
    for j in BANDS:
        records = (ROOT/'third'/f'lists{j}.txt').read_text().splitlines()[1:]
        for (h,c,d), line in zip(sample(j), records, strict=True):
            nums = list(map(int,line.split()))
            assert h == nums[0] == c*c+3*d*d and h not in scales
            scales[h] = (c,d)
            rows[h] = [()] * nums[2]
    seen = set()
    for line in Path("near.txt").read_text().splitlines()[1:]:
        nums = list(map(int,line.split()))
        if len(nums) == 1:
            h, = nums
            assert h not in seen
            seen.add(h)
            c,d = scales[h]
            continue
        a,b,*rest = nums
        marks = []
        for pos,p in zip(rest[::2],rest[1::2],strict=True):
            m,r = forms[pos]
            v = (m*a-3*r*d)**2+3*(m*b+r*c)**2
            assert v%p == 0 and p*p <= v and isprime(p) and isprime(v//p)
            # Floating point proposes an interval. Integer powers certify it.
            t = min(250,max(1,ceil(10000*log(p)/log(v))-4750))
            assert not at_most(p,v,4749+t) and at_most(p,v,4750+t)
            marks.append(t)
        assert marks
        rows[h].append(tuple(sorted(marks)))
    assert seen == set(scales) and len(rows) == 3072
    assert sum(map(len,rows.values())) == 17685
    assert sum(not r for rs in rows.values() for r in rs) == 6821
    return list(rows.values())


def alpha(i):
    return (1+log((5250-i)/(4750+i)))**-10


def tv(law, target):
    return 0.5*fsum(abs(law[n]-target[n]) for n in set(law)|set(target))


def run(data, width):
    W = len(data)
    law = Counter(map(len,data))
    initial = fsum((1-alpha(0))**len(rs) for rs in data)/W
    bound = residual = remainder = plus = minus = 0
    print("width_in_ten_thousandths",width)
    if width == 1:
        print("showing first and every tenth interval")
    print("start end isolate_prob observed_q benchmark_c weighted_gap TV")
    for i in range(0,250,width):
        j = i+width
        z = 1-alpha(j)
        counts, flags, truth = Counter(), Counter(), Counter()
        pairs = second = 0
        for rs in data:
            old = [r for r in rs if not r or r[0]>i]
            n = len(old)
            f = sum(t<=j for r in old for t in r)
            counts[n] += 1
            flags[n] += f
            truth[sum(not r or r[0]>j for r in old)] += 1
            pairs += comb(f,2)
            second += comb(n,2)
        nex = Counter()
        for n,v in law.items():
            drop = min(1,flags[n]/counts[n]) if counts[n] else 0
            nex[n] += v*(1-drop)
            if drop:
                nex[n-1] += v*drop
        law = nex
        dist = tv(law, truth)/W
        bound += 2*pairs/W
        assert dist <= bound+1e-12
        isol = fsum(n*v*z**(n-1) for n,v in counts.items() if n)
        q = fsum(v*z**(n-1) for n,v in flags.items() if n)/isol
        isol *= alpha(j)/W
        c = 1-alpha(i)/alpha(j)
        gap = isol*(q-c)
        plus += max(0,gap)
        minus += max(0,-gap)
        residual += gap
        remainder += (3*pairs+(alpha(j)-alpha(i))**2*second)/W
        exact = fsum(v*z**n for n,v in truth.items())/W
        assert abs(exact-initial-residual) <= remainder+1e-12
        if width > 1 or j%10 == 0 or j == 1:
            print(f"{(4750+i)/10000:.4f}",f"{(4750+j)/10000:.4f}",*(f"{v:.7f}" for v in (isol,q,c,gap,dist)))
        if j == 240:
            assert sum(v*n for n,v in truth.items()) == 7108
    assert truth[0] == 331
    print("initial_thinned_empty true_empty propagated_empty TV TV_bound plus minus signed_remainder remainder_bound")
    print(*(f"{v:.7f}" for v in (initial,exact,law[0]/W,dist,bound,plus,minus,
                               exact-initial-residual,remainder)))


def transfer(train, test, width):
    # Estimate the transition at each count in a different band. Use the
    # specified zero rate if that count does not occur in the source band.
    W = len(test)
    law = Counter(map(len,test))
    unsupported = 0
    for i in range(0,250,width):
        j = i+width
        counts, flags = Counter(), Counter()
        for rs in train:
            old = [r for r in rs if not r or r[0]>i]
            n = len(old)
            counts[n] += 1
            flags[n] += sum(t<=j for r in old for t in r)
        nex = Counter()
        for n,v in law.items():
            if not counts[n]:
                unsupported += v
            drop = min(1,flags[n]/counts[n]) if counts[n] else 0
            nex[n] += v*(1-drop)
            if drop:
                nex[n-1] += v*drop
        law = nex
    truth = Counter(sum(not r for r in rs) for rs in test)
    assert abs(sum(law.values())-W) < 1e-8
    print(W,250//width,*(f"{v:.7f}" for v in (
        truth[0]/W,law[0]/W,tv(law,truth)/W,unsupported/(W*(250//width)))))


if __name__ == "__main__":
    assert __debug__
    data = read()
    for width in (50,10,1):
        run(data,width)

    assert list(BANDS) == [18,19]
    small, large = data[:1024], data[1024:]
    assert len(small) == BANDS[18][0] and len(large) == BANDS[19][0]
    print("test_size steps true_empty propagated_empty TV avg_unsupported_mass")
    for test, train in ((small,large),(large,small)):
        for width in (50,10,1):
            transfer(train,test,width)
