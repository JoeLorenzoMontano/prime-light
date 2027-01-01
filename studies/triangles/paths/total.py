"""Count long locally admissible 5/7 routes. Run routes.py for the other checks."""
from routes import DIGITS, scan, step, primes

TESTS=(13,19,31,37,43,61,67,73)


def accepts(word,p,b):
    S=step(scan(word,p),3,p,5)
    for _ in range(1,b):
        if not S:
            return False
        S=step(S,2,p,5)
    return bool(S)


def witnesses():
    exceptional={p for p in primes(81) if any((17-14*j)%p==0 for j in range(8))}
    assert exceptional=={13,67}
    for p,x,period in ((13,12,4),(67,9,22)):
        y1=7*(x-1)%p
        y2=7*(y1-1)%p
        assert min(x,y1,y2)>7
        z0=z=5*(y2-3)%p
        orbit=[]
        while z not in orbit:
            assert z>5
            orbit.append(z)
            z=5*(z-2)%p
        assert z==z0 and len(orbit)==period
        print('Word 11, prime',p,'initial',x,'fivefold orbit',orbit)


def verify_short():
    # A passing word must have a passing suffix with the same number of fives.
    words={''}
    counts=[1]
    for n in range(1,40):
        words={i+w for i in DIGITS for w in words
               if all(accepts(i+w,p,29) for p in TESTS)}
        expected={i+'3'*(n-1) for i in DIGITS}
        if n==2:
            expected.update({'11','55'})
        assert words==expected
        counts.append(len(words))
    return counts


def total(L):
    """Exact local count only for L>=119, using the theorem in ROUTES.md."""
    if L<119:
        raise ValueError('L must be at least 119')
    return 5*L+(17,21,19)[L%3]+2*int(L<=301)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    witnesses()
    short=verify_short()
    for L in range(119,610):
        # One all-five route. For each remaining n, b=L-1-n.
        ans=1+sum(short)
        for n in range(40,L):
            b=L-1-n
            if b==0:
                ans+=(27,25,23)[n%3]
            else:
                ans+=7 if b==1 and n<=299 else 5
        assert ans==total(L)
        if L>=302:
            assert total(L+3)-total(L)==15
    for L in (119,120,300,301,302,303,304,305,1000,1000000):
        print(L,'rounds',total(L),'locally admissible routes')
