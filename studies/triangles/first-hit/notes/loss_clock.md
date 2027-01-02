# How long until the next row drops out?

**Analytic draft for review.** The [early-rate estimate](first_rates.md) predicts fractions when the expected number of failures is large. At the resolution of one lost row, the actual number of failures need not concentrate. Here we predict its distribution. This uses the full conjectured radius and a genuine prime step. The exponents are early, tending to zero. We impose no primality requirements on the readings themselves.

## 1. A prediction at the resolution of a single row

Use $L=\log S^2$, the [ten readings](../README.md#definition-and-conjecture), $R=\lfloor t L^5\rfloor$ for fixed $t>0$, and the positive representative of a uniform eligible prime step in the original shell. Choose any $u\to\infty$ with $\log u=o(\log L)$, e.g. $u=\log L$. Let

$$
 b_*=1/u,\quad M=R(2R+1)V(\exp(L/u)),\quad
 b(s)=b_*s^{-1/10},\qquad 1/2\le s\le2.
$$

By the [local product calculation](clock.md#1-statements), $M\sim 2 C_{10} t^2 e^{-10\gamma_E}u^{10}$. Count the rows $A(s)$ passing all ordinary exclusions and avoiding divisors through $v^{b(s)}$ on each reading $v$. Run the tests in **decreasing** $s$, so the exponent increases. Every prior test is imposed. There are about $M$ rows at $s=1$.

For any fixed $x>0$ the loss over the next $x/M$ units of $s$ has the limit
$$
 \boxed{A(1)-A(1-x/M)\ \Longrightarrow\ \operatorname{Poisson}(x).} \tag{1}
$$
In particular a change from $b_*$ to $b_*(1-x/M)^{-1/10}$ has probability tending to $e^{-x}$ of losing no row. The first waiting distance in $s$, multiplied by $M$, tends to an exponential random variable of mean one. Equivalently, the relative increase in the exponent up to that first loss, multiplied by $10M$, has this limit. Use infinity if there is no loss before $s=1/2$.

Losses in finitely many disjoint intervals on this scale are asymptotically independent with means their rescaled lengths. We can also identify which of the five position pairs $(m,\pm |r|)$ removes each row. In each interval of rescaled length $x$ the five counts converge jointly to independent Poisson variables of mean $x/5$ each. Any tie rule among multiple failing positions gives the same limit.

## 2. What information about the past is allowed?

Jointly with (1) the centered curve
$$
 Z(s)=\frac{A(s)-Ms}{\sqrt M},\quad 1/2\le s\le2,
$$
converges, after interpolation, to standard Brownian motion restricted to this interval. The limiting Poisson counts are independent of that **scaled curve**. In particular the forecast of no loss over the next $x/M$ still tends to $e^{-x}$ on conditioning on any fixed event of the past curve $Z|_{[1,2]}$ whose Brownian boundary has probability zero and whose limiting probability is positive. Examples include the current count being above its mean by at least one standard deviation or the largest earlier scaled deviation exceeding a fixed positive threshold. This does not give conditional independence after revealing the exact survivor list, the exact count, the scale itself, or observations of arbitrarily high precision.

At ordinary separations $s'<s$ the corresponding prediction error satisfies
$$
 \frac{A(s')-(s'/s)A(s)}{\sqrt M}
 \Longrightarrow \mathcal N(0,s'(1-s'/s)).
$$
Its limit is independent of the limiting curve at all $v\ge s$ by zero covariance and Gaussianity. Thus the same rate law supplies a fluctuation size for a macroscopic interval and a waiting law for a very small one.

## 3. Joint factorial moments

For finitely many disjoint intervals $(a_\ell,c_\ell]\subset[1/2,2]$ take counts $D_\ell=A(c_\ell)-A(a_\ell)$. We may include a final category $A(1/2)$ of length $1/2$. For any fixed nonnegative integer orders $j_\ell$ and every fixed $B>0$,
$$
 \mathbb E_h\prod_\ell(D_\ell)_{j_\ell}
 =\prod_\ell(M(c_\ell-a_\ell))^{j_\ell}+O_B(M^{-B}) . \tag{2}
$$
Here $(n)_j$ denotes a falling factorial. The error is absolute and uniform in the interval endpoints, even when they depend on $S$. Constants can depend on the fixed orders and number of intervals. For the extra category use its stated length.

To verify (2), expand over distinct ordered rows, writing each interval condition as a difference of survival indicators. Use the [fixed-tuple comparison with reading-dependent exponents](first_rates.md#2-transfer-for-a-fixed-collection-of-readings) with the exponents in a constant multiple of $1/u$. Its relative error before subtraction is $O(\exp(-c u\log u))$, and its absolute errors can absorb any fixed power of $L$ from the number of tuples. As in [the screened moment estimate](clock.md#3-mixed-moments-on-actual-prime-scales), distinct starts sharing a center contribute $O_B(M^{-B})$ in total. The weakest common cutoff $\exp(L/(2u))$ already suffices for this bound, since $\log u=o(\log L)$.

For separated tuples use that weakest common cutoff first. In the residue model, above it distinct centers may be replaced by independent unit trials, with error smaller than any fixed inverse power of $L$. At each position in the thin norm slice of the transfer argument the additional passage probability is
$$
 \frac{L/(2u)}{b(s)\log(3r^2 h_0)}
  =\tfrac12 s^{1/10}(1+O(1/L))
$$
up to arbitrary inverse-log errors, where $h_0$ is the lower end of that slice. This follows by the same prime product estimate used for (1) of the early-rate note. The relative $O(1/L)$ can be paid **before** taking any differences, because $M=L^{o(1)}$. The ten factors give $2^{-10}s$. The [singular-series sum](clock.md#2-averaging-with-a-power-saving) for weak-cutoff survivors is $(2^{10} M)^{\sum j_\ell}$ up to errors $O_B(M^{-B})$, by the ratio of local products. Thus the factors of $2^{10}$ cancel. Taking differences proves (2). Averaging over the four representatives is legitimate because changing signs and reflecting the grid preserve the counts and the five pairs of positions.

For one microscopic interval the chance of failure in a particular position among rows passing its weaker end is
$$
 1-(a_\ell/c_\ell)^{1/10}
 =\frac{c_\ell-a_\ell}{10c_\ell}+O((c_\ell-a_\ell)^2).
$$
This is a calculation in the replacement model. The chance of two position failures is $O((c_\ell-a_\ell)^2)$. For exact mixed moments use as categories the rows failing just one specified pair of positions, with **only one** of its two positions failing, and the rows with multiple failures as a separate category. These are finite linear combinations of products of possibly different position cutoffs, so the same comparison holds with the exact model probabilities in place of interval lengths. Specifically the mass per pair in units of $M$ is $c_\ell\,2(1-z)z^9$ where $z=(a_\ell/c_\ell)^{1/10}$. For $M(c_\ell-a_\ell)\to x$ its expected count tends to $x/5$. The total expectation of multiple failures tends to zero.

## 4. Passing to limits

Partition the range at all macroscopic and microscopic endpoints. Equation (2) matches every fixed joint polynomial moment with independent Poisson categories to arbitrary inverse powers of $M$. The same applies to the refined categories just described. Thus it remains valid after centering fixed powers of the macroscopic counts. In the reference model, the finite number of microscopic categories have bounded means and make a negligible contribution after division by $\sqrt M$. The other centered counts have a joint Gaussian limit with covariance $\min(s,s')$ by the Poisson moment generating function. The independent limiting Poisson and Gaussian variables are jointly moment determinate. This proves the joint finite-dimensional claims.

For tightness use a deterministic uniform mesh on $[1/2,2]$ of spacing comparable to $1/M$. The fourth moment of a centered normalized increment at distinct mesh points of separation $w$ is $3w^2+w/M+O(M^{-4})\ll w^2$ by (2). Linear interpolation preserves this bound, using fourth powers of the fractional distance within a mesh cell and splitting at the two end cells. The fourth-moment continuity criterion gives tightness. Each cell's raw count has bounded fourth moment, so the largest cell count is $o_{\Pr}(\sqrt M)$ by a union bound. Monotonicity shows the original process has the same uniform approximation. The joint curve and finite Poisson convergence follows from tightness and the finite-dimensional limits. This argument tracks only the early path. It does not predict the probability of a ten-prime row.
