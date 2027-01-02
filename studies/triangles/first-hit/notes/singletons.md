# Can singleton counts certify the first-radius law?

**Conditional theorem.** At the conjectured radius it suffices to prove two one-sided estimates on bounded statistics. The first uses one scale, the second uses two independent scales. Neither asks for the mean number of hits or for the probability of no hits. Both still depend on simultaneous successes across the entire box. Their needed estimates are open.

## 1. Randomly keeping hits

Fix a target mean $s>0$. Let $X$ count hits on a uniformly sampled prime scale through $R=\lfloor\sqrt{s/(2C_k)}L^{k/2}\rfloor$, with $L=\log S^2$. We can use genuine hits or the parity hits of the [grid reduction](../coordination/proof.md#4-parity-alone-gives-the-same-limiting-first-radius). Draw a second scale independently, with count $Y$.

Retain each hit independently with probability $t$, and let $U(t)$ be the probability of exactly one retained hit. Use the same probability $t$ in both boxes but independent retention coins. Thus the probability both boxes have exactly one retained hit is $U(t)^2$. Set

$$
 A=\int_0^1 U(t)\,dt,\qquad
 B=\int_0^1 e^{st} U(t)^2\,\frac{dt}{t},\qquad
 a=\frac{1-(1+s)e^{-s}}s.
$$

These are averages of explicit bounded kernels. On a scale with $x>0$ hits the first kernel is $1/(x+1)$ and otherwise zero. On a pair with $x,y>0$ the second is

$$
 K_s(x,y)=xy\int_0^1 t(1-t)^{x+y-2} e^{st}\,dt
 \le \frac{e^s xy}{(x+y)(x+y-1)}\le e^s/2,
$$

and otherwise zero. This follows from $U(t)=\mathbb E[Xt(1-t)^{X-1}]$, with zero contribution for $X=0$. In particular, the use of parity in place of genuine hits changes each of $A,B$ by $O_{q,s}(L^k/S)$ by the grid error bound on each sampled scale. No within-box independence is assumed.

## 2. Two tests and a finite error bound

It is enough, for each fixed $s>0$, to show

$$
 \liminf_{S\to\infty} A\ge a,\qquad \limsup_{S\to\infty} B\le sa. \tag{1}
$$

These conditions are necessary and sufficient for convergence to the Poisson **marginal count distribution** of mean $s$, which is stronger than the original first-radius claim. The upper bound on $B$ concerns two independent draws of scales with replacement, unlike a bound on the number of pairs of hits within one scale.

For the proof let $G(z)=\mathbb E z^X$. For every finite experiment

$$
 0\le Q:=B-sa+2s(a-A)
 =\int_0^1 t e^{st}\big(G'(1-t)-s e^{-st}\big)^2\,dt. \tag{2}
$$

The Poisson target for $U(t)$ is $st e^{-st}$. This gives $A=a$, $B=sa$, proving necessity by boundedness of the kernels. For a finite mean $\mu=\mathbb E X$ and $0<d<1$,

$$
 \boxed{\left|\Pr(X=0)-e^{-s}\right|
 \le \sqrt{Q\log(1/d)}+d\max(\mu,s).} \tag{3}
$$

Indeed the signed difference is minus the integral of $G'(1-t)-s e^{-st}$ from zero to one. On $[d,1]$ apply Cauchy–Schwarz with (2), using $\int_d^1 e^{-st}dt/t\le \log(1/d)$. On $[0,d]$ the two terms are nonnegative and bounded by $\mu,s$ respectively. The same bound holds for $|G(z)-e^{s(z-1)}|$ at every $0\le z\le1$ by stopping at $t=1-z$.

The [upper sieve](../prior/RADIUS.md#2-a-bound-for-multiple-successes) gives $\mu=O_{q,s}(1)$ for the genuine counts. The parity bound transfers this since at most $O_{q,s}(L^k)$ starts could differ on a bad scale. Thus (1) implies $Q\to0$ by (2). First passing to the limit in (3) and then sending $d$ to zero gives the conjectured empty probability. The uniform mean bound gives tightness. Any subsequential count law has generating function $e^{s(z-1)}$ for $0<z<1$, so uniqueness gives the asserted Poisson limit. The usual squeeze replaces $L$ by $\log h$.

The full criterion can also be stated as the single upper bound $\limsup (B-2sA)\le -sa$, which permits compensation between the two terms. For coverage alone, $\Pr(X>0)\ge2A$ directly from its first kernel. In fact any positive lower bound on $A$ would do. This already requires a genuine joint frequency estimate. Both kernels can involve an unbounded number of competitors, so (1) is no deduction of prime independence from two-point data.

## 3. Retrospective finite comparison

We used two archived samples of 2,048 scales each and their reported genuine counts, with $s=9/4$ as a common illustrative benchmark. This uses all starts found inside radius 215,519. The reference is near the finite estimates at these caps. We chose that value for a retrospective comparison independent of the conversion between the limiting mean and radius. The second statistic uses every ordered pair of sampled scales including the diagonal, corresponding to independent draws from each empirical distribution.

| Sample | $A$ | $B$ | $Q$ | Actual absolute empty error | Bound from (3) |
|---|---:|---:|---:|---:|---:|
| [First](../genuine/README.md) | 0.290216 | 0.648643 | 0.00012476 | 0.335 percentage points | 3.18 points |
| [Second](../tones/README.md) | 0.291062 | 0.652420 | 0.00009200 | 0.140 percentage points | 2.76 points |

Here $a=0.292201$, $sa=0.657453$ to six decimals. Both samples fell below both benchmarks. The signed combination measures their partial cancellation. The bound uses $d=1/1024$ in both samples, selected from dyadic cutoffs for the diagnostic. It concerns the empirical counts, with no extrapolation to unseen scales or claim of sample completeness beyond the searches.

[Code](../checks/check_singletons.py) · [Results](../checks/check_singletons.txt). For $n=x+y$ the integral in $K_s/(xy)$ has the positive expansion $\sum_{j\ge0}(j+1)s^j(n-2)!/(n+j)!$ by performing the beta integral term by term. The code encloses the remainder after $j=48$ by geometric comparison, bounds $e^{-s}$ by the reciprocal series for $e^s$, and uses $\log 2<0.7$ and rational inequalities for the last column. The other displayed decimals are rounded.
