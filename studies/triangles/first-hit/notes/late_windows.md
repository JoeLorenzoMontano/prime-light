# A bounded sum of window errors up to a fixed power of the scale

**Analytic draft.** Keep the original radius and prime step. This estimate concerns separate tests on disjoint intervals of possible divisors. It allows one to nine positions to require genuine primes simultaneously. It does not cover successive screens in which every earlier test must also pass.

## 1. Statement

Use the [joint notation](joint.md#1-statement). Fix $t>0$, $L=\log S^2$, $R=\lfloor t L^5\rfloor$, $x=\exp(L^\alpha)$ with $0<\alpha<1$, and a fixed set $J$ of $d$ genuine prime positions, $1\le d\le9$. Set $M=M_{d,x}\asymp n_R L^{-d}(\log x)^{d-10}$. On each positive eligible prime step let $T(h,Z)$ be supported on the rows counted by $C_{J,x}$, with $|T|\le1$. This weight may depend arbitrarily on the entire data, but must be the **same** for every window.

Use disjoint intervals $I_i=(a_i,b_i]$ with $x\le a_i<b_i\le S^{\eta}$, $1+c\le\log b_i/\log a_i\le C$, for fixed $c>0,C<\infty$ and $\eta=10^{-5}$. Choose any nonempty set $B_i$ of remaining positions at each interval. Let $Q_i$ be the indicator that no position in $B_i$ has a prime divisor in $I_i$. The reference value is $p_i=(d_{b_i}/d_{a_i})^{|B_i|}$ in the notation of [cycles](cycles.md#1-statement-for-genuine-prime-steps). Then

$$
 \boxed{\sum_i \mathbb E_h\left|\frac1M\sum_{Z\in B_R} T(h,Z)(Q_i(h,Z)-p_i)\right|^2\ll_{t,\alpha,c,C}1.} \tag{1}
$$

For example, take consecutive doublings of $\log a$ starting at $\log x$. There are $\asymp\log L$ intervals, so the average squared error is $O(1/\log L)$. The comparison can end at any smaller cutoff. Altering $\eta$ to any fixed larger constant costs only a bounded number of extra windows, controlled by the mass estimate below. For bounded log ratios all $p_i$ are bounded below by a fixed positive constant. Consequently (1) also holds with $Q_i/p_i-1$ in place of $Q_i-p_i$.

## 2. Polynomial envelopes and their moments

We work over all lattice steps $H$ in the full annulus, denoting this average by $\mathbb E_*$. For each label $D=H$ or $D=mZ+r\delta H$ build a nonnegative weight $W_P(D)$ with $P=S^\eta$ for a prime requirement and $P=x$ for a screen. Use rational primes $5\le p\le P$ in blocks $P^{2^{-j-1}}<p\le P^{2^{-j}}$. Let $K_j$ count divisibility events $p\mid N(D)$ in that block and set

$$
 U_r(k)=\sum_{l=0}^{2r}(-1)^l\binom{k}{l},\qquad
 W_P(D)=(\log P)\prod_{j\ge0}U_{1+j}(K_j).
$$

Here $U_r(0)=1$ and $U_r(k)=\binom{k-1}{2r}$ for positive $k$. Thus $W_P$ dominates $\log P$ times the survival indicator. Put $W_0=W_{S^\eta}(H)$ and
$$
 W(Z)=\prod_{j\in J} W_{S^\eta}(E_j)\prod_{j\notin J} W_x(E_j),
 \qquad m_H=\mathbb E_Z W(Z),
$$
where $\mathbb E_Z$ averages uniformly over the start box. Since every prime norm here exceeds $S^\eta$ eventually, $(n_R/M)|T|\ll W(Z)$. For any nonnegative step statistic $Y$, $\mathbb E_h Y\ll\mathbb E_* W_0 Y$ upon defining it nonnegatively on all lattice steps, by the prime-step density.

The independent residue model makes $H$ uniform independently modulo each rational prime, with the two fields independent at split primes. For up to 21 label factors, the expectation of their product of weights is bounded by
$$
 O\left(W_{\rm exc}(\Delta)\prod_{g}\frac{\prod_{j\in g}\log P_j}{\max_{j\in g}\log P_j}\right), \tag{2}
$$
where $g$ runs through groups with identical centers, and $W_{\rm exc}$ is the [exceptional product](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) for distinct centers including zero. The bound in the residue model works for any fixed number of factors, with constants adjusted.

Here are details including the different block systems at the two cutoffs. Expand each block factor as its survival indicator plus an error supported on $K_j>2(1+j)$ and bounded by $2^{K_j}$. Fix the factors assigned errors. Relax **all** survival restrictions at primes lying in their union of blocks. The cost in the independent model relative to the product of regular-prime survival factors is at most $C_0$ per error block, since each block has bounded sum of reciprocal primes. At small or exceptional primes use the upper bound one throughout for survival, paying $O(W_{\rm exc}(\Delta))$ compared with the product for regular distinct labels. Off the relaxed primes each active distinct center excludes one residue per field, giving the reciprocal of the product of the largest log cutoffs in (2), up to those costs, by the split-prime Mertens estimate. The discarded blocks use disjoint primes from the retained restrictions. Bound their product of errors by Hölder across label occurrences, then by independence of blocks within each label. Each $K_j$ is a sum of independent indicators with bounded total mean, hence $\Pr(K_j=k)\le C_1^k/k!$. Every fixed positive integer moment of a block error is at most $C_2\exp(-c_2(1+j)\log(2+j))$. Summing over subsets of error blocks therefore costs a convergent product, proving (2).

All polynomial averages used below agree with this model to $O(S^{-1/2})$ absolute error. To check this, each label factor in the binomial expansion uses primes with product at most $P^{\sum_j 2(1+j)2^{-j}}=P^8$. In addition to 21 factors we use at most four individual window polynomials below, each with support $S^{2\eta}$. Thus the product of the distinct rational primes is at most $S^{176\eta}$. Each squarefree modulus $q$ so obtained has at most $C_3^{\omega(q)}=S^{o(1)}$ choices of assigned tests because every label factor assigns any given prime at most once and each window has boundedly many tests per prime. The lattice proportion of any periodic indicator modulo $q$ differs from its uniform mean by $O(q/S)$ by tiling. Summing over $q$, including the logarithmic normalizations, gives the assertion.

For two starts with no common reading center, (2) for $W_0W(Z)W(Z')$ is $O(W_{\rm exc})$, bounded on average. Pairs sharing any reading center have only $O(n_R)$ choices including the diagonal. Their product loss in (2) is at most $L^d(\log x)^{10-d}$, charging the smaller cutoff at a repeat to the second row. Also $W_{\rm exc}\le L^{o(1)}$ uniformly. Thus their total normalized cost is $O(M^{-1}L^{o(1)})$, a power saving. In particular
$$
 \mathbb E_* W_0 m_H^2\ll1. \tag{3}
$$

## 3. Window polynomials

Let $K_i^*(Z)$ count failed ideal tests for the selected labels in window $i$. Use one field of size $p^2$ above an inert prime and both fields of size $p$ above a split prime. Thus $Q_i=\mathbf1_{K_i^*=0}$. Put
$$
 r_i=\lfloor \eta\log S/\log b_i\rfloor,\quad
 P_i=U_{r_i}(K_i^*),\qquad D_i=\binom{K_i^*}{2r_i}.
$$
Then $0\le P_i-Q_i\le D_i$ and the two polynomials have the support stated in §2. The $r_i$ increase at least geometrically before rounding as the windows are traversed backwards.

Above $x$, further replace each field's divisibility indicators at **distinct centers** by independent Bernoulli variables of mean reciprocal field size, keeping shared centers identical. All distinct centers have distinct roots there since the difference norms are $L^{O(1)}$. In a field of size $q$ the joint law costs $O(q^{-2})$ in total variation to replace, by checking zero, one or at least two successes. The total cost above $x$ is $O(1/x)$. For any product of §2 weights and at most four window polynomials, this replacement in the residue model has expectation error $O_A(L^{-A})$ for every fixed $A$, by coupling and Cauchy–Schwarz. Indeed the required second moments are at most powers of $L$ under both models. For the weights use Hölder with the single-label estimate (2) repeated a fixed number of times. For the window polynomials use $P_i,D_i\le2^{K_i^*}$ and the bounded exponential moments of $K_i^*$ under either model. Each prime contributes a bounded count with probability $O(1/p)$ and the sum of reciprocal primes in the window is bounded.

In this further model a window polynomial on one row is independent of all that row's envelope factors, including the step. For two separated rows the window polynomials on the two rows are also independent of each other and of both envelopes. Write $c_i$ for the single-row model mean of $P_i$. Under that model $K_i^*$ is a sum of independent Bernoulli variables of bounded total mean, so the same factorial tail as before gives
$$
 |c_i-p_i|\le\mathbb E D_i,\qquad \mathbb E D_i^4\le e_i,\qquad
 e_i=C_4\exp(-c_4 r_i\log(1+r_i)).
$$
Every fixed positive power of $e_i$ is summable over $i$ uniformly in $S$. In the case of a shared reading center, window factors may no longer be independent of all weights at that center. However at most 20 window labels occur. By Hölder with exponents $1+\delta$ on the product of weights and $(1+\delta)/\delta$ on the window factors, the cost in (2) increases by at most $L^{O(\delta)}$. For this use log convexity between the first and second moments of the weight product, the latter at most a fixed power of $L$. Taking $\delta$ sufficiently small depending on $d,\alpha$ preserves a power saving on average over the overlapping pairs.

## 4. Bessel's inequality on one step

Give the start box measure $W(Z)/n_R$ and write $\langle\ ,\ \rangle_H$ for that inner product. The function $f=(n_R/M)T/W$ (zero on zero weight) is bounded. Write $g_i=P_i-c_i$. For $i\ne j$,
$$
 \mathbb E_* W_0\,|\langle g_i,g_j\rangle_H|^2\ll L^{-\kappa}
$$
for some $\kappa>0$. Indeed expand the square with two starts. Separated pairs have mean zero in the independent model by disjointness and centering. The remaining terms cost a power saving by §§2–3. For the diagonals use $|g_i|\ll1+D_i$. Again opening squares at two starts gives
$$
 \mathbb E_* W_0 (\mathbb E_Z W(Z)D_i^2)^2\ll e_i+L^{-\kappa}.
$$
The off-diagonal matrix has operator norm at most its Frobenius norm, whose squared average is bounded since there are $O(\log L)$ windows. The maximum diagonal entry is bounded by a constant times $m_H+\sum_i\mathbb E_Z W(Z)D_i^2$. Its squared average is bounded by (3), the last display and Minkowski. Thus the Gram matrix $G=(\langle g_i,g_j\rangle_H)$ satisfies $\mathbb E_* W_0\|G\|_{\rm op}^2\ll1$.

Now $\sum_i|\langle f,g_i\rangle_H|^2\le\|f\|_H^2\|G\|_{\rm op}\ll m_H\|G\|_{\rm op}$. Average over the genuine steps using (3), the step envelope and Cauchy–Schwarz. Replacing $g_i$ by $Q_i-p_i$ costs a bounded sum of squared errors, since
$$
 |\langle f,(Q_i-p_i)-g_i\rangle_H|^2
 \ll m_H\mathbb E_Z W(Z)D_i^2 + m_H^2 |c_i-p_i|^2.
$$
This proves (1). It permits a bounded number of large discrepancies, including at the last window. No conclusion about the reduction in counts on **requiring all preceding windows to pass** follows.
