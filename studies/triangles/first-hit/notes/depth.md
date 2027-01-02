# Growing depth and the cost of crossing between search radii

This research draft concerns the actual prime readings. Its upper bound is uniform as the number of prime requirements grows. It also bounds the frequency of very long chains linking two different radius scales. A comparison with the independent-position model is given separately at the end.

## 1. A uniform estimate

Choose $h$ uniformly among primes congruent to 1 modulo 6 in $(S^2,4S^2]$. Write $H=c+d\delta$, $\delta=\sqrt{-3}$, $c,d>0$, $N(H)=h$, and $L=2\log S$. For $Z=a+b\delta$ with $a>0$ let $r(Z)=\max(a,|b|)$ and $B_R=\{Z:r(Z)\le R\}$. Take integer coordinates throughout. Set
$$
 {\cal P}_D=\{(0,\pm1)\}\cup\{(i,\pm1),(i,\pm3):1\le i\le D\}.
$$
Write $X_D(R)$ for the number of $Z\in B_R$ for which **all** $4D+2$ readings $N(5^i Z+s\delta H)$ are genuine primes. Allowing numerical repeats here makes the upper estimate stronger.

For sufficiently large $S$, there is an absolute constant $C$ such that uniformly in integers $D\ge0$ and $R\ge1$ satisfying $5^D R\le S/10$,
$$
 \boxed{\displaystyle
 \Pr(X_D(R)>0)\le\mathbb E X_D(R)\le
 C R^2 L\left(\frac{C(4D+3)\log L}{L}\right)^{4D+3}.}
 \tag{1}
$$
The bound becomes trivial at excessive depth. It trades some logarithmic factors at fixed depth for explicit control of the dependence on $D$. It complements the fixed-depth results of RADIUS §§2–4. No uniformity theorem for additive prime patterns with increasing complexity is assumed.

### Proof

Fix $Z$ and put $k=4D+3$, including the prime scale as one position. In particular $k=O(L)$. The integral centers
$$
 0,\qquad A_{i,s}=(3/s)5^i Z
$$
are all distinct. This uses $a>0$ and the fact that no power of five equals three. Define $\Delta$ as the product of $N(A-A')$ over unordered pairs of centers. Every center is $O(5^D R)=O(S)$ in absolute length, so
$$
 0\le\log\Delta\ll k^2 L\ll L^3.
 \tag{2}
$$
The bound is uniform even before averaging $Z$. All target prime norms exceed $S^2$, since $|5^i Z|\le 2\cdot5^D R$ and $|\delta H|\ge\sqrt3 S$.

Take $D_0=\lfloor S^{1/10}\rfloor$, $Y=D_0^{1/(8k)}$ and $P=L^5$. Work with rational primes $P<p\le Y$, $p\equiv1\bmod6$, $p\nmid\Delta$. If $Y\le P$, then $k\log L\gg L$ and (1) is trivial for a sufficiently large absolute $C$. At every retained prime the two distinct roots of $x^2=-3$ give two independent field coordinates for a **uniform lattice residue** of $(c,d)$. Vanishing of a reading in either coordinate excludes the corresponding value of $H$ in that coordinate. Indeed $5^i Z+s\delta H=(s/3)(A_{i,s}+3\delta H)$. The $k$ forbidden values, including zero, are distinct in each coordinate by exclusion of $\Delta$. Thus the probability of failure modulo $p$ on uniform residues is
$$
 \alpha_p=1-(1-k/p)^2 .
$$
We sieve unrestricted lattice steps, imposing primality of the step as one of the eventual requirements. No independence of prime step residues is used here.

Use the square from RADIUS §4, keeping track of constants. Let $I_p$ be the indicator of failure and set
$$
 g_p=(\alpha_p-I_p)/(1-\alpha_p),\qquad w_p=\alpha_p/(1-\alpha_p).
$$
The mean and second moment of $g_p$ on full residues are $0,w_p$. Also $|g_p|\le1$ uniformly since $\alpha_p\le2k/P=o(1)$. Extend both functions by products to squarefree integers supported on retained primes, including 1. Put $G=\sum_{n\le D_0} w_n$ on this support. On any successful step the square of $\sum_{n\le D_0}g_n$ equals $G^2$. Over the step square $[-2S,2S]^2$ its sum is
$$
  \#\{\text{lattice points in the square}\}\,G + O(SD_0^4).
$$
For each pair of terms $n,m$ the mean on complete blocks of side $[n,m]$ is zero unless $n=m$, by the Chinese remainder theorem. The boundary error per pair is $O(S[n,m])$ by the uniform bound on $g_n$, and $[n,m]\le D_0^2$. These constants do not depend on the number of positions. Since $G\ge1$ and $SD_0^4=o(S^2)$, there are $O(S^2/G)$ possible successes.

In the full product $\prod_p(1+w_p)$ give $n$ mass proportional to $w_n$. Its expected logarithm is at most
$$
 \sum_p\alpha_p\log p\le 2k\sum_{p\le Y}\frac{\log p}{p}
 \le 4k\log Y\le\tfrac12\log D_0.
$$
Here one can sum the contribution of multiples of each prime in $\lfloor Y\rfloor!$, using $\lfloor Y/p\rfloor\ge Y/(2p)$ for $p\le Y$. Thus at least half the mass contributes to $G$. By (2) the sum of reciprocals of all omitted divisors $p>P$ of $\Delta$ is $O(L^3/P)$. The split prime reciprocal sum from RADIUS §4 (Mertens' theorem in the fixed progression $1\bmod6$) then gives
$$
 \begin{aligned}
 \log(2G)&\ge\sum_p -2\log(1-k/p)\ge 2k\sum_p 1/p\\
 &\ge k(\log\log Y-\log\log P-O(1)).
 \end{aligned}
$$
All unspecified prime sums in the preceding display run over the retained primes. Since $\log Y\gg L/k$ and $\log P=5\log L$, it follows that $G\ge\tfrac12(L/(Ck\log L))^k$. Divide the count $O(S^2/G)$ by the number of eligible step primes, of order $S^2/L$ by the prime number theorem in the same progression, and sum over $O(R^2)$ starts. This proves (1).

## 2. Consequences for long chains of actual primes

**A radius obstruction at increasing depth.** Suppose $D\to\infty$ with $D=o(L/\log L)$. Put $B=L/(C(4D+3)\log L)$ with the constant from (1). Then $B\to\infty$. For any fixed $0<\epsilon<1$ take
$$
 R=B^{(1-\epsilon)(4D+2)/2}.
$$
The size condition holds eventually since $D\log L=o(L)$. Formula (1) is at most $CL B^{-1-\epsilon(4D+2)}=o(1)$. To check this last limit, if $D\le\sqrt L$ then $\log B\ge(\log L)/3$ eventually. Otherwise $D$ itself dominates $\log L$. Thus for almost all these scales the first radius exceeds the displayed $R$.

Conversely, at the radius $R=\exp(L^\nu)$ for fixed $0<\nu<1$ and any $\epsilon>0$, the depth
$$
 D=\left\lceil\frac{(1+\epsilon)L^\nu}{2(1-\nu)\log L}\right\rceil
$$
is reached with probability at most $\exp((-2\epsilon+o(1))L^\nu)$. Substitute $\log(C(4D+3)\log L/L)=-(1-\nu)\log L+O(1)$ into (1). Reaching a greater depth would also require its initial $D$ levels. These statements give one-sided upper bounds, without a matching existence assertion.

**Crossing between two natural radii.** Fix $q<d$ and $u_q,u_d>0$. Take $R_j=u_jL^{2j+1}$ for $j=q,d$. On one orbit $W,5W,25W,\ldots$, suppose a sequence of successful windows of bounded depths starts inside $B_{R_q}$ and reaches a starting point outside $B_{R_d}$, with each successive pair of windows sharing a signed position. More generally it suffices that one connected collection of overlapping windows has starts in these two regions. The probability of any such collection is bounded by
$$
 \boxed{\displaystyle
 \exp\!\left[-\frac{8(d-q)}{\log 5}(\log L)^2
               +O_{q,d,u_q,u_d}(\log L\,\log\log L)\right].}
 \tag{3}
$$
Indeed, normalize the earliest window to index zero at $Z$, so $r(Z)\le R_q$. Two windows share a signed position exactly when their integer intervals meet. The union of connected intervals contains both central positions at the left endpoint and all four positions on every subsequent row through the furthest endpoint. This uses that a window reaching a level from the preceding row must include all four positions there. The union therefore contains a full prefix to depth
$$
 D=\lfloor\log_5(R_d/R_q)\rfloor+1
  =\frac{2(d-q)}{\log5}\log L+O(1).
$$
The condition $5^DR_q\le5R_d=o(S)$ allows (1). The logarithm of its right side is $-(4D+3)\log L+O(\log L\,\log\log L)$, which proves (3). Even if the connected collection is allowed to use windows outside the boxes, only this prefix is used.

If all considered boxes have polylogarithmic radii and the depths are bounded, one can replace the sharing of positions in (3) by sharing actual prime values. Distinct signed positions have distinct norm polynomials on the step plane, so accidental equalities cost $O(S^{-1}(\log S)^A)$ in probability by slicing and a union bound, for some fixed $A$. This is negligible compared with the bound in (3). In particular the exceptional primes for the crossing test on dyadic shells $S=2^n$ satisfy $\sum_h(\log h)^b/h<\infty$ for every fixed $b$, since the exponential bound beats every power of $1/n$.

## 3. Comparison with a randomized reading model

For comparison only, test positions independently after excluding prime divisors through $y\to\infty$ with $\prod_{p\le y}p\le L^{1/3}$. A surviving position passes with probability $L_y/\log F$, for its label $F$ and $L_y$ as in the accompanying orbit note. Repeated uses of one position share its outcome. In this model the right side of (3) gives the **correct leading coefficient of $(\log L)^2$ in the log probability**, for a path made of adjacent six-reading windows without restricting their final radii. This agreement of model and upper bound on the leading exponential scale gives no lower bound for primes.

For the upper estimate there are at most $O(R_q^2)$ possible roots. Each prefix needs $4D+2$ different positions, each having passage probability $O(\log L/L)$. For a lower estimate choose $Z=a$ with $R_q/2<a\le R_q$, divisible by every prime through $y$ except three, but not divisible by three. Such a multiple exists for large $S$ by the primorial bound. Every reading then passes the small-divisor tests. At primes other than three the offset term is a unit, and at three the real coordinate is a unit. Choose $D'=\lfloor\log_5(R_d/a)\rfloor+2$. Passage of this entire depth-$D'$ prefix gives adjacent depth-one windows up to a start outside $B_{R_d}$. Since $D'=D+O(1)$ and all these labels have $\log F=L+O(1)$, their joint probability is at least $(c/L)^{4D'+2}$ for a positive constant $c$. This proves the claimed leading coefficient in this random experiment.

The upper estimate measures only a specific way of transmitting dependence between radii. Arithmetic correlations among disjoint windows are untouched by it, so it cannot by itself establish independence of first radii.
