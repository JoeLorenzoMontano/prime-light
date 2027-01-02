# When does a survivor become the only one at its norm?

**Proof draft for review.** Imagine increasing the divisor cutoff. At each step some points disappear. Group the remaining points by $a^2+3b^2$. We can predict the fraction alone in their group, including the transition between almost none and almost all. A related estimate locates the cutoff that isolates each genuine hit, if any exist. Neither result supplies a positive lower bound for genuine hits.

## 1. Statement for prime scales

Use the [original box and ten readings](../README.md#definition-and-conjecture). Choose $h=c^2+3d^2$ uniformly among primes $1\bmod 6$ in $(S^2,4S^2]$, with $c,d>0$. Write $\delta=\sqrt{-3}$, $H=c+d\delta$, $Z=a+b\delta$, $q=N(Z)=a^2+3b^2$. The ten readings are $N(mZ+r\delta H)$ for the ten positions $(m,r)$. Set

$$
 L=2\log S,\qquad R=\lfloor tL^5\rfloor,\qquad n=R(2R+1),\qquad M=\log\log R
$$

for fixed $t>0$. A survivor in $B_R=\{1\le a\le R,\ |b|\le R\}$ passes size, distinctness and step exclusion and has no reading divisible by a prime through $y$. For a survivor $v$ write $d_y(v)$ for the number of survivors in this box of the same norm, including itself. Let $A_y$ count the survivors and $I_y$ count those with $d_y=1$. Write

$$
 Y=\log y,\qquad D=Y^{10},\qquad
 b_y=\frac{\log D-(\log 2)M}{(\log 2)\sqrt M}.
$$

Allow any deterministic cutoff with $(\log R)^{\alpha_0}\le Y\le(\log R)^{\alpha_1}$ for fixed $0<\alpha_0<\alpha_1<1$. Let $\Phi$ be the standard normal distribution function.

**Isolation profile.** In probability over the prime scale,

$$
 \boxed{\displaystyle I_y/A_y=\Phi(b_y)+o_{\Pr}(1).} \tag{1}
$$

For $Y=(\log R)^\alpha$ the dividing exponent is $\alpha_*=(\log 2)/10=0.0693147\ldots$. The limits below, at and above it are $0,1/2,1$. More generally, if $b_y\to b\in\mathbb R$, the empirical distribution over survivors of

$$
 \frac{\log d_y(v)}{(\log 2)\sqrt M}
$$

converges weakly in probability to the distribution of $\max(0,G-b)$ with $G$ standard normal. Equation (1) also identifies the actual mass at zero, which weak convergence alone would miss. The earlier [pair estimate](norm.md) gave a sufficient exponent above $1/10$ for isolating genuine hits. Many pairs can be concentrated in very few groups.

**Genuine hits.** Write $r(q)$ for the number of representations of $q$ by $a^2+3b^2$ in the **entire** integer plane. With probability tending to one, every genuine hit in the box first becomes isolated at a cutoff $y_*(v)$ satisfying

$$
 \boxed{\displaystyle 10\log\log y_*(v)=\log r(q(v))+O_t(\log M).} \tag{2}
$$

Here take the least integer cutoff at least 2 that isolates it, or infinity if none does before the hit is removed. For $b_y\to+\infty$ every genuine hit is isolated with probability tending to one. For $b_y\to-\infty$ the probability of even one isolated genuine hit tends to zero. We make **no** Gaussian assertion about the distribution of genuine hits themselves.

## 2. Distribution of the representation count among survivors

First impose only divisibility, calling these the modular survivors. Put $V(y)=\prod_{p\le y}v_p$ where $v_p$ is the [unit-step local fraction](../prior/RADIUS.md#1-counts-and-normalizations). Since $H$ is a unit modulo every tested prime, division by $H$ makes this fraction independent of the step. In particular $v_p>0$ and $1-v_p=O(1/p)$. For large split primes $v_p=(1-10/p)^2$, while for large inert primes $v_p=1-10/p^2$. By [Williams, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf) in the progression $1\bmod 6$,

$$
 V(y)\asymp D^{-1}.
$$

We show uniformly for every such $H$ that the modular survivor count is $(1+o(1))nV(y)$ and that for a uniform modular survivor

$$
 T(v)=\frac{\log r(q(v))-(\log 2)M}{(\log 2)\sqrt M}
 \ \Longrightarrow\ N(0,1). \tag{3}
$$

The same normal limit holds on the whole box without sieving. We give the counting details because the conditioning set has vanishing density. For the general method see [Granville and Soundararajan](https://arxiv.org/abs/math/0606039).

### Marking split divisors

Let $z=R^{1/M^{1/4}}$ and let $\omega_z$ count different split rational primes $p\le z$ dividing $q$. In a model of independent uniform residue pairs at the different primes, conditional on survival, these indicators are independent Bernoulli variables. For a split prime the two field coordinates are independent, and each excludes $\nu_p\le10$ nonzero values, with $\nu_p=0$ if $p>y$. Thus the success probability is

$$
 \theta_p=1-\left(1-\frac1{p-\nu_p}\right)^2=\frac2p+O(p^{-2}).
$$

In particular the possible certainty at 7 is harmless. Summing gives mean and variance $M+O(\log M)$ since $\log\log z=M-\tfrac14\log M$. Every fixed cumulant of order at least three is $O_k(M)$, by summing the Bernoulli cumulants, each $O_k(\theta_p)$. The moments after centering at $M$ and scaling by $\sqrt M$ therefore tend to the normal moments.

For a fixed factorial moment of order $k$, mark $k$ distinct split primes through $z$. Require divisibility of $q$ there and include their local survival tests where applicable. For failure events at the remaining primes through $y$ use consecutive Bonferroni orders $m_0-1,m_0$ with $m_0=\lceil M^2\rceil$. Each term uses modulus at most

$$
 z^k y^{m_0}=R^{o(1)}.
$$

The total number of terms, including the ordered choices of marked primes, is also $R^{o(1)}$. Tiling the box by complete residue blocks gives discrepancy $O(d/R)$ in probability for any union of classes modulo $d$ in this range. The sum of all discrepancies is $R^{-1+o(1)}$.

In the independent model the gap between the two bounds is at most the marked-event probability times $(C M)^{m_0}/m_0!$ since $\sum_{p\le y}(1-v_p)=O(M)$. The sum of the marked-event probabilities is $O_k((1+M)^k)$ by the unconditional bound $2/p$ per mark. Thus even after division by $V(y)$ the total error is smaller than every fixed negative power of $M$. The case $k=0$ gives the count. Dividing all factorial moments by the actual survival probability and expanding centered powers gives the same limiting normal moments as above. The normal law is determined by its moments.

### Passing from divisors to representations

In the [Euclidean Eisenstein ring](https://pi.math.cornell.edu/~hatcher/TN/Algebraic%20Theory%20of%20Quadratic%20Numbers%2C%20Trifkovic%2C%202013.pdf#page=31) $\mathcal O=\mathbb Z[(1+\delta)/2]$, unique factorization gives, for represented $q$ with $e_p=\operatorname{ord}_p(q)$,

$$
 r(q)=c(q)\prod_{p\equiv1\bmod3}(e_p+1),\qquad
 c(q)=\begin{cases}2&q\ \text{odd},\\6&q\ \text{even}.\end{cases}
$$

At a split prime the exponent can be divided between two conjugate factors. Inert and ramified primes have no choice. For odd norm exactly two of six associates lie in $\mathbb Z[\delta]$ since reduction modulo $2\mathcal O$ gives $\mathbb F_4$, the suborder maps onto $\mathbb F_2$, and the units cover the three nonzero residues twice each. At even norm every generator belongs to $2\mathcal O\subset\mathbb Z[\delta]$.

For split powers $p^j\le z$ with $j\ge2$, the same argument with one marked modulus $p^j$ gives bounded expected total number of such powers dividing $q$. Indeed the two linear factors lift to independent coordinates modulo $p^j$ since the roots are distinct. The probability of product divisible by $p^j$ is at most $(j+1)/p^j$ by distributing $j$ between the coordinates. The sum converges and local conditioning costs at most $1/\inf_p v_p$. The tiling and Bonferroni errors above still apply.

For the remaining powers, when $p\le z$ put $j=\lfloor\log z/\log p\rfloor$. If $e_p>j$, then $e_p\ge2$ and $p^{e_p}>z$. For $p\le\sqrt z$ this implies that a power $p^j\in(\sqrt z,z]$, $j\ge2$, divides $q$. The probability of any such event is $o(1)$ by the convergent tail just proved. All $p>\sqrt z$ together contribute at most $2\log(4R^2)/\log z=O(M^{1/4})$ to the sum of exponents. Consequently $\log r(q)-(\log 2)\omega_z=o_{\Pr}(\sqrt M)$, proving (3).

The readings exceed $h$ for large $S$. For any fixed step the equality of two distinct readings cuts out a nonzero polynomial of degree at most two in $a,b$, hence removes $O(R)$ starts by slicing. This is negligible against $nV(y)$ and proves the count and (3) for actual survivors. Taking the empty sieve throughout gives (3) for uniform starts. This section needs only $y\to\infty$ and the upper bound on $Y$. The lower bound first enters in §3.

## 3. Moving from residues to prime steps

Here $P=\prod_{p\le y}p$ may greatly exceed $R$, but $\log P\ll y=L^{o(1)}$ and hence $P=S^{o(1)}$. Let $U$ denote uniform step residues modulo $P$ with unit norm, independently across primes. The number of classes is $\asymp P^2/Y$ by the same split-prime Mertens estimate. Write $\mathbb E_U$ for this average.

Use modular survivors for the moment. For any nonnegative function $f(H,v)$ of the residue class and the start which vanishes unless $v$ survives, we have

$$
 \begin{aligned}
 \mathbb E_h\sum_v f(H,v)&\ll\mathbb E_U\sum_v f(H,v),\\
 \mathbb E_h\sum_{v\ \mathrm{genuine}} f(H,v)&\ll
 (Y/L)^{10}\,\mathbb E_U\sum_v f(H,v).
 \end{aligned} \tag{4}
$$

Indeed, in one allowed class write $H=H_0+P H'$. Use the [upper sieve over steps](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) on a translated square of side $O(S/P)$ in the coordinates of $H'$, with $\kappa=1$ for the step alone or $\kappa=11$ for the step and a given start. The number of qualifying prime steps in this class is at most

$$
 \ll (S/P)^2(Y/L)^\kappa.
$$

To check uniformity, sieve with split primes above $y$ and through $D_0=\lfloor (S/P)^{1/10}\rfloor$. The affine map is invertible there. Skip primes dividing the product $\Delta$ of the norms of cleared center differences, including the origin. For one start the centers $(m/r)Z$ and zero are distinct, so $\Delta\ne0$ and $\log|\Delta|\ll\log R$. In this cutoff range $\sum_{p>y,\ p\mid\Delta}1/p\ll \log R/(y\log y)=o(1)$. For the step alone there are no differences. Each remaining prime forbids a fraction $1-(1-\kappa/p)^2$. The sieve square has incomplete-block cost $O((S/P)D_0^4)$ and denominator at least half the product of $(1-\kappa/p)^{-2}$ over these primes through $D_0^{1/(8\kappa)}$, just as in the linked proof. This product is $\gg(L/Y)^\kappa$. Divide by $\asymp S^2/L$ eligible scales, then sum the weighted bounds over the unit classes and starts. This proves (4) without assuming prime equidistribution modulo $P$.

For distinct starts $v,u$ of the same norm, the twenty centers are distinct. A shared center would make $u$ a positive rational multiple of $v$, hence equal to it. Therefore

$$
 \Pr_U(v,u\text{ both survive})\ll M^C D^{-2} \tag{5}
$$

for a fixed $C$. At regular split primes off $\Delta$ the local probability is $(1-20/(p-1))^2$, and at inert primes it is at most one. Bounding exceptional factors by one loses at most a constant times $\prod_{p\mid\Delta}(1+C'/p)$. Here $\Delta$ again has polynomial size in $R$. Primes through $\log R$ cost $O(M^C)$ by Mertens and larger ones have bounded total reciprocal sum. This proves (5).

Finally, with probability $1-O(nL/S)$ no two readings of **any one** start agree anywhere in the box. For unequal $|r|$ the leading terms $3r^2h$ differ. For equal $|r|$ the equality requires
$(m^2-m'^2)q+6(mr-m'r')(bc-ad)=0$,
a nontrivial line in $(c,d)$ with $O(S)$ possible steps per start. Thus we may transfer conclusions holding with probability tending to one from modular to actual groups. Even an $O(n)$ loss on the exceptional steps has expectation $o(1)$.

## 4. Counting by group size

Let $B>1$. For modular survivors call a start exceptional if either inequality below fails, writing $r=r(q(v))$ for brevity.

$$
 \frac{r}{BD}\ \le\ d_y(v)\ \le\ 1+\frac{Br}{D}. \tag{6}
$$

For the left inequality, for **every** step the number of exceptions is at most $\sum_{q\le4R^2}r(q)/(BD)\ll n/(BD)$ by counting lattice points in the enclosing ellipse. For the right one, bound its failure indicator by $D(d_y(v)-1)/(Br)$. By (5) the expected number of these failures in the residue model is at most

$$
 \frac{D}{B}\sum_{v\in B_R}\frac1{r(q(v))}
 \sum_{\substack{u\in B_R,\ u\ne v\\q(u)=q(v)}}\Pr_U(v,u\text{ both survive})
 \ll \frac{n M^C}{BD}.
$$

The inner sum has at most $r(q(v))$ terms. By (4), $A_y\asymp n/D$ and $n\asymp_t L^{10}$, the expected **fraction of survivors** exceptional and the expected **number of genuine hits** exceptional are both $O_t(M^C/B)$ for modular groups. This weighting by the reciprocal of the representation count avoids letting rare large groups determine the threshold.

Choose $B=M^{C+4}$. Outside the exceptions, $r<D/B$ implies $d_y=1$ by integrality, and $r>BD$ implies $d_y>1$. The remaining strip $|\log r-\log D|\le\log B$ has vanishing survivor fraction by (3), since $\log B=o(\sqrt M)$ and convergence to a continuous distribution is uniform in the threshold. Markov's inequality proves (1). Moreover

$$
 \left|\log d_y(v)-\max(0,\log r-\log D)\right|\le \log(2B)
$$

off the exceptions, giving the stated distribution of group sizes.

## 5. How early does each genuine start become isolated?

For any deterministic set $E$ of starts the [one-start bound and second moment of its weight](../prior/RADIUS.md#3-uniform-bounds-on-exceptional-prime-factors) give

$$
 \mathbb E_h\#\{v\in E:v\text{ genuine}\}
 \ll L^{-10}\sum_{v\in E} W(\Delta_v)
 \ll_t (|E|/n)^{1/2}. \tag{7}
$$

Consequently for any deterministic sequence $E$ occupying a vanishing fraction of the **whole** box, the probability that $E$ contains any genuine hit tends to zero. By (3) without sieving, all genuine hits then satisfy $0.8(\log 2)M\le\log r\le1.2(\log 2)M$ with probability tending to one. Likewise the strip in §4 contains no genuine hit with probability tending to one. This proves the assertions for $b_y\to\pm\infty$ and implies that at any one admissible cutoff the rule $r<D$ correctly classifies isolation for all genuine starts with probability tending to one.

For (2), run (6) at the $O(M)$ grid values $\log D=j$ with $j$ integral between $0.5(\log 2)M$ and $1.5(\log 2)M$. These satisfy the stated cutoff range for suitable fixed $\alpha_0,\alpha_1$. A union bound with the same $B$ makes (6) simultaneous for all genuine hits at all grid values with probability tending to one. For each of them use grid points just below $\log r-\log B$ and just above $\log r+\log B$. The first has a competitor and the second does not. Throughout the grid every genuine start remains present. Since competitors can only disappear, the first isolating prime cutoff is bracketed between the two values of $y$. This proves (2).

**What remains.** On the high side $b_y\to+\infty$, the expected number of genuine starts among the isolated survivors differs from the genuine mean by $o(1)$ by (6) and (7). Meanwhile $\mathbb E I_y\sim nV(y)$ by (1) and the uniform survivor estimate. Thus the pooled fraction of genuine starts among isolated ones is at most $O_t((Y/L)^{10})$. It tends to zero. A positive lower limit for this fraction multiplied by $(L/Y)^{10}$ would be equivalent to positive lower limiting genuine coverage by the [bounded second moment](../prior/RADIUS.md#2-a-bound-for-multiple-successes). We do not have that lower bound. Even positive coverage alone would leave the predicted full distribution open.

## 6. Why averaging over the prime step matters

The isolation assertion cannot hold for **every** prime step even when the cutoff is substantially above the transition. Suppose $\log y\le(\log L)^\theta$ for some fixed $0<\theta<1$ and $y\to\infty$. For integers $z\to\infty$ take $Q=\prod_{p\le z}p$. Apply [Thorner and Zaman, Theorem 1.2](https://arxiv.org/pdf/1604.01750#page=3) to the primitive positive definite form $u^2+3Q^2v^2$ of discriminant $-12Q^2$. It supplies a prime

$$
 h=c^2+3d^2,\qquad Q\mid d,\qquad 3Q^2<h\ll(12Q^2)^{694}.
$$

Both coordinates are nonzero, so take them positive. Such a prime is $1\bmod 6$. Set $S=\sqrt{h/2}$. Then $L=\log(h/2)\asymp z$ by the prime number theorem, so $y<z$ eventually. Every $p\le y$ divides $d$. Consequently replacing $b$ by $-b$ and $r$ by $-r$ leaves each reading unchanged modulo every tested prime. Each surviving start with $b\ne0$ therefore has a distinct reflected survivor of equal norm before the size and distinctness tests.

The extra tests cost little. The readings exceed $h$ by size. Equality of readings with $|r|\ne |r'|$ is impossible by their distinct leading terms $3r^2h$. For equal absolute values of $r$, equality would give
$(m^2-m'^2)q+6(mr-m'r')(bc-ad)=0$. This can remove at most $O(R)$ starts by polynomial slicing, which suffices. Thus at most $O(R)$ retained starts can be isolated, including those on the axis. The uniform survivor estimate $A_y\asymp R^2/(\log y)^{10}$ makes this proportion tend to zero.

## 7. Other fixed depths

The proof works throughout the [centered-fives family](../README.md#definition-and-conjecture). At fixed depth $j\ge0$ replace ten by $k=4j+2$, use $R=\lfloor tL^{k/2}\rfloor$ and $D=Y^k$. The dividing exponent is then $(\log 2)/k$.

Indeed the slopes remain distinct and the split exclusions are nonzero, eventually $k$ in number. Only the constants in the marked-divisor argument change. For a pair of equal-norm starts the $2k$ centers remain distinct. In (4) the genuine step sieve now has dimension $1+k$, so $(Y/L)^k n/D$ stays bounded. In (5) there are $2k$ exclusions per regular split coordinate off the exceptional primes. All counts from (6) onward follow with this $D$. Equation (2) has $k$ in place of ten. The one-start bound in (7) only needs the $k$ distinct centers and the fixed-dimensional weight estimate. This extension concerns isolation. No first-hit limit for primes follows from the change of depth.
