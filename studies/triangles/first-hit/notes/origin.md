# Fix the start and vary the prime scale

**Research draft for review.** For most starts in a growing region this argument estimates the proportion of eligible scales at which that very start gives ten primes. It then places the short translated boxes of [the earlier draft](shifted.md#5-fixing-one-translation-and-varying-the-prime-scale) closer to the origin. One range uses Kai's theorem in the linked preprint. The smaller power-sized range additionally assumes the project's local uniformity estimate. Neither reaches the conjectured radius for the placement region.

## 1. Statement

Use the ten positions of [the study](../README.md#definition-and-conjecture), $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, $E_i=m_i Z+r_i\delta H$, $N(z)=|z|^2$. Write $\ell=\log S$, $L=2\ell$, $H=c+d\delta$ and $Z=a+b\delta$. Let $\Omega$ contain all lattice points with $c,d>0$ and $S^2<N(H)\le4S^2$, including composite norms. Use $B_U=\{Z:0<a\le U,\ |b|\le U\}$ and put

$$
 P_S(Z)=\frac{1}{(3/2)S^2}\sum_{H\in\Omega}\Lambda_K(H)\prod_{i=1}^{10}\Lambda_K(E_i),
 \qquad
 \mathfrak S(Z)=\rho^{-10}\prod_p t_p^{10}b_p(Z).
$$

Here $\Lambda_K$ is the ideal von Mangoldt weight on principal ideals, $\rho=\pi/(3\sqrt3)$ and $t_p=p^2/|(\mathcal O/p\mathcal O)^\times|$. The fraction $b_p(Z)$ of unit steps modulo $p\mathcal R$ avoiding zero norms in all readings is as in [the translated calculation](shifted.md#5-fixing-one-translation-and-varying-the-prime-scale). The denominator comes from the quadrant area $\pi\sqrt3 S^2/4$ times $2/(3\rho)$.

For every fixed $A>0$, the proposed estimate is

$$
 \mathbb E_{Z\in B_U}|P_S(Z)-\mathfrak S(Z)|\ll_A \ell^{-A}. \tag{1}
$$

Two ranges suffice, each also permitting fixed positive constant multiples of $U$.

* **Global input.** For some fixed $\gamma>0$, take $U=S\exp(-\ell^\gamma)$. This uses [Kai, Theorem 9.1 and Corollary 9.2](https://arxiv.org/pdf/2306.16983#page=37) with $s=10$. It goes below $S/(\log S)^B$ for every fixed $B$.
* **Local input.** For each fixed $0<\epsilon<1/4$, take $U=S^{3/4+\epsilon}$. This is conditional on [(U)](uniform.md) for the $U^{11}$ norm with the model of [Part VIII](twists.md). Averaging over starts while fixing the step gives a different assertion. Here we average over steps while fixing the start.

For a nonzero $Z$, except at finitely many small primes the factor of $b_p$ in each residue field $F$ of size $P$ is $1-10/(P-1)$ if $Z\ne0\bmod F$, and one otherwise. This follows by solving for the unit step. In general use the number $\nu_F$ of distinct nonzero $m_i/r_i$ for $p>3$ in place of ten. Thus outside the fixed small primes and the divisors of $N(Z)$ the normalized rational factor is $1+O(p^{-2})$. For $|Z|\ll S$ truncating the product at $Q=\exp((\log S)^{1/10})$ or at Kai's comparable cutoff costs less than any inverse log power, uniformly. Indeed there are $O(\ell)$ exceptional prime divisors with individual excess $O(1/p)$, and the product up to $Q$ is at most a fixed power of $\ell$ by Mertens' bound.

The series is zero unless $a+b$ is even, $3\nmid a$ and $7\mid a,b$. At 7 all six unit residues in each split field are forbidden if the corresponding coordinate of $Z$ is nonzero. Every other field above $p>3$ has more than ten units. Thus on this admissible set, of density $1/147$, $\mathfrak S(Z)$ is bounded below by a positive constant.

If $\pi_S(Z)$ denotes the genuine hit probability at $Z$ over the uniformly chosen eligible prime scales with positive representatives, uniformly for $Z\in B_{2U}$,

$$
 L^{10}\pi_S(Z)=P_S(Z)(1+O(1/L))+o(1). \tag{2}
$$

Indeed there are $(3/2)S^2/L$ eligible primes up to a relative $O(1/L)$ error by the prime number theorem in progressions. Nonprime norms of positive weight occur at $O(S\log S)$ steps or readings per position since the maps in $H$ are injective and these norms are prime powers of exponent at least two. For fixed nonzero $Z$, two different norms agree at $O(S)$ steps by polynomial slicing. The polynomial is nonzero by its quadratic coefficient when $|r_i|$ differ, and by its linear term otherwise. All readings exceed the step norm eventually. The remaining products have weight $L^{11}(1+O(1/L))$. This proves (2), and (1) then gives the relative asymptotic $\pi_S(Z)\sim\mathfrak S(Z)/L^{10}$ at almost every admissible start.

## 2. Replacing the weights with an arbitrary test on the start

Use $P^*_S$ and $P^0_S$ for the same sums with **all eleven factors**, including the step, replaced by the Siegel model or the plain model. In the global range these are the weights in [the stretched-box argument](../prior/stretched.md#2-replacing-the-ten-weights-while-testing-the-scale-arbitrarily), using a common bounding cube of side $O(S)$ in the integral basis. In the local range they are $W^*,W_Q$ in [Part VIII](twists.md#1-the-estimate). Write $Q$ for the corresponding cutoff, with the endpoint convention of its model. All weights are $O(\ell)$. For the corrected model take $F$ equal to the conductor norm, at most $Q^2$, or one if absent.

Let $V=S/\ell^D$ for a fixed $D$ to be chosen large. For $W=U,V$ and arbitrarily large fixed $B$, we have
$$
 \mathbb E_{Z\in B_W}|P_S(Z)-P_S^*(Z)|\ll_B\ell^{-B}. \tag{3}
$$
We also have the analogous plain estimate at $W=V$ from Kai's Corollary 9.2 with **its own** plain cutoff.

Here are the details. Put the sign of the difference, including the box restriction, on the map $Z$. Use all twelve maps $Z,H,E_1,\ldots,E_{10}$. Every pair has joint rank four. Over $\mathbb Q(\delta)$ this follows from the nonzero coefficients and distinct slopes. On reducing modulo an integer coprime to all joint determinants, a product of the twelve functions composed with these maps is bounded in absolute average by the group $U^{11}$ norm of any chosen factor times the sup norms of the others. Indeed take eleven Cauchy–Schwarz differences, each lifted to vanish on a different other map and equal the identity on the chosen map, as in [Part I §2](result.md#2-replacing-the-weights-locally). A character of the input variables is harmless. For the finite embedding use a modulus $1+n\Delta$ with $\Delta$ the product of absolute joint determinants and $n$ a sufficiently large constant times the input side, rounded up. This avoids wrap and lifts supported cubes by their square-face identities. Use the natural integral coordinates of each output, with $H$ in the basis of $\mathcal O$ when evaluating its weight.

In the global case restrict the step to $\Omega$ in the original two integer input coordinates by approximating with rectangles. This avoids imposing a sublattice condition on an output Gowers norm. Squares of side $S/\ell^J$ approximate the shell with $O(S^2/\ell^J)$ omitted points for arbitrarily large fixed $J$. Each of the $O(\ell^{2J})$ squares costs $O(\ell^2)$ in absolute Fourier coefficients. The omission costs $O(\ell^{11-J})$ after normalization. The eleven telescoping terms therefore cost
$$
 \ll (S/W)^2\ell^{O(J+1)}
 \begin{cases}
 \exp(-\ell^c)&\text{corrected model},\\
 \ell^{-B'}&\text{plain model},
 \end{cases}
$$
with some fixed $c>0$ and arbitrary $B'$. Take $0<\gamma<\min(c,1/10)$, and use the second bound only at $V$.

In the local case divide both input planes into squares of side comparable to $U$. Discard step squares meeting the shell boundary at cost $O(\ell^{11} U/S)$. For **each fixed start square** with corner $Z_1$ the output squares have centers $H_1$ or $m_i Z_1+r_i\delta H_1$, where $H_1$ ranges over step corners. They have sizes comparable to $U$, lie at distance comparable to $S$ from the origin and have bounded overlap after any fixed enlargement. This checks the family hypothesis in (U). Apply the preceding group argument after recentering, expanding each step square by Fourier series and keeping the actual sign on the start square. The contribution before normalization is at most
$$
 \ll U^4\ell^{12}\sum_{H_1,i}\|\Lambda_K-W^*\|_{U^{11}(B_{H_1,i})},
$$
where the sum includes the step weight. By (U) this is $\ll_B U^2 S^2\ell^{-B}$ after choosing enough savings. Summing over $O((W/U)^2)$ start squares proves (3) with a common model at both widths.

## 3. Moving the model comparison inward

In both models take the value zero at the origin. The original step and every reading in the regions used here are nonzero. The plain model gives $P_S^0(Z)=\mathfrak S(Z)+O_B(\ell^{-B})$ at either cutoff **uniformly** for all $Z\in B_{2V}$. For fixed $Z$ average over $H$ in the shell. A failed test at a rational prime $p$ occupies $O(1/p)$ of step residues, since every coefficient $r_i\delta$ is invertible above $p>3$. Truncate inclusion-exclusion at order $r-1$ with $r=\lceil\ell^{1/5}\rceil$. Each term through order $r$ has integer period at most $Q^r$ in each coordinate and there are at most $(r+1)Q^r$ terms. The fractional tiling error on the quadrant shell per term is $O(Q^r/S)$ by its boundary length. The complete order-$r$ remainder is $\le(O(\log\ell))^r/r!$ by independence at distinct primes. These errors save every log power even with all prefactors. The complete factors are the fractions of unit steps times $b_p(Z)$. The unit fraction cancels one $t_p$ except at two where their product is $2/3$. The resulting step multiplier, volume and normalization cancel exactly.

To eliminate the corrected part at width $U$, freeze the ten powers $N(E_i)^{\beta-1}$ at $(3r_i^2N(H))^{\beta-1}$, leaving the power for the step unchanged. For all $Z\in B_{2V}$ the pointwise cost in the normalized sum is $O(\ell^{11-D})$ by the mean value theorem. Let $D_S(Z)$ be the frozen corrected sum minus the plain sum **at its own cutoff**. Equations (3), the plain bound at $V$ and the preceding uniform evaluation for both plain cutoffs show that
$$
 \mathbb E_{B_V}|D_S|\ll_B\ell^{-B}+\ell^{11-D}.
$$

The key transfer is
$$
 \mathbb E_{B_U}|D_S|^2=\mathbb E_{B_V}|D_S|^2+O_B(\ell^{-B}) . \tag{4}
$$
Expand the square using two independent step variables. For each pair of steps passing the plain sieve on their own norms, its summand apart from bounded or polylogarithmic factors is a product of twenty sieve indicators times a bounded periodic function of $Z$ of period dividing $F$. If either step fails that sieve its summand is zero. At every large rational prime the failed fraction for the twenty tests together is $O(1/p)$ since the $m_i$ are invertible there. Use the same truncation as above, now in $Z$, keeping the bounded periodic function intact, and dropping it only for the absolute order-$r$ remainder. The fractional tiling errors over either start box sum to $O((r+1)FQ^{2r}/U)$ before the prefactors. Thus both averages equal the same complete periodic mean up to arbitrary log savings uniformly in the step pair. This proves (4) after summing with the step normalizations. In particular we never require primes to be equidistributed in individual classes at the possible exceptional conductor.

Since $\|D_S\|_\infty\ll\ell^{11}$, choose $D,B>2A+30$ and use Cauchy–Schwarz in (4) to obtain $\mathbb E_{B_U}|D_S|\ll_A\ell^{-A}$. Undoing the freeze proves (1). The choices of $D,B$ precede that of the accuracy and conductor threshold in (U).

## 4. The local factors are controlled even at the origin

Let $R=tL^5$ for fixed $t>0$. Uniformly over translations $Z_0$ of size $\ll S$ for which $Z_0+B_R$ does not contain zero, including $Z_0=0$,
$$
 \frac1{|B_R|}\sum_{u\in B_R}\mathfrak S(Z_0+u)
 =C_{10}+O_{t,\xi}(R^{-1+\xi}) \quad(\xi>0). \tag{5}
$$

To see this, for each field $F$ over $p>3$ of size $P$ write the normalized local factor relative to the start average as
$$
 w_F(Z)=1-\pi_F+\pi_F P\mathbf1_{Z=0\bmod F},
 \qquad \pi_F=\nu_F/((P-\nu_F)(P-1)),
$$
as in [the one-start identity](correction.md#3-resolving-the-boundary-of-the-grid). Keep the factors at 2, 3 and 7 as one bounded periodic factor of mean one. For all remaining fields $1-\pi_F>0$, so factor out the convergent product of these constants. Expand the others by choosing prime ideals dividing $Z$ with coefficients $0\le c_F=P\pi_F/(1-\pi_F)\le K/P$ for some fixed $K$.

First omit fields of size $P>R^2$. At a fixed nonzero $Z$ in the box there are $O(\ell/\log R)$ such prime ideal divisors so their combined relative effect is $O_t(\ell/(R^2\log R))$. The corresponding change in the uniform-residue expectation is $O(1/R^2)$ by summing $c_F/P$.

For a squarefree ideal of norm $d\le R^2$ made up of selected fields, its divisibility indicator times the small periodic factor has mean $1/d+O(1/(R\sqrt d))$ on every translated box. Indeed the lattice cosets have index a fixed multiple of $d$ and cells of diameter $O(\sqrt d)$ by principality and the fixed index of $\mathcal R$, as in [the lattice count](correction.md#2-a-variance-bound-from-averaging-over-two-starts). The coefficients are at most $K^{\omega}/d$ with $\omega$ the number of factors, so the total error is $O(1/R)$ by the convergent Euler product at exponent $3/2$.

Any larger selected product has a subproduct of norm $e$ between $R$ and $R^2$. Use a single factor there if present, otherwise multiply until crossing $R$. The remaining factors cost at most $\prod_{P\le R^2}(1+K/P)\ll(\log R)^{O_K(1)}$. The mean of the tail is therefore bounded by this times a constant times $\sum_{e\ge R}K^{\omega}/e^2$ over squarefree ideals. This is $O_\xi(R^{-1+\xi})$ by convergence at exponent $1+\xi/2$. The same estimate holds on complete residues. This proves (5) since every complete factor has mean one after normalization.

## 5. Consequence for typical translated boxes and the remaining gap

Every offset $u\in B_R$ sends $B_U$ into $B_{2U}$, where (1) holds as well. Thus the mean over placements of
$$
 \frac1{|B_R|}\sum_{u\in B_R}|P_S(Z_0+u)-\mathfrak S(Z_0+u)|
$$
saves arbitrary log powers. By Markov, outside a fraction $O_A(\ell^{-A})$ of placements this average is $O_A(\ell^{-A})$ for any prescribed $A$. Combining (2) and (5) now gives
$$
 \mathbb E_h Y=2C_{10}t^2+O_t(1/L)
$$
for those fixed placements, with $Y$ as in [the shifted-box argument](shifted.md). Its factorial upper bounds over prime scales apply to every $|Z_0|>K_0 R$ for a fixed large $K_0$, excluding only $O(R^2/U^2)$ of the translations. This proves the same positive-coverage conclusion there in both ranges of §1 under the stated inputs.

At the original placement the local estimate (5) already holds. Even the weaker signed condition
$$
 \liminf_{S\to\infty}\frac1{|B_R|}\sum_{Z\in B_R}(P_S(Z)-\mathfrak S(Z))>-C_{10}
$$
would suffice for positive coverage via (2) and the [second moment upper bound](../prior/PRIME_UPPER.md). We have not proved this condition. An exceptional fraction as small as any fixed inverse power of the logarithm in (1) could still contain every start in $B_R$.

[Exact finite checks](../checks/check_origin.py) · [Output](../checks/check_origin.txt). These verify all 66 joint ranks over the quadratic field and compare the field formula with direct enumeration of every start and unit step modulo eight small primes. The analytic estimates are outside these checks.
