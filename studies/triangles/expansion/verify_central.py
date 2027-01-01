"""Certify fourteen primes at three scales via Lucas order tests.
An origin X=(A,B) and shortest step W=(3U,V) in integer grid coordinates
have squared norm N(x,y)=x²+3y². For each prime divisor r of n, the
supplied witness must have order n-1 modulo r, forcing n=r.
No external dependencies or search required.
"""
from math import gcd, isqrt, prod

A, B, U, V = -21824501, 1086674, -1, -1
D, T = 20737829, 25084523

CERTIFICATES = {
    3947055449: (3, (2, 2, 2, 7, 7, 10069019)),
    479851425045829: (2, (2, 2, 3, 3, 11, 307, 3947055449)),
    479851549472803: (2, (2, 3, 13, 137, 241, 1049, 177623)),
    770204681: (3, (2, 2, 2, 5, 7, 23, 41, 2917)),
    23512720698234367: (5, (2, 3, 17, 37, 8089, 770204681)),
    23512721569223137: (5, (2, 2, 2, 2, 2, 3, 59, 173, 115979, 206897)),
    352884923311: (6, (2, 3, 5, 149, 311, 313, 811)),
    23512722440211931: (2, (2, 3, 5, 2221, 352884923311)),
    23512723311200749: (2, (2, 2, 3, 19, 191, 1123, 14983, 32089)),
    1114875494651: (2, (2, 5, 5, 17, 73, 17967373)),
    23512724182189591: (3, (2, 3, 5, 19, 37, 1114875494651)),
    979696877215769: (3, (2, 2, 2, 19, 1039, 2957, 2097883)),
    23512725053178457: (5, (2, 2, 2, 3, 979696877215769)),
    5063833534051: (13, (2, 3, 3, 3, 5, 5, 29, 3593, 35999)),
    50638335340511: (7, (2, 5, 5063833534051)),
    1152123405667306273: (5, (2, 2, 2, 2, 2, 3, 3, 79, 50638335340511)),
    2241191353: (5, (2, 2, 2, 3, 127, 353, 2083)),
    49306209767: (5, (2, 11, 2241191353)),
    690286936739: (2, (2, 7, 49306209767)),
    1152123411764227951: (3, (2, 3, 3, 5, 5, 3709, 690286936739)),
    1149947716781: (2, (2, 2, 5, 17, 7109, 475763)),
    1152123417861149653: (2, (2, 2, 3, 29, 2879, 1149947716781)),
    583163476799: (7, (2, 7, 31, 79, 563, 30211)),
    1166326953599: (11, (2, 583163476799)),
    1152123423958071379: (2, (2, 3, 3, 3, 11, 1663, 1166326953599)),
    1071306653: (2, (2, 2, 13, 173, 119087)),
    1152123430054993129: (7, (2, 2, 2, 3, 3, 14936633, 1071306653)),
    2508592907: (2, (2, 149, 8418097)),
    1152123436151914903: (5, (2, 3, 13, 5888087, 2508592907)),
}


def require(test, message):
    if not test:
        raise ValueError(message)


def verify():
    proved = set()
    for n, (witness, factors) in CERTIFICATES.items():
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

    require(D>=3 and A%3==1 and B>0 and (A+B)%2==1, 'Initial coordinates')
    require(3*U*U+V*V==4 and A*U+B*V+2==D and abs(A*V-3*B*U)==T, 'Step')
    rows = {}
    for m, indices in [(1,range(2)), (7, range(1,7)), (49, range(22,28))]:
        row=[]
        for j in indices:
            x,y=m*A+3*U*j, m*B+V*j
            n=x*x+3*y*y
            require(x%3==1 and y>0 and n%6==1, 'Coordinate class')
            require(4*n==m*m*T*T+3*(m*(D-2)+4*j)**2, 'Norm mismatch')
            require(n in proved, 'Missing prime certificate')
            row.append(n)
        rows[m]=row
    require(len({n for row in rows.values() for n in row})==14, 'Repeated prime')
    for m in (1,7):
        p,q=rows[m] if m==1 else rows[m][2:4]
        require(q-p==6*m*D, 'Central gap mismatch')
        require(rows[7*m]==[49*p+42*j*(m*D-2)+12*j*j for j in range(1,7)],
                'Central expansion mismatch')
    p,q=rows[49][2:4]
    next_row=[49*p+7*j*(q-p-12)+12*j*j for j in range(1,7)]
    require(next_row[0]%109==0, 'First composite mismatch')
    require(all(pow(2,n-1,n)!=1 for n in next_row), 'Missing compositeness witness')
    print('Third expansion has six composites',next_row)
    for m,row in rows.items():
        print('Scale',m,row)
    print('Fourteen distinct prime norms verified.')


if __name__=='__main__':
    verify()
