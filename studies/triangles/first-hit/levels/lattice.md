# An upper bound for longer divisor lists on genuine prime steps

**Analytic draft.** This is an alternative upper estimate at a stopping node in the [capped-factor argument](../survival/FACTORS.md). The larger support comes from sieving the step and the readings together in the step lattice. The event being bounded still requires a prime step. There is no estimate here for how many rows have all ten readings prime.

## 1. Bound and scope

Write $Q$ for ideal norm in $\mathcal O=\mathbb Z[(1+\sqrt{-3})/2]$, $\rho=\pi/(3\sqrt3)$, $L=\log S^2$, and $y=S^{1/N_*}$ with $N_*>0$ fixed. Use the symmetrized prime-step law on the four representatives of each eligible prime in $(S^2,4S^2]$. Fix one start $Z$ in the original polylogarithmic box. Let $W$ denote its probability of passing the reading tests in the independent unit-residue model through ideal norm $y$, including the exact tests at 2 and 3.

A prefix is a list of bounded length of distinct split prime ideals of norm above $y$, each required to divide the argument of a designated reading. The designation may vary from one divisor to the next. Put $\mathfrak a$ equal to their product. These requirements fix a single class for the step modulo $\mathfrak a$, since the step coefficient is invertible there. Infeasible lists can be ignored. Take $u\ge1$ from a fixed finite set and require
$$
 Q(\mathfrak a)y^{2u}\le S^{2-\eta}
$$
for some fixed $\eta>0$. Let $T_{10}$ be the sum of the points of a Poisson process of intensity $10\,dx/x$ on $(0,1]$, as in [the tail bound](../survival/FACTORS.md#3-a-computable-uniform-tail-bound).

For the probability of the prefix and all the reading screens through $y$ under the prime-step law, the upper bound is
$$
 \left(\frac{2N_*}{\mathbb E[(u-T_{10})_+]}+o(1)\right)
 \frac{W}{Q(\mathfrak a)}+\text{lattice error}.                    \tag{1}
$$
The relative error is uniform. Absolute lattice errors sum to $o(1)$ over all prefixes of bounded length, even with bounded nonnegative weights, finitely many choices of $u$, and all starts. Each product permits at most a bounded number of orderings and assignments to the ten positions. The reciprocal norm in (1) can be enlarged to the reciprocal unit-group size for combination with the prime-step transfer. At a node one may choose either estimate if its corresponding support constraint holds.

## 2. Fixed tests and the sieve square

Use all $H\in\mathcal O$ in the annulus $S^2<Q((H))\le4S^2$ as the comparison lattice. Its area divided by the lattice covolume is $18\rho S^2$. The number of symmetrized prime steps is $\sim6S^2/L$ by the prime number theorem in the fixed progression $1\bmod 6$ and the four choices per prime. Thus the area count divided by the number of prime steps is asymptotic to $3\rho L$.

Fix an ideal-norm threshold $Q_0>22$. At prime ideals of norm $q\le Q_0$ impose the exact unit and reading tests. At 2 require $H\equiv1\pmod{2\mathcal O}$, the condition for an odd-norm element to have integral coordinates in $\mathbb Z[\sqrt{-3}]$. This picks one of three unit residues. The reading tests at 2 and 3 are then deterministic for unit steps. Write
$$
 V_0=\prod_{q\le Q_0}(1-1/q)
$$
with products indexed by prime ideals, and factor $W=W_{\rm fix}W_{\rm rem}$ at the same threshold. The density of the fixed tests in the full lattice is $V_0W_{\rm fix}/3$. If this is zero there is nothing to bound.

For each remaining prime ideal through $y^u$, except those in $\mathfrak a$, exclude zero for the step. A prime step always passes since $y^u<S^2$. Also exclude the nonzero classes forbidden by the readings at $q\le y$. Write $b_i\le10/(q_i-1)$ for the fraction of unit classes forbidden by the readings, zero above $y$. Where both tests apply the union has density
$$
 B_i=1/q_i+(1-1/q_i)b_i.
$$
At indices carrying only one test use its own density. There are at most eleven excluded classes per ideal, and $B_i\le1/2$. Put $w_i=B_i/(1-B_i)$ and let $I_i$ indicate an excluded residue. Define
$$
 G=\sum_{Q(B)\le y^u}\prod_{i\in B}w_i,\qquad
 U=\left(\frac{1}{G}\sum_{Q(B)\le y^u}
            \prod_{i\in B}\frac{B_i-I_i}{1-B_i}\right)^2,
$$
where $B$ ranges over subsets of these primes and $Q(B)=\prod_{i\in B}q_i$. The all-pass indicator is at most $U$. Under independent uniform lattice residues the centered products are orthogonal, with squared norms $\prod_{i\in B}w_i$. Thus the mean of $U$ is $1/G$. The fixed tests and prefix are disjoint from these indices, so their joint main density times the square is
$$
 \frac{V_0 W_{\rm fix}}{3Q(\mathfrak a)G}.                  \tag{2}
$$

## 3. A lower bound on the denominator

At each index the local odds satisfy
$$
 1+w_i=(1+w_i^{H})(1+w_i^{R}),\qquad
 w_i^{H}=1/(q_i-1),\quad w_i^{R}=b_i/(1-b_i),
$$
where an absent test has odds zero. Expand using a set of step primes and a set of reading primes, allowing overlap. The support in $G$ sees the norm of their union. Requiring the **product** of the two norms to be at most $y^u$ gives a lower bound because the weights are nonnegative.

The sum of step weights on squarefree ideals coprime to the fixed primes and the prefix satisfies, uniformly for $1\le X\le y^u$,
$$
 \sum_{Q(\mathfrak h)\le X}\prod_{\mathfrak p\mid\mathfrak h}
       \frac{1}{Q(\mathfrak p)-1}
 = \rho V_0\log X+O(1).                                     \tag{3}
$$
Here and only in this display the sum is restricted as just described. To see it, first omit the prefix restriction. The ordinary ideal count through $x$ is $\rho x+O(\sqrt x)$ by disk counting, since $\mathcal O$ is Euclidean with six units. Partial summation gives $\sum_{Q(\mathfrak h)\le x}1/Q(\mathfrak h)=\rho\log x+O(1)$. The weights in (3) are the ideal convolution of $1/Q$ with coefficients having local generating polynomials
$$
 (1+z/(q-1))(1-z/q)=1+(z-z^2)/(q(q-1))
$$
away from the fixed primes, and $1-z/q$ at fixed primes. The coefficients are absolutely summable even with weight $1+\log Q$, since $\sum_q (1+\log q)/q^2$ converges. Their sum is $V_0$ by evaluating at one. This proves the claimed harmonic estimate. Excluding a bounded number of prefix primes above $y$ costs $O((1+\log X)/y)$ by positivity and the same estimate. The step cutoff $y^u$ is automatic for ideals of norm at most $X$.

Under the independent unit model for the readings above the fixed threshold, write $T$ for the sum of $\log_y q_i$ at their failed indices. A particular failed set has probability $W_{\rm rem}$ times its product of reading odds. Apply (3) with $X=y^{u-T}$ for $T\le u$. This gives
$$
 G\ge\frac{\rho V_0\log y}{W_{\rm rem}}
       \left(\mathbb E_0[(u-T)_+]-O(1/\log y)\right).
$$
The uniform Poisson domination from the [tail bound](../survival/FACTORS.md#3-a-computable-uniform-tail-bound) gives $\mathbb E_0[(u-T)_+]\ge\mathbb E[(u-T_{10})_+]-o(1)$ by the bounded decreasing function on nonnegative arguments. The latter expectation is positive. For instance, require no points above a small fixed threshold, and use the mean of the independent sum below that threshold. For computation it equals $\int_0^u F_{10}(s)\,ds$, so left endpoint sums of any certified lower CDF on a grid give lower bounds. Beyond the last grid point one can keep its lower value constant. Substitution into (2) and multiplication by $3\rho L(1+o(1))$ proves the main term in (1), since $L/\log y=2N_*$.

## 4. Summability of the lattice errors

The normalized sum before squaring, expanded into products of indicators on a support $B$, has coefficient bounded in absolute value by $\prod_{i\in B}(1-B_i)^{-1}$. Indeed the remaining positive sum of products of odds is bounded by $G$. Squaring takes unions with at most $3^{|B|}$ assignments and each indicator is a union of at most eleven classes. Hence the absolute coefficient sum for each resulting modulus is bounded by a constant times $K^{\omega(\mathfrak d)}$ for fixed $K$, where $\omega$ counts distinct prime ideals. In summing prefixes, a prime above $y$ might belong either to the prefix or to the step square. Allow all $2^{\omega(\mathfrak d)}$ assignments and the bounded number of orderings, absorbing them into the same type of bound. Fixed tests only change constants.

Each class modulo an ideal of norm $D$ has annular discrepancy $O(1+S/\sqrt D)$, uniformly in the translate. Indeed such an ideal is a rotated copy of $\sqrt D\,\mathcal O$ and one counts boundary cells of the two disks. All combined moduli have $D\le X_*=O(S^{2-\eta})$, including the fixed tests. Since $K^{\omega(\mathfrak d)}\ll_\epsilon D^\epsilon$ for every $\epsilon>0$ by separating the finitely many small ideals, summation using the ideal count bounds the discrepancy per start by
$$
 O_\epsilon\big(X_*^\epsilon(X_*+S\sqrt{X_*})\big).
$$
Choosing $\epsilon$ sufficiently small gives a power saving over $S^2$. Dividing by the number of prime steps and summing over polylogarithmically many starts preserves a vanishing error. This proves the uniform summed assertion in (1).
