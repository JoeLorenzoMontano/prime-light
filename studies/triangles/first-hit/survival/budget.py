"""Rational certificates for the restricted ten-reading sieve. Stdlib only."""
from fractions import Fraction as Q
from math import factorial
from itertools import accumulate

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

C = 10**18
G = 128                      # grid for the limiting random sum
N, g, umin = 60, 8, 6       # y = S^(1/N), divisor bins and minimum square support
M = (N - 1 - 2*umin)*g
D = 2*N*g - M


def ceildiv(x, y):
    assert x >= 0 and y > 0
    return (x+y-1)//y


def lower_cdf(m):
    # θ=1, threshold 50. The tail series has ratio <1/26 after term 25.
    series = sum(Q(1, j*factorial(j)) for j in range(1, 26)) + Q(2, factorial(26))
    z = 50 - m*series
    assert z > 0 and sum(z**k/factorial(k) for k in range(81)) > 10**10
    end = 50*G
    f = [0]*end + [C - C//10**10]
    p = [i**m for i in range(end+G+1)]
    # f[i] is a lower CDF in units 1/C on [0,50]. Missing mass sits at infinity.
    # Drop mass above 50 after each update, retaining the original seed bound.
    precision = C*p[-1]
    for _ in range(210):
        cur = [0]*(end+1)
        suffix = 0
        for j in range(end, -1, -1):
            if j+G <= end:
                cur[j+G] = f[j] + p[j+G]*suffix//precision
            if j:
                suffix += (f[j]-f[j-1])*precision//p[G+j]
        for j in range(G):
            cur[j] = p[j]*suffix//precision
        f = list(accumulate((max(x,y) for x,y in zip(cur,f)),max))
        assert f[0] == 0 and f[-1] <= C
    return f


def deletion(n, cdf):
    # At depth d with j remaining, real prefix cost < M-j+d in bin units
    # (at depth zero it equals zero).
    # A stop uses u_min + (j-d)/(2g), leaving a unit of slack in log_y.
    assert G%(2*g) == 0
    U = [ceildiv(C*C, cdf[umin*G+j*(G//(2*g))]) for j in range(M+1)]
    # atanh majorant for log((i+1)/i)
    w = [0 if i < g else ceildiv(C*(12*i*(i+1)+1),6*i*(i+1)*(2*i+1))
         for i in range(M+1)]
    child = [None]*n + U[:M+1-n]  # r=0 at depth n
    for r in range(1,n+1):
        d = n-r
        cost = [None]*d + U[:M+1-d]
        for j in range(d, M+1):
            # Candidate threshold v. Every charged bin i<v leaves j-i >= d+1.
            # Two running sums evaluate all v in O(j) operations.
            y = z = 0
            for v in range(g+1,j-d+1):
                i = v-1
                term = w[i]*child[j-i]
                y += term
                z += i*term
                den = r*v-D-j
                if den > 0:
                    cost[j] = min(cost[j],ceildiv(v*y-z,C*den))
        child = cost
    return Q(10*child[M],C)


def main():
    assert (2*29+1)*200 < 199*N
    f = lower_cdf(10)
    pa = 1 - Q(f[27*G],C)
    lo_err = 5*pa/(1-pa)**2
    hi_err = (1-pa)**-2 - 1
    fb = lower_cdf(20)
    pair_hi = Q(C,fb[59*G//2])
    print('support log_y <=',N-1, 'transfer limit',0.995*N)
    print('CDF lower bounds F10(27), F20(29.5)',f[27*G],fb[59*G//2],'units',C)
    print('mean deficit, excess, pair upper factor',*(f'{float(x):.9g}' for x in (lo_err,hi_err,pair_hi)))
    mu = 1000
    v = pair_hi-1+2*lo_err+(1+hi_err)/mu
    for n in (10,11,12,13):
        loss = deletion(n,f)
        mean = 1-lo_err-loss
        print('cap',n-1,'discard ceiling',f'{float(loss):.9f}','mean floor',f'{float(mean):.9f}')
        assert mean >= Q({10:1028, 11:6122, 12:8447, 13:9419}[n], 10000)
        # Coverage ≥ mean − (sqrt(v) + hi_err)/2. Round downward in units of 0.001.
        p = max(k for k in range(1001) if 2*(mean-Q(k,1000))-hi_err>=0
                and (2*(mean-Q(k,1000))-hi_err)**2>=v)
        print('mu=1000 coverage floor',p,'/ 1000')
        assert p >= {10:71, 11:580, 12:813, 13:910}[n]


if __name__ == '__main__':
    main()
