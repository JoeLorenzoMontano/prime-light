# Isolating a hit by its start norm

**Research draft.** Work with the original box at the origin and all ten genuine primes. Group the starts by $a^2+3b^2$ while keeping the original square for the radius. For almost every eligible scale, each genuine hit is alone in its group after testing prime divisors only up to $(\log h)^\epsilon$ for any fixed $\epsilon>0$. This is an isolation statement. The many isolated candidates which fail later must still be distinguished from primes.

The [follow-up draft](transition.md) replaces the sufficient exponent from counting pairs by a transition for the fraction of isolated candidates. The [full candidate search](../isolation/README.md) measures how often isolated starts are genuine.

## 1. Statement

Use the [ten-prime setup](../README.md#definition-and-conjecture). Write $L=2\log S$, $R=\lfloor TL^5\rfloor$ at fixed $T>0$ and take a uniform eligible prime step norm $h=c^2+3d^2$ in $(S^2,4S^2]$. Write $Y=\log y$, where $Y\to\infty$ and $y\le S$. In $B_R$ retain a start if it passes the size and distinctness tests, including exclusion of $h$, and no reading has a prime divisor at most $y$. For large $S$ every genuine start is retained because all ten readings are comparable to $S^2$.

For $v=(a,b)$ put $q(v)=a^2+3b^2$. Let $K_h$ count ordered pairs $(v,u)$ where $v$ is genuine, $u$ is a **different retained** start, and $q(v)=q(u)$. For a fixed constant $A$ the proposed estimate is

$$
 \boxed{\mathbb E_h K_h \ll_T
 \frac{\log L\,(\log\log L)^A}{Y^{10}}.} \tag{1}
$$

The probability that any genuine start has a retained competitor in its group is at most this expectation. In particular, for $y=L^\epsilon$ the exceptional probability is at most $(\log L)^{-9+o(1)}$ at each fixed $\epsilon>0$. This tends to zero very slowly. The same conclusion holds with $y=(\log h)^\epsilon$ by monotonicity. One can even take $y=\exp((\log L)^\theta)$ with any fixed $\theta>1/10$. No useful finite threshold is implicit here.

## 2. Proof of the estimate

**No shared centers.** A common center $(m/r)Z$ for two starts requires $u=\lambda v$ for a positive rational $\lambda$ since their first coordinates are positive. Equal norms force $\lambda=1$. Thus any pair under consideration has twenty distinct centers. By the [mixed upper sieve](radial.md#3-proof-of-1), the probability for a fixed pair is at most

$$
 \ll L^{-10}Y^{-10} W(\Delta),\qquad
 W(\Delta)=\prod_{p\mid\Delta,\ p\ \mathrm{regular}}(1+A_0/p).
$$

Here $\Delta$ is the nonzero product of the norms of the cleared differences between the twenty centers and zero, including all pairwise differences. Its size is at most $O(R^{C})$ with an absolute $C$. For $p\le\log R$ the ordinary Mertens product gives a bound $O((\log\log R)^{A_0})$ for the weight. Larger primes dividing $\Delta$ number $O(\log R/\log\log R)$ and hence have bounded combined contribution. This bound is uniform in the pair.

**Equal-norm pairs.** The number of ordered pairs, even allowing equality, is $O(R^2\log(2R))$. Indeed, for $v=(a,b)$, $u=(a',b')$ equality gives

$$
 (a-a')(a+a')=3(b'-b)(b'+b).
$$

The map to the four factors on the two sides, including 3 in the third factor, is injective. Each factor has absolute value at most $6R$. Pairs with zero product have $a=a'$ and $b'=\pm b$ and cost $O(R^2)$. For nonzero products ignore the bounded number of sign choices. To count $xy=zw$ with $1\le x,y,z,w\le6R$, put $x=gi$, $z=gj$ with $(i,j)=1$. Then $y=jm$, $w=im$. If $\max(i,j)=k$, there are at most $2k$ choices for $(i,j)$ and at most $(6R/k)^2$ for $(g,m)$. Summation proves the bound. Multiplying it by the fixed-pair estimate and using $R^2\le T^2 L^{10}$ proves (1).

## 3. Consequence for the actual first-hit curve

Fix any subbox $B_s$ with integer radius $0\le s\le R$. Within one group of retained starts of norm $q$, let $M_q(s)$ count those in $B_s$. Write $w=bc-ad$ and $M_q(s;p,z)$ for the number also satisfying $w\equiv z\bmod p$. Each reading is

$$
 n_{m,r}=m^2q+3r^2h+6mrw.
$$

For $p>y>7$, divisibility is a single condition at $z_{m,r}=-(m^2q+3r^2h)/(6mr)\bmod p$. Define

$$
 D_q(s)=\sum_{y<p\le12S}\sum_{(m,r)\in\mathcal P_2}M_q(s;p,z_{m,r}),
 \qquad Q_h(s)=\sum_q\max(0,M_q(s)-D_q(s)).
$$

The first sum ranges over primes. For all sufficiently large $S$, every reading lies strictly above $12S$ and below $(12S)^2$ by the triangle inequality, since $|Z|\le2TL^5$. A composite survivor contributes at least one to the divisor count. A genuine hit contributes zero. Thus for the true count $X_h(s)$,

$$
 0\le X_h(s)-Q_h(s)\le K_h\quad\text{simultaneously for }0\le s\le R.
$$

In a group containing genuine hits, the positive part is exact if all starts there are genuine. Otherwise charge the loss to pairs with another retained start. Groups with no genuine hit contribute zero. On $K_h=0$, every genuine hit is isolated even in the full box, so all subbox counts and the first radius up to the cap are recovered. For the choice $y=L^\epsilon$ this proves

$$
 \sup_{0\le s\le R}
 \left|\Pr\{R_*>s\}-\Pr\{Q_h(s)=0\}\right|
 \le (\log L)^{-9+o(1)} .
$$

A lower bound on the probability of one positive group difference would give genuine coverage. The key missing estimate is still the joint distribution of the later divisor counts. On a singleton group the condition $D_q(s)=0$ is exactly a primality test for the readings. This reformulation does not bypass that difficulty. In exchange for a smaller initial cutoff than in [the interval method](radial.md), it can use up to $4R^2$ groups and needs the original box restriction for locating a hit.

## 4. Finite diagnostic

The [same-norm check](../paired/norm.py) asks, for each previously verified hit, whether any other start of the same norm survives the initial divisor test anywhere in its **full** box. It uses the given full-box cap, not a common $T$. For these finite inputs a divisor equal to a reading is allowed. Thus small genuine primes are never lost. The diagnostic bounds possible interference without computing $D_q$ on the finite samples. A competitor does not necessarily cause an actual error.

The [enumerator](../paired/norm.cpp) uses the [necessary condition at seven](../../lean/SevenFilter.lean), divides both coordinates by seven, then enumerates the second coordinate and checks the first by integer square root. An independent loop reverses the coordinate order on the first hit in each band. [Recorded output](../paired/norm.txt). This check was chosen after seeing earlier data. It assumes the recorded hits as input and cannot verify completeness of the searches.
