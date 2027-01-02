# Genuine primes in a randomly translated search box

**Research draft for review.** At the conjectured radius one can obtain a positive probability of success after adding a random translation. The translation is usually much larger than the radius. The conclusion concerns local spacing among real hits across a broad region. The original question fixes the translation at zero. Section 5 also treats one common placement across the prime scales. Section 6 covers every fixed depth.

## 1. What changes in the experiment?

Use [the ten-prime test](../README.md#definition-and-conjecture), with $h=c^2+3d^2$ an eligible prime in $(S^2,4S^2]$, $H=c+d\sqrt{-3}$, $c,d>0$. Write $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, and $B_s=\{a+b\delta:0<a\le s,\ |b|\le s\}$ in $\mathcal R$. Put $n_s=|B_s|$, $L=2\log S$ and $C=C_{10}$ as in [the normalization](result.md#1-the-prediction-and-the-larger-range). Fix $t>0$ and $B>0$. Take

$$
 R=tL^5,\qquad U=S/(\log S)^B,\qquad Z_0\text{ uniform in }B_U.
$$

Given $h$, count hits $Y$ in $Z_0+B_R$. Each hit at $Z$ requires all ten numbers $N(m_i Z+r_i\delta H)$ to be distinct primes above seven different from $h$. Only the translation is random in the following expectations. For a fraction tending to one of eligible primes $h$,

$$
 \mathbb E Y = 2Ct^2+o(1),\qquad
 \mathbb E(Y)_j\ll_{B,j} t^{2j}\quad(j\ge2\text{ fixed}). \tag{1}
$$

Here $(Y)_j=Y(Y-1)\cdots(Y-j+1)$. The factorial moment upper bounds for each fixed order $j\ge2$ even hold for **every** eligible $h$ for sufficiently large $S$ depending on the fixed parameters. For the fraction tending to one where the mean estimate holds,

$$
 \Pr(Y>0)\gg_B \frac{t^2}{1+t^2},\qquad
 2Ct^2-O_B(t^4)-o(1)\le \Pr(Y>0)\le 2Ct^2+o(1). \tag{2}
$$

Indeed Cauchy–Schwarz gives the lower bound $(\mathbb E Y)^2/(\mathbb E Y+\mathbb E(Y)_2)$. For the second pair of bounds use $Y-(Y)_2/2\le\mathbf1_{Y>0}\le Y$. In the order $S\to\infty$ then $t\downarrow0$, the leading coefficient is the one predicted by $1-e^{-2Ct^2}$. The argument gives no matching fourth-order coefficient. Replacing $L$ with $\log h$ in $R$ preserves the conclusions since $\log h=L+O(1)$ uniformly.

## 2. Broad counts supply the mean

Let $X_U(h)$ count genuine hits in $B_U$. All that is needed for the first assertion in (1) is

$$
 L^{10}X_U(h)/n_U=C+o(1) \tag{3}
$$

outside a fraction tending to zero of the scales. For each $u\in B_R$, translating $B_U$ by $u$ changes $O(UR)$ lattice points. Therefore

$$
 \mathbb E Y=n_R\left(\frac{X_U(h)}{n_U}+O(R/U)\right).
$$

Since $n_R\sim 2t^2 L^{10}$, this gives the claimed mean.

Here is a direct derivation of (3) from [Wataru Kai, Theorem 12.1](https://arxiv.org/pdf/2306.16983#page=54), independent of the proposed local Gowers estimate for smaller broad boxes. Use the von Mangoldt weight $\Lambda_K$ of the principal ideal in $\mathcal O$, zero at zero. Write

$$
 T(H)=\frac1{n_U}\sum_{Z\in B_U}\prod_i\Lambda_K(m_i Z+r_i\delta H).
$$

For $s=1,2$ use the theorem on $H,Z_1,\ldots,Z_s$ in integer coordinates in $\mathcal R$, with values in $\mathcal O$. Include the form $H$ and all ten forms for each $Z_l$. Every pair has full joint rank four over $\mathbb Q$. This follows from nonzero $m_i$ and distinct $r_i/m_i$ within each copy, and independent start variables across copies. The coefficients are fixed. Full joint rank means that restricting either linear map to the integer kernel of the other gives an image of finite index, as required by the theorem. Use the full ring as the ideal and bounding parameter $\lceil 3S\rceil$. The domain is the difference of two convex sets, each a solid ellipse for $H$ times $s$ rectangles for the starts. Take the entire shell $S^2<N(H)\le4S^2$. Kai's error $O_A(S^{2+2s}(\log S)^{-A})$ is $o(S^2 n_U^s)$ on choosing $A>2Bs+2$.

Let $\rho=\pi/(3\sqrt3)$ and $t_p=p^2/|(\mathcal O/p\mathcal O)^\times|$. For a unit $H$ modulo $p\mathcal R$, multiplying each start by $H^{-1}$ gives the survival factor $v_p$ in each copy, independently. The unit fraction for $H$ is $1/t_p$ except at 2, where it is $1/2$ because $N(c+d\delta)\equiv c+d\bmod 2$. Thus the prime-step factor in the product is $2/3$ including its local normalization $t_2=4/3$. The remaining normalized local factors and residues give $C^s$. The area of the step shell in $(c,d)$ coordinates is $\pi\sqrt3 S^2$, and the areas of the start rectangles are asymptotic to $n_U$. We get

$$
 \sum_{H\text{ in shell}}\Lambda_K(H) T(H)^s
 =\frac{2\pi\sqrt3}{3\rho}S^2 C^s+o(S^2)
 =6S^2 C^s+o(S^2).
$$

Across the shell $O(S\log S)$ elements have nonzero weight and composite norm. Their norms are prime powers of exponent at least two, each contributing at most twelve generators for that power. With all weights $O(\log S)$ their total contribution is negligible. Each eligible prime $h$ has [four representatives](../prior/RADIUS.md#1-counts-and-normalizations) with identical $T(H)$ by sign symmetry and conjugation. The prime number theorem in progressions gives $\sim6S^2/L$ such representatives, each of weight $L+O(1)$. Positivity yields $\mathbb E_h T^s=C^s+o(1)$ for $s=1,2$. Thus $T=C+o(1)$ on a fraction tending to one of the scales, by mean square convergence.

For each fixed $H$, removal of composite prime-power norms among the readings costs $O(S\log S)$ starts, by injectivity in $Z$ for each position. Equality of two norms is a nonzero polynomial equation of degree at most two in the start coordinates, giving $O(U)$ points by slicing. The polynomial is nonzero by comparing the quadratic coefficients for unequal $m_i$ and the linear coefficients otherwise. All reading norms exceed $h$ for large $S$ since $U=o(S)$. The omitted terms contribute $o(1)$ to $T$. Each remaining nonzero product equals $L^{10}(1+O(1/L))$. This proves (3).

**Other ranges.** The mean argument and the sieve below work whenever $S^\epsilon\le U=o(S)$ for some fixed $\epsilon>0$ and (3) holds. The [stretched-box draft](../prior/stretched.md) supplies a proposed input at $U=S\exp(-(\log S)^\gamma)$ for some $\gamma>0$. If the [power-sized box argument](result.md) holds, one can use $U=S^{3/4+\eta}$ for any fixed $0<\eta<1/4$, corresponding to order $h^{3/8+\eta/2}$. Those extensions depend on the respective drafts. The direct proof above needs neither extension.

## 3. Sieve the translation with the step fixed

Fix $j\ge2$, $H$, and distinct offsets $u_1,\ldots,u_j\in B_R$. The $M=10j$ readings as functions of $Z_0$ have centers

$$
 D_{i,l}=-u_l-(r_i/m_i)\delta H .
$$

All are distinct. Different slopes are separated by $\gg S$ before offsets are added, while equal slopes come with distinct offsets. With a fixed common denominator $Q$ define

$$
 \Delta=\prod_{D<D'} N(Q(D-D'))>0,\qquad
 W(\Delta)=\prod_{p\mid\Delta,\ p\text{ regular}} (1+A_0/p).
$$

Choose any ordering of the centers. Regular primes omit a fixed finite set including those at most $10M$, divisors of $6Q\prod_i m_i$ and primes dividing any nonzero numerator of a slope difference. The constant $A_0$ may be sufficiently large depending on $j$.

We claim that the probability over $Z_0$ that all $j$ starts succeed is

$$
 \ll_{j,\epsilon} W(\Delta)L^{-M}. \tag{4}
$$

Apply [the square in RADIUS §4](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) with $Z_0$ as the variable. The step is already prime and contributes no sieve factor. For each regular split prime not dividing $\Delta$ each field coordinate excludes $M$ distinct residues. The forbidden fraction is $\alpha_p=1-(1-M/p)^2$. Use only these primes up to $D_0=\lfloor U^{1/10}\rfloor$, well below every reading norm. If $I_p$ indicates a forbidden class, put $g_p=(\alpha_p-I_p)/(1-\alpha_p)$ and $w_p=\alpha_p/(1-\alpha_p)$. Extend by products to squarefree integers on this support. For $G=\sum_{d\le D_0}w_d$, including $w_1=1$, every survivor has $\sum_{d\le D_0}g_d=G$.

The sum of this square over $B_U$ is $n_U G+O(U D_0^4)$ by orthogonality over complete periods. Indeed $|g_p|\le1$, its mean is zero and its second moment is $w_p$. For each pair of indices $d,e$ the incomplete boundary blocks cost $O(U[d,e])$ with $[d,e]$ the least common multiple. Thus the survivor fraction is $O(1/G)$. For $y=D_0^{1/(8M)}$, at least half the product mass of $\prod_{p\le y}(1+w_p)$ on the selected primes lies at indices $d\le D_0$. The mean of $\log d$ is at most $2M\sum_{p\le y}(\log p)/p\le 4M\log y$ for large $y$. Hence $G\gg (\log U)^M/W(\Delta)$ by [Mertens' product in the progression $1\bmod 6$](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf), since $1+w_p=(1-M/p)^{-2}$. As $\log U\gg_\epsilon L$, this proves (4).

## 4. Averaging the bad-prime factors over short offsets

We show that $W(\Delta)$ has bounded mean over distinct offsets, uniformly in $H$. The large size of $H$ compared with the offsets requires care. Since $\log\Delta=O_j(\log S)$, the product over $p>R$ is at most $\exp(O_j(\log S/(R\log R)))=1+o(1)$.

For $p\le R$ bound $W$ by a product over the finitely many pairs of centers and apply Hölder. Each fixed power of a local factor is at most $1+A/p$ for some fixed $A$. A difference using one offset cancels that offset and has no bad regular prime through $R$, since $N(H)=h>R$. For any pair involving different offsets, condition on one member of the pair. For a regular prime $p$, divisibility of the difference norm by $p$ restricts the other offset to a fraction at most $2/p$ modulo $p\mathcal R$. This follows from the two split coordinates or the one inert field, since the variable coefficient is a unit. For squarefree $d\le R$, the probability that every prime of $d$ is bad for this pair is therefore

$$
 \ll_j 2^{\omega(d)}/d .
$$

Indeed the Chinese remainder theorem gives this fraction on complete residues, each class in the offset box has $O(R^2/d^2)$ representatives, and conditioning independent offsets on being distinct costs a bounded factor.

Expand the product $\prod_{p\le R,\ p\text{ bad}}(1+A/p)$. Terms $d\le R$ have bounded total expectation by $\sum_d(2A)^{\omega(d)}/d^2<\infty$. Every index $d>R$ has a divisor $e\in[\sqrt R,R]$. Use a prime in that interval if present, otherwise multiply primes until crossing $\sqrt R$. Bound the remaining factors by $\prod_{p\le R}(1+A/p)\ll (\log R)^A$. The expected tail is at most a constant times

$$
 (\log R)^A\sum_{e\ge\sqrt R}\frac{(2A)^{\omega(e)}}{e^2}
 \ll_A (\log R)^A R^{-1/4}
$$

by convergence with denominator $e^{3/2}$. This proves the required bounded mean. Summing (4) over ordered distinct offsets gives $\mathbb E(Y)_j\ll n_R^j L^{-10j}\ll t^{2j}$, completing (1).

## 5. Fixing one translation and varying the prime scale

There is a second statement about a single placement used across the whole band of scales. For a fraction tending to one of the translations $Z_0\in B_U$, **(1) and (2) also hold when that translation is fixed and the only randomness is a uniform eligible prime $h$**. In this assertion both the mean and the upper bounds are over $h$. Here use $U=S/(\log S)^B$ and $R=tL^5$. The conclusion is for this common radius across the shell. A squeeze at nearby fixed $t$ gives the same bounds with $R=t(\log h)^5$.

First, at every fixed translation with $|Z_0|>K R$ for a sufficiently large absolute $K$, we have the factorial moment upper bound over $h$. For $j$ distinct offsets, the centers in the $H$ variable are now

$$
 0,\qquad -(m_i/r_i)(Z_0+u_l)/\delta .
$$

They are all distinct by the size restriction and the fixed separation of slopes. Take a new common denominator clearing $1/\delta$ and all slopes, enlarging the finite excluded set to cover the nonzero coefficients and their differences. Apply the square in §3 in the step box $[-2S,2S]^2$, counting also the prime step, so the sieve dimension is $10j+1$. Dividing by the number of eligible primes $\asymp S^2/L$ gives (4) for the new centers. In §4 the same bound on the bad-prime product applies. A pair involving a single offset now depends affinely on that offset with nonzero coefficient, including a pair with the origin. For pairs with two different offsets, fix one and vary the other. In both cases the varying coefficient is a unit outside a fixed finite set, so the same residue count, expansion and tail bound apply. This gives $\mathbb E_h(Y)_j\ll_j t^{2j}$. The translations excluded by the size restriction have fraction $O(R^2/U^2)$.

For the mean, let $\mathcal H$ be the set of positive-quadrant representatives, and define

$$
 M(Z_0)=\mathbb E_{u\in B_R}\mathbb E_{H\in\mathcal H}
 \prod_i\Lambda_K\big(m_i(Z_0+u)+r_i\delta H\big).
$$

We show $\mathbb E_{Z_0} M^s=C^s+o(1)$ for $s=1,2$. Fix offsets $u_1,\ldots,u_s$ in the expansion, allowing repetitions. Apply Kai's theorem to the independent variables $Z_0,H_1,\ldots,H_s$ with the $s$ step forms $H_l$ and the $10s$ reading forms $m_i(Z_0+u_l)+r_i\delta H_l$. The offsets are permitted constant terms of size $O(R)$, so the error bound is uniform. The linear parts still have full joint rank for every pair, including equal positions on different steps, since the step coefficients there are nonzero. Use only the positive quadrant in each step shell, expanding each annulus as the difference of convex regions. The quadrant area times the step normalization $2/(3\rho)$ is now $3S^2/2$, asymptotic to $L|\mathcal H|$. Removing composite step norms is negligible as in §2, now once per step variable. Replacing each actual prime step weight by $L$ changes the positive sum by a relative $O(1/L)$.

For a prime $p$, define $b_p(z)$ as the fraction of units $H$ modulo $p\mathcal R$ at which all ten readings at $z$ are units. The normalized local factor after extracting the step constants is

$$
 t_p^{10s}\mathbb E_{z\bmod p\mathcal R}\prod_{l=1}^s b_p(z+u_l).
$$

These factors equal $1+O(1/p^2)$ outside a fixed finite set, uniformly in the offsets. Indeed in either split field the $10s+s$ forms each vanish with probability $1/p$ and any pair with probability $1/p^2$, by joint rank away from those finitely many primes. The two field coordinates are independent. At inert primes the probability of any vanishing is $O(1/p^2)$. Thus one can truncate the product at a fixed large cutoff with arbitrarily small uniform error. At fixed cutoff the offsets independently approach uniform residues by the Chinese remainder theorem, and $\mathbb E_z b_p(z)=v_p$ by the unit substitution. Averaging gives the product of $t_p^{10s} v_p^s$ in the limit. Including $\rho^{-10s}$ for the readings gives $C^s$ as claimed.

Consequently $M(Z_0)=C+o(1)$ at almost every translation. In this direction the removal of composite prime-power readings and repeated norms need only hold on average over translations. For each step and each offset there are $O(S\log S+U)$ offending translations with nonzero weight by the same injectivity and slicing argument as in §2. Even after multiplying by $O(L^{10})$ and dividing by $n_U$ the error is $o(1)$. Markov's inequality discards a vanishing fraction of translations. It follows that $\mathbb E_h Y=(n_R/L^{10})(C+o(1))$ for the others. This completes the reversed assertion.


## 6. Other fixed depths

The same two conclusions extend to each **fixed** depth with $k=4q+2$. Replace ten by $k$ in the number of forms and powers of the logarithm, $R$ by $tL^{k/2}$, and $C$ by $C_k$. Indeed all slopes are distinct, since a power of five cannot equal three. The unit-step test is locally soluble at every prime. Take $Z=0$ for primes other than three and $Z=1$ at three. Outside a finite set the normalized factors are $1+O_k(p^{-2})$ by the same rank argument. The number of forms, coefficient bounds and all constants may now depend on the depth. The large-prime estimate in §4 still tends to one even at depth zero, because $R\ge tL$ and $\log R\to\infty$. This uses the direct range $U=S/(\log S)^B$.

## 7. Why the origin is still open

The [fixed-start calculation](origin.md) gives a proposed extension to smaller placement regions for ten readings and isolates the discrepancy that still needs control at the origin.

The extra translation supplies a long averaging variable. Without it the direct first-moment argument would require resolving a main term of order $S^2(\log S)^{10}$ against an error bound of order $S^4/(\log S)^A$ for fixed $A$. Even in the translated problem, the argument for (3) cannot simply be repeated for two nearby starts. The two forms at the same position then differ only by a fixed offset and fail the joint rank hypothesis. This is why (4) is an upper bound. A positive density of successful translations gives no guarantee that a specific translation, such as zero, succeeds.

[Finite checks](../checks/check_shifted.py) verify the pairwise rank condition in the four systems for ten readings and the local averaging identity for several small split, inert and ramified primes. They cannot verify the analytic estimates or single out the origin.
