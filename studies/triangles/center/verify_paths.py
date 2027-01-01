"""Fixed Lucas certificates for complete 555 and 75 centered paths.
Each witness has order n-1 modulo every prime divisor of n. Therefore every
such divisor is at least n. Leaves below 10^8 are checked by trial division.
For 555 the four failures in the fourth round have base-2 Fermat witnesses.
Run with Python 3.9+ and the standard library, no external inputs.
"""
from math import gcd, isqrt, prod

FIVE = {3349902503: (5, (2, 19, 139, 634211)),
 13011021321653: (2, (2, 2, 971, 3349902503)),
 78066127929919: (6, (2, 3, 13011021321653)),
 78066144330121: (19, (2, 2, 2, 3, 3, 5, 103289, 2099453)),
 26114141: (2, (2, 2, 5, 13, 47, 2137)),
 1951653280248937: (5, (2, 2, 2, 3, 3, 11, 197, 479, 26114141)),
 1951653362249923: (2, (2, 3, 409, 521, 32933, 46351)),
 1951653444250933: (2, (2, 2, 3, 3, 31, 61, 41617, 688871)),
 24856762013: (2, (2, 2, 9007, 689929)),
 49713524027: (2, (2, 24856762013)),
 1951653526251967: (5, (2, 3, 3, 3, 727, 49713524027)),
 226872109: (2, (2, 2, 3, 3, 6302003)),
 48791334466253077: (5, (2, 2, 3, 971, 18457, 226872109)),
 57368917: (5, (2, 2, 3, 3, 11, 277, 523)),
 141747301: (7, (2, 2, 3, 3, 3, 5, 5, 47, 1117)),
 48791334876258103: (3, (2, 3, 57368917, 141747301)),
 575226473: (3, (2, 2, 2, 449, 160141)),
 92407831981559: (17, (2, 47, 1709, 575226473)),
 48791335286263153: (10, (2, 2, 2, 2, 3, 11, 92407831981559)),
 104360689451: (6, (2, 5, 5, 7333, 284633)),
 48791335696268227: (3, (2, 3, 67, 1163, 104360689451)),
 1219783373956477777: (5, (2, 2, 2, 2, 3, 991, 4806433, 5335129)),
 19313711: (14, (2, 5, 13, 29, 47, 109)),
 115882267: (7, (2, 3, 19313711)),
 112381000184863: (3, (2, 3, 3, 3, 17959, 115882267)),
 1219783376006503003: (2, (2, 3, 3, 3, 3, 67, 112381000184863)),
 1796080361: (7, (2, 2, 2, 5, 59, 761051)),
 486357008794469: (2, (2, 2, 7, 19, 509, 1796080361)),
 1219783378056528253: (2, (2, 2, 3, 11, 19, 486357008794469)),
 281024431: (3, (2, 3, 5, 149, 62869)),
 1219783380106553527: (5, (2, 3, 11, 23, 31, 92237, 281024431))}


MIXED = {766032077: (2, (2, 2, 101, 1289, 1471)),
 6544978065889: (11, (2, 2, 2, 2, 2, 3, 89, 766032077)),
 6544989116383: (5, (2, 3, 613, 8237, 216037)),
 320704002581947: (3, (2, 3, 37, 37, 86441, 451679)),
 320704079935357: (7, (2, 2, 3, 3, 13, 13, 13, 21673, 187091)),
 320704157288791: (3, (2, 3, 3, 5, 11, 911, 1951, 182261)),
 310759917289: (7, (2, 2, 2, 3, 1913, 6768599)),
 320704234642249: (11, (2, 2, 2, 3, 43, 310759917289)),
 282292739: (2, (2, 7, 13, 829, 1871)),
 320704311995731: (12, (2, 3, 3, 5, 13, 971, 282292739)),
 26752117897: (5, (2, 2, 2, 3, 3, 7, 29, 1830331)),
 320704389349237: (6, (2, 2, 3, 3, 3, 3, 37, 26752117897)),
 35328151: (19, (2, 3, 3, 3, 3, 5, 5, 11, 13, 61)),
 8017604318987017: (5, (2, 2, 2, 3, 13, 773, 941, 35328151)),
 15970333: (2, (2, 2, 3, 7, 31, 6133)),
 83671859: (2, (2, 17, 17, 19, 19, 401)),
 8017604705754283: (2, (2, 3, 15970333, 83671859)),
 8017605092521573: (5, (2, 2, 3, 47, 2791, 5099, 998897)),
 102789813837037: (5, (2, 2, 3, 31, 264527, 1044569)),
 8017605479288887: (3, (2, 3, 13, 102789813837037))}


def require(test, message):
    if not test:
        raise ValueError(message)


def prove(certificates):
    proved = set()
    for n, (witness, factors) in certificates.items():
        require(n >= 3 and 1 < witness < n, f"Bad Lucas row for {n}")
        require(prod(factors) == n - 1, f"Wrong product for {n}")
        require(pow(witness, n - 1, n) == 1, f"Bad power for {n}")
        for q in set(factors):
            if q not in proved:
                require(2 <= q < 10**8, f"Missing subcertificate for {q}")
                require(all(q % d for d in range(2, isqrt(q) + 1)),
                        f"Composite leaf {q}")
                proved.add(q)
            require(gcd(pow(witness, (n - 1) // q, n) - 1, n) == 1,
                    f"Order test failed for {n} at {q}")
        proved.add(n)

    return proved


def make_row(d,t,m,steps):
    return [((m*t)**2+3*(m*d+2*k)**2)//4 for k in range(2-steps,steps,2)]


def verify(D,T,path,certificates):
    proved = prove(certificates)
    p=(T*T+3*(D-2)**2)//4
    q=p+6*D
    require(D%2==T%2==1 and D>=3 and T%3!=0,'Invalid parameters')
    # Recover a grid edge of squared length 12.
    s=T if T%3==1 else -T
    u=1 if (D-2-s)%4==0 else -1
    a=(3*u*(D-2)+s)//4
    b=abs(D-2-u*s)//4
    v=1 if D-2-u*s>0 else -1
    require(a%3==1 and b>0 and a*a+3*b*b==p,'Left coordinate')
    require(3*u*u+v*v==4 and (a+3*u)**2+3*(b+v)**2==q,'Right coordinate')
    print('X and W', (a,b),(3*u,v))
    values=[p,q]
    print(0,values)
    M=1
    for level,step in enumerate(path+('5' if path=='555' else ''),1):
        m=int(step)
        M*=m
        row=make_row(D,T,M,m)
        direct=[m*m*p+m*i*(q-p-12)+12*i*i for i in range(1,m)]
        require(row==direct,'Recurrence mismatch')
        coords=[(m*a+3*i*u)**2+3*(m*b+i*v)**2 for i in range(1,m)]
        require(row==coords and min(m*b+v,m*b+(m-1)*v)>0,'Coordinate mismatch')
        print(level,row)
        if level>len(path):
            require(all(pow(2,n-1,n)!=1 for n in row),'Failed composite check')
            break
        values.extend(row)
        j=(m-1)//2
        p,q=row[j-1:j+1]
        a,b=m*a+3*j*u,m*b+j*v
        require(q-p==6*M*D,'Wrong middle gap')
    require(len(set(values))==2+sum(int(m)-1 for m in path) and
            set(values)<=proved,'Missing or repeated prime')
    print(f'Path {path} certified with {len(values)} distinct primes.')
    return set(values)


if __name__=='__main__':
    first=verify(2733367,17025001,'555',FIVE)
    second=verify(1841749,4000477,'75',MIXED)
    require(len(first|second)==26,'Expected two disjoint examples')
    print('Verified 26 primes in two paths and four composites after 555.')
