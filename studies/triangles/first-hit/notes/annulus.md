# Uniformity in the divisor cutoff

**Proof draft.** In the notation of [the endpoint argument](endpoint.md), let $0<\beta_0\le\beta\le\gamma\le1/2$, $0<t\le T$, $L=2\log S$, $R=\lfloor tL^5\rfloor$. For every fixed integer $j\ge1$ and $\eta>0$,

$$
 0\le\mathbb E[(X_\beta)_j-(X_\gamma)_j]
 \ll_{j,\beta_0,T,\eta} t^2(\gamma-\beta+S^{-1/2+\eta}). \tag{1}
$$

This preserves the bound from the earlier proof for ordinary widths and improves the error for narrow intervals. It still gives no positive lower bound for the retained counts.

## Counting the marked divisor in its actual annulus

If $R=0$ the claim is immediate. Put $w=\gamma-\beta$. For $w\ge1/L$ use the [endpoint estimate](endpoint.md#1-statement) directly, or split into intervals of length $1/L$ and one shorter interval and sum the following estimate. We may take $0<\eta<1/2$ and $w\le1/L$.

Fix an ordered tuple of distinct starts, with $M$ distinct reading centers and weight $W(\Delta)$ as in the [tuple sieve](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors). A tuple lost from the count has a marked reading $n=N(mZ+r\delta H)$ and prime $p$ with $n^\beta<p\le n^\gamma$. Since $S^2<n<144S^2$, we have

$$
 P=S^{2\beta}<p\le12eP,\qquad
 p^{1/\gamma}\le n<p^{1/\beta}.
$$

The factor $e$ uses $wL\le1$. Intersect the last interval with the fixed range for $n$. Its logarithmic length is at most $w\log p/\beta_0^2\ll_{\beta_0}wL$. In the $H$-plane this confines the step to a translated annulus of area $O_{\beta_0}(wLS^2)$ and boundary length $O(S)$, since the affine map has linear part $r\delta$.

For inert $p$ the marked element must vanish modulo $p\mathcal O$ where $\mathcal O=\mathbb Z[(1+\delta)/2]$. Counting every lattice point in the resulting class costs at most

$$
 O_{\beta_0}(wLS^2/p^2 + S/p +1).
$$

Indeed in integral basis coordinates, after dividing by $p$, the annulus becomes an elliptical ring. The unit cells meeting its boundary contribute $O(S/p+1)$ in addition to the area. Summing even over all integers in the indicated band costs $O_{\beta_0}(wLS^2/P+S)$. After multiplying by the $O_j(R^{2j})$ possible tuples and dividing by $\asymp S^2/L$ eligible prime scales, this is
$O_{j,\beta_0,T}(t^2 L^{10j+1}(wL/S^{2\beta_0}+1/S))$, absorbed in (1).

For split $p$ take either prime ideal above $p$, with generator $\pi$. In each case write $H=H_0+\pi V$ with $V\in\mathcal O$ and enlarge to all such steps in the annulus that pass the necessary small tests. The annulus in the integral basis coordinates of $V$ has area $O_{\beta_0}(wLU^2)$ and boundary length $O(U)$ where $U=S/\sqrt p\gg\sqrt S$.

Set $\xi=\min(\beta_0,1/20,\eta/10)$ and $D=\lfloor S^\xi\rfloor$. The [same sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) with regular split primes through $D$ away from $\Delta$ has denominator $G\gg_{j,\beta_0,\eta} L^{M+1}/W(\Delta)$. Every survivor must pass those tests, and all those primes are smaller than $p$, so the affine substitution preserves complete-block means. For the cross product of sieve terms indexed by $d,e\le D$, put $l=[d,e]\le D^2$. Incomplete $l$-blocks cost $O(Ul+l^2)=O(Ul)$ in total for that pair. Indeed the number meeting the boundary is $O(1+U/l)$ by covering the two boundary curves by arcs of length at most $l$. Therefore the diagonal main term for the square is $O_{\beta_0}(wLU^2G)$ and the total boundary error is $O(UD^4)$. Dividing by $G^2$ and using $G\ge1$ gives at most

$$
 O_{j,\beta_0,\eta}\left(\frac{wL S^2 W(\Delta)}{p L^{M+1}}+\frac{S D^4}{\sqrt p}\right)
$$

steps. The band contains $O_{\beta_0}(P/L)$ primes by Chebyshev's bound. The main term after summation over $p$ and division by the number of prime scales is $O_{j,\beta_0,\eta}(wW(\Delta)/L^M)$. Summing over tuple configurations as in [the endpoint proof](endpoint.md#2-proof) gives $O_{j,\beta_0,\eta,T}(wt^2)$. The boundary term after the same division and even the crude tuple count is

$$
 \ll_{j,\beta_0,T} t^2 L^{10j}D^4\sqrt P/S
 \ll_{j,\beta_0,T,\eta} t^2 S^{-1/2+\eta}.
$$

There are at most $10j$ choices for the marked position and two choices of split ideal. This proves (1).

## A separate estimate for very narrow windows at one half

Take $\beta=1/2-\epsilon$, $\gamma=1/2$ with $0\le\epsilon\le1/L$. Every lost start has a reading $n=pq$ with primes $p\le q$, since eventually $\beta>1/3$. As $n^\beta<p\le\sqrt n$, both primes have size $O(S)$ and

$$
 0\le q-p\ll\epsilon LS.
$$

Even counting integer pairs, there are at most $O(S+\epsilon LS^2)$ possible values of $n$. For each fixed integer $m\ge2$, the [incidence bound](incidence.md#2-robustness-to-replacing-the-prime-test) therefore gives, at fixed $t>0$,

$$
 \mathbb E(X_\beta-X_{1/2})
 \ll_{m,t} (L/S+\epsilon L^2)^{1-1/m}.
$$

For any fixed $0<\nu<1$, combine this when $\epsilon<S^{-1/3}$ with (1) for $\eta=1/10$ when $\epsilon\ge S^{-1/3}$. Taking $1/m<\nu$ absorbs the logarithms on the smaller range. The result is

$$
 \mathbb E(X_{1/2-\epsilon}-X_{1/2})
 \ll_{t,\nu}(\epsilon+S^{-1})^{1-\nu}
 \qquad (0\le\epsilon\le1/6).
$$

This argument also works for any fixed falling factorial moment at fixed $t$. On the event that the two counts differ, dominate the difference by $X_{1/3}^j$ and apply Hölder with a sufficiently large fixed exponent. The required bounded moments follow from the [tuple sieve](../prior/RADIUS.md#2-a-bound-for-multiple-successes), whose small tests are all passed by these survivors. Choose the incidence and Hölder exponents so the product of the two exponents on the small error exceeds $1-\nu$.
