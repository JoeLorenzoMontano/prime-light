# Two ways to account for the coverage error

## 1. Error attributed to each stage

The decomposition is exploratory. It attributes **forecast coverage minus observed coverage** in percentage points. At each interval the rate term measures the difference between the proposed product and the product of the ten pooled pass fractions on the actual survivors. The within-row term measures the gap between that empirical product and the actual fraction of surviving rows. The between-row term measures how a row's failure covaries with the chance of no competing hit, averaged over a transition from the forecast to the observed outcomes for the other rows. These are signed contributions under a specified interpolation. They may cancel.

To compute the [identity](../notes/calibration.md#1-exact-decomposition-on-any-mesh), take $p=[F(b_{i+1})/F(b_i)]^{10}$ and $u=F(b_{i+1})^{-10}$. If $n$ rows enter on one scale and $y$ remain, put $z=1-up$, $A=(1-t)z+t(1-u)$ and $B=(1-t)z+t$. The total interpolation weights on survivors and losses are the integrals from 0 to 1 of $y A^{y-1} B^{n-y}$ and $(n-y) A^y B^{n-y-1}$, treating zero coefficients as zero. Both are polynomials of degree at most $n-1$. [The calculation](decompose.py) uses Gauss–Legendre quadrature of sufficient degree with floating-point arithmetic. It checks every transition against the direct difference $(1-u)^y-z^n$ and verifies the sum against the observed gap.

## 2. Fixing the total number of hits

For a separate calculation, keep the actual number $K$ of complete rows but place them uniformly without replacement among the $A=\sum_h A_h$ initial rows. This is an artificial random reference. The two decompositions answer different questions and their terms should not be added together.

A given set of $a$ spots receives no hits with probability
$$
 z_a=\binom{A-a}K/\binom AK,\qquad
 z_0=1,\qquad z_{a+1}=z_a\,\frac{A-K-a}{A-a}
$$
until the numerator reaches zero, after which the probability remains zero. Let $U$ count covered scales, and let $D$ count ordered pairs of different hits on the same scale. Then
$$
 \mathbb E U=\sum_h(1-z_{A_h}),\qquad
 \operatorname{Var}U=\sum_h z_{A_h}(1-z_{A_h})
 +\sum_{h\ne g}(z_{A_h+A_g}-z_{A_h}z_{A_g}).
$$
This follows by using the indicators of empty scales, since the variance is the same for the number covered. With falling factorials define $P_j=(K)_j/(A)_j$ and $T_j=\sum_h (A_h)_j$. Counting pairs of ordered pairs according to the number of distinct spots gives
$$
 \mathbb E D=T_2P_2,\qquad
 \mathbb E D^2=2T_2P_2+4T_3P_3+(T_2^2-2T_2-4T_3)P_4.
$$
In particular two distinct spots allow a repeated or reversed pair. Three distinct spots allow four choices of which ends coincide. [The calculation](diagnose.py) checks these identities by enumerating all hit subsets of three small lists of capacities. It then uses 60-digit decimal arithmetic on the samples.

In the new sample, fixing $K=3,064$ gives 1,933.19 expected covered scales with standard deviation 17.32. The actual 1,899 is 34.19 below that reference. There were 3,198 ordered pairs versus 3,087.77 with standard deviation 79.44. These are post-search diagnostics. The earlier studies used different radii or bands. [Their placement comparisons](diagnostics.txt) are included for transparency.

## 3. Connection to the limiting question

For this paragraph take **all** eligible scales in the shell at the conjectured ten-position radius, starting instead with the early common divisor cutoff $y=\exp(L/u)$ of [the screened-count estimate](../notes/clock.md#1-statements). Write $H$ for the number of scales. If $u\to\infty$ with $\log u=o(\log L)$, that estimate and its first moment give $A_h/(A/H)\to1$ in probability over $h$ and $A/H\to\infty$. The [upper sieve](../prior/RADIUS.md#2-a-bound-for-multiple-successes) bounds $K/H$ independently of $S$.

Consequently, even without assuming any distribution for actual hit placement,
$$
 \frac{\mathbb E U}{H}=1-\exp(-K/H)+o(1).
$$
Indeed on the typical set $a=A_h\sim A/H$, the logarithm of $z_a$ is $\sum_{i<a}\log(1-K/(A-i))=-aK/A+o(1)$. The sum of squares in the logarithm error is $O(1/(A/H))$ and replacing $A-i$ by $A$ costs $O(1/H)$. Atypical scales have vanishing weight in the coverage fraction. The off-diagonal covariances are nonpositive because conditioning on avoiding one set of spots increases the hit density in the rest. Thus $\operatorname{Var}(U/H)\le1/(4H)$.

If one proves $K/H\to 2C_{10}t^2$, the first-radius law at $t$ becomes equivalent to the actual coverage fraction differing from this placement reference by $o(1)$. This conclusion is conditional on the earlier analytic estimates. The genuine mean and the placement discrepancy are both open. The finite comparison above starts at a much later screen and makes no claim about the size of either error in the limit.
