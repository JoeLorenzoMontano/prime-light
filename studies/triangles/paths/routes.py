"""Exact local tests on sevenfold pair choices. Python 3.10+, standard library only."""
from fractions import Fraction
from math import isqrt
from itertools import product

DIGITS='12345'


def primes(n):
    return [p for p in range(13,n+1,6) if all(p%j for j in range(2,isqrt(p)+1))]


def step(S,i,p,m=7):
    # Incoming state y is the forbidden index of the current 7 (or 5) row.
    return frozenset(z for x in S if (z:=m*(x-i)%p)>m)


def scan(word,p):
    S=frozenset(range(8,p))
    for c in word:
        S=step(S,int(c),p)
        if not S:
            break
    return S


def direct(word,p):
    # Independent check by writing every tested dot as M X + a W.
    m,u=1,0
    taken={0,1}
    for c in word+'0':
        m,u=7*m%p,7*u%p
        inv=pow(m,-1,p)
        taken.update((u+j)*inv%p for j in range(1,7))
        u+=int(c)
    return p-len(taken)


def windows():
    # At n choices there are 8+6n positions. Every smaller contiguous
    # window must itself pass, so generate only left/right-compatible words.
    ps=primes(248)
    words={''}
    counts=[1]
    for n in range(1,41):
        candidates={w+d for w in words for d in DIGITS if w[1:]+d in words or n==1}
        words={w for w in candidates if all(direct(w,p) for p in ps if p<=8+6*n)}
        if n<=4:
            for w,p in product(candidates,ps[:5]):
                assert len(scan(w,p))==direct(w,p)
        counts.append(len(words))
    assert counts[:8]==[1,5,25,81,179,333,543,827]
    assert counts[12]==max(counts)==2117
    assert counts[-1]==35
    print('Exact counts for n=0 through 40',counts)
    return words


def templates(words):
    expected={
      '1':({''},{'','3','32','5'}),
      '2':({'','1','21','3'},{'','4','43'}),
      '3':({'','1','2','4','5'},{''}),
    }
    mirror=str.maketrans('12345','54321')
    assert all(w.translate(mirror) in words and len(set(w[2:-2]))==1 for w in words)
    for c,(left,right) in expected.items():
        subset={w for w in words if w[2]==c}
        assert {w[:2].rstrip(c) for w in subset}==left
        assert {w[-2:].lstrip(c) for w in subset}==right
        for u,v in product(sorted(left),sorted(right)):
            yield u,c,v


def exceptions(u,c,v):
    # Pull the central fixed point back through u and push it through v.
    y0=Fraction(7*int(c),6)
    out=set()
    for part,reverse in ((u[::-1],True),(v,False)):
        y=y0
        for d in part:
            y=y/7+int(d) if reverse else 7*(y-int(d))
            for j in range(8):
                a=abs((y-j).numerator)
                assert a>0
                out.update(p for p in primes(a) if a%p==0)
    return out


def trace(u,c,v,p):
    S=scan(u,p)
    seen={}
    results=[]
    while S not in seen:
        seen[S]=len(results)
        W=S
        for d in v:
            W=step(W,int(d),p)
        results.append(bool(W))
        S=step(S,int(c),p)
    return results,seen[S],len(results)-seen[S]


def viable(t,k):
    flags,a,b=t
    return flags[k if k<a else a+(k-a)%b]


def classify(words):
    counts=[0]*81
    max_start=0
    exceptional=set()
    for u,c,v in templates(words):
        ex=exceptions(u,c,v)
        exceptional|=ex
        tables=[trace(u,c,v,p) for p in ex]
        start=max([0]+[a for flags,a,b in tables])+len(u+v)
        max_start=max(max_start,start)
        assert all(3%b==0 or len(set(flags[a:]))==1 for flags,a,b in tables)
        def works(n):
            return all(viable(t,n-len(u+v)) for t in tables)
        assert works(40)==(u+c*(40-len(u+v))+v in words)
        for n in range(40,121):
            if works(n):
                counts[n-40]+=1 if c=='3' else 2
        print(u+'['+c+']'+v,sorted(ex),'eventual n mod 3',
              sorted(n%3 for n in range(118,121) if works(n)))
    assert exceptional=={19,37,127,157,163} and max_start==118
    assert counts[-4:]==[27,25,23,27]
    print('Exact counts n=40 through 120',counts)


def mixed():
    # Monotone image: a larger constant block can only shrink the set.
    for c,v,p,k,b in [(1,'',61,22,1),(1,'3',13,2,1),(1,'5',919,299,1),
                     (1,'32',13,1,1),(1,'5',19,2,2),(2,'',13,2,1),
                     (2,'4',19,2,1),(2,'43',37,8,1)]:
        S=scan(str(c)*k+v,p)
        for i in range(b):
            S=step(S,3 if i==0 else 2,p,5)
        assert not S
    # Constant root for 1^k 5 fails only at these exceptional primes
    # before the first fivefold stretch. Test the last surviving k.
    ex=exceptions('','1','5')
    for j in range(6):
        ex.update(factor for factor in primes(895+6*j) if (895+6*j)%factor==0)
    assert ex=={37,907,919}
    assert all(step(scan('1'*298+'5',p),3,p,5) for p in ex)
    assert sum(bool(step(scan(a+b,13),3,13,5)) for a,b in product(DIGITS,repeat=2))==15


def small_cases():
    def prime(n):
        return n>1 and all(n%f for f in range(2,isqrt(n)+1))
    def seven(p,q):
        return [49*p+7*i*(q-p-12)+12*i*i for i in range(1,7)]
    starts=[]
    one=[]
    for d in range(1,2+isqrt(4*919//3)+1):
        for t in range(1,isqrt(4*919)+1):
            p,r=divmod(t*t+3*(d-2)**2,4)
            q=p+6*d
            if not r and 7<p<=919 and prime(p) and prime(q):
                starts.append((p,q))
                row=seven(p,q)
                if all(map(prime,row)):
                    one.append((p,q))
                    assert not any(all(map(prime,seven(a,b))) for a,b in zip(row,row[1:]))
    assert len(starts)==115 and one==[(43,61)]


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    small_cases()
    words=windows()
    classify(words)
    mixed()
    print('All route checks passed')
