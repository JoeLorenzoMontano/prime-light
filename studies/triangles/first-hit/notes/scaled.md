# Genuine first hits on a grid with a prime multiplier

**Proof draft for review.** One change makes the predicted first-hit distribution accessible to a theorem on simultaneous prime values. Multiply **every** start by a single Eisenstein integer of prime norm. This keeps the origin fixed, preserves the shape in the complex plane and uses genuine primality throughout. The radius is measured in the original grid indices. The multiplier grows with the experiment. The argument cannot set it to 1.

## 1. Statement

Use $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, $N(x+y\delta)=x^2+3y^2$ and $L=2\log S$. Use the [positions and local constants](../prior/RADIUS.md#1-counts-and-normalizations) at one or more **fixed** depths $q\ge0$. Depth $q$ has $k_q=4q+2$ readings, starting with $(1,\pm1)$ and adding $(5^i,\pm1),(5^i,\pm3)$ for $1\le i\le q$. Choose $b>\max_q k_q/2$ fixed and $V=S/L^b$.

Independently choose $H=c+d\delta$ and $A=e+f\delta$ with positive integer coordinates and prime norms
$$
 S^2<h=N(H)\le4S^2,\qquad V^2<N(A)\le4V^2.
$$
Each choice is uniform on the indicated prime points. This amounts to drawing eligible primes in the two shells and taking their unique positive representatives. For the start $Z=a+j\delta$, $a>0$, test the readings

$$
 N(mAZ+r\delta H),\qquad (m,r)\in\mathcal P_q.
$$

Require distinct primes greater than seven, all different from $h$, within each start. Let $X_q(s)$ count hits through index radius $\max(a,|j|)\le D_q\sqrt{s/(2C_{k_q})}$, with $D_q=L^{k_q/2}$. Use the same $H,A$ at every depth.

**Claim.** At each depth, increments on finitely many disjoint bounded time intervals in $s\ge0$ converge jointly to independent Poisson counts of means equal to the interval lengths. This holds jointly with independence across the chosen distinct depths. It holds in three senses.

* Both $H$ and $A$ drawn as above.
* Fix a typical $A$ and vary $H$.
* Fix a typical $H$ and vary $A$.

In the last two statements each conditional probability of a specified vector of counts converges in probability over the fixed variable. No deterministic exceptional sequence is covered. In particular if $R_{*,q}^{A}$ denotes the first hit in index radius, then in each sense

$$
 \Pr(R_{*,q}^A>t(\log h)^{k_q/2})\longrightarrow
 e^{-2C_{k_q}t^2}\qquad (t\ge0).
$$

For ten readings this yields an analogue of the proposed fifth-power law. In physical coordinates $AZ$, lengths in the norm metric have grown by $|A|$, and only points of the sublattice $A\mathcal R$ are tested. This makes the result substantially different from a bound at the unchanged origin on the original unit grid.

## 2. Simultaneous prime estimates

Fix any mixed factorial moment order. In a single copy select the required tuple of index starts, distinct within each depth, meeting the radial interval restrictions. Attach to every reading its center $(m/r)Z$ in the index plane. Initially assume all centers are pairwise distinct. Let $n$ be their total number. Consider the forms in $H,A$

$$
 H,\quad A,\quad mZA+r\delta H.
$$

With $Z$ held fixed in the coefficients these are linear over $\mathbb Q(\delta)$. Two reading rows $(r\delta,mZ)$ are proportional exactly for equal centers. All other pairs are independent because $mZ,r\delta$ are nonzero. Thus the restriction of one integral map to the kernel of the other has rank two with finite cokernel in $\mathcal O$.

For the two conditional second moments, take two independent tuples, using either the forms in $(H_1,A),(H_2,A)$ or those in $(H,A_1),(H,A_2)$. Include the common prime form only once. The rank condition across copies follows from the nonzero coefficients of the unshared variables. Even identical tuples in the two copies are permitted. Within each copy the argument also applies to one chosen reading per distinct center of a tuple with overlaps.

For a tuple $\mathcal T$ with one reading per center define $P_p(\mathcal T)$ as the probability, over a uniform unit $U$ in $\mathcal R/p\mathcal R$, that all $N(mZ+r\delta U)$ are nonzero modulo $p$. With $\rho=\pi/(3\sqrt3)$ and $t_p=p^2/|(\mathcal O/p\mathcal O)^\times|$ put

$$
 \mathfrak S(\mathcal T)=\rho^{-n}\prod_p t_p^n P_p(\mathcal T).
$$

Here $n$ counts only the chosen readings. For one or two copies the joint probability of prime readings with the stated within-start exclusions equals

$$
 \big(1+o(1)\big)\prod_{\mathcal T}
 L^{-n(\mathcal T)}\mathfrak S(\mathcal T)+O_E(L^{-E}) \tag{1}
$$

for every fixed $E>0$, uniformly over these tuples. For a reduced tuple we impose exclusions only among the retained readings. Three details justify (1).

**Analytic input.** Apply [Wataru Kai, *Linear patterns of prime elements in number fields*, v5, Theorem 12.1, p. 54](https://arxiv.org/pdf/2306.16983v5#page=54) as in the [broad count argument](shifted.md#2-broad-counts-supply-the-mean). Use the whole ring $\mathcal O$ as output ideal, integral coordinates in $\mathcal R$ for every variable, and the product of the positive-quadrant elliptical shells, expressed by differences of convex sets. With $u$ step variables and $v$ multiplier variables the input dimension is $2(u+v)$, and the enclosing size can be $\lceil 3S\rceil$. Coefficients are $O(L^{\max k_q/2})$ and offsets vanish. The theorem allows any fixed logarithmic saving exponent large enough to cover this coefficient growth. The volume loss at normalization is $O(L^{2bv})$. Take the saving larger than this exponent plus $E$ and all fixed powers needed for the weights. This use of a preprint is a mathematical dependency, not an independent verification of its proof.

**Local factors.** Each anchor $H$ or $A$ contributes normalized local factor one at odd primes and $2/3$ at 2. At odd primes the two orders agree locally. At 2 the image of $\mathcal R$ in $\mathcal O/2\mathcal O$ is $\mathbb F_2$, and half the input residues map to its nonzero element. Conditional on all anchors being units, the ratios $U=H/A$ in the separate copies are independent uniform units. Indeed this holds conditional on the shared variable in either doubled system, since multiplication by a unit and inversion permute the unit group. Dividing the readings by $A$ now gives exactly $P_p$ per copy, including at 2 and 3. This explains the factorization in (1). For an anchor of shell size $M=S$ or $V$, the quadrant area times its residue and local normalization is
$$
 \frac{\pi\sqrt3 M^2}{4}\frac{2}{3\rho}=\frac32 M^2.
$$
This agrees asymptotically with $2\log M$ times the number of eligible prime anchors by the prime number theorem in the progression $1\bmod6$.

**Removing weights.** The theorem counts products of prime-ideal von Mangoldt weights. The number of elements of size $O(S)$ with nonzero weight and composite norm is $O(S\log S)$ by summing prime powers of exponent at least two, with bounded multiplicity per power. For any reading, fix the other variables and vary its $H$. The argument map is injective. The same bound thus removes composite norms there, and for anchor forms use the corresponding shell size. The normalized losses beat every inverse power of $L$, even with all the weights. Since $|AZ|=O(V\max D_q)=o(S)$, every reading exceeds $h$ for large $S$. Within a start, different centers give different quadratic polynomials in the step coordinates for fixed $A$. By slicing, equalities remove $O(S)$ step choices per pair. For prime values the remaining weights are $L+O(1)$ for steps and readings and $2\log V+O(1)$ for multipliers. This proves (1).

## 3. Averaging over the index starts

For a prescribed tuple with $j_q$ starts of depth $q$ let $n=\sum_q k_q j_q$ before removing overlaps. At each depth the set for a time interval $(s_1,s_2]$ has size
$$
 D_q^2(s_2-s_1)/C_{k_q}+O(D_q+1).
$$
Work with fixed positive-length intervals. For separated tuples, the sum of $\mathfrak S$ divided by the product of the unrestricted interval sizes tends to $\prod_q C_{k_q}^{j_q}$.

Here is a direct proof. Clear fixed denominators in all nonzero differences of centers including zero as a center, and let $\Delta$ be the product of their norms. For separated tuples $1\le\Delta\le L^{O(1)}$. At ordinary primes the normalized factor is $1+O(1/p^2)$ by excluding $n$ unit classes in each field, as in [the fixed-tuple calculation](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple). Except for fixed small primes, factors at $p\mid\Delta$ are $1+O(1/p)$. Truncate at $z=c\log L$ with $c>0$ small enough that $M=\prod_{p\le z}p\le L^{1/4}$. The remaining product is uniformly $1+o(1)$ since
$$
 \sum_{p>z,\ p\mid\Delta}p^{-1}\le\frac{\log\Delta}{z\log z}=o(1).
$$
The truncated product is bounded by a fixed power of $\log L$ even for nonseparated tuples when all readings are retained, by the product bound on $t_p^n$.

Extend this truncated average to all tuples. Each pairwise coincidence of centers costs proportion $O((\min D_q)^{-2})$ since one start is then fixed by another. Each interval's uniform residues modulo $M$ have total variation error $O(M/D_q)$ by counting the two coordinates in boxes and subtracting. Both errors remain negligible after multiplication by the truncated bound. Conditional on the step residue at each prime, the starts are now independent uniform residues. Dividing every start by this unit leaves $v_{q,p}$ for each depth-$q$ start. The Chinese remainder theorem gives the claimed product after sending $z$ to infinity. This proves the average without requiring the intervals for different depths to have comparable radii.

**Overlaps.** Join starts with a shared center into components. All members of a component are fixed positive rational dilates of one root from a finite set of possible ratios. A component whose smallest depth has $k$ readings thus has $O(L^k)$ choices for the root. A singleton contributes exactly $k$ centers. A nonsingleton component contributes at least $k+1$ distinct centers. Indeed, if a larger depth occurs it alone supplies more, and otherwise two distinct positive dilations of the same finite set cannot coincide as sets. Different components have disjoint centers. Apply (1) with one representative per center and the uniform polylogarithmic bound on the singular series just proved for distinct centers. Each nonsingleton saves at least one power of $L$, giving $o(1)$ total after summing the finitely many component types. The additive error sums to $o(1)$ by taking $E>n+1$.

## 4. From moments to the waiting law

By (1) and §3 the separated contribution to each mixed factorial moment tends to the product of the time interval lengths raised to their respective orders. Indeed $D_q^2=L^{k_q}$ cancels the denominator for every start, and the $C_{k_q}$ cancel as well. Its conditional mean, with either anchor fixed, has second moment tending to the square of that limit by the corresponding doubled system and the exact local factorization. Thus these conditional moments converge in probability. The nonnegative overlap contribution vanishes in conditional mean in probability by Markov's inequality applied to its unconditional mean.

For any fixed finite list of intervals take a subsequence along which all orders converge almost surely, by diagonal extraction from any starting subsequence. Independent Poisson variables are moment determinate. The method of moments gives the stated joint count distributions on that subsequence and hence conditional convergence in probability along the full sequence. The zero-count event gives the first-radius tail. Monotonicity and continuity also allow $L$ to be replaced by $\log h=L+O(1)$ and convergence uniformly over any compact range of $t$.

## 5. What survives on the original grid?

The [finite checks](../checks/check_scaled.py) verify small-prime unit changes, the rank tests and genuine examples. [Output](../checks/check_scaled.txt). The theorem above is a draft based on the cited analytic result. The checks cannot establish the limits or novelty.

Multiplication by $A$ preserves all ratios of displacements. Its two independent integer coordinates are what give the forms full joint rank. The original $A=1$ belongs to none of these growing shells. At fixed $A$, as functions of $H$ alone, all reading maps have parallel linear parts and the theorem invoked in §2 no longer applies. Showing that the original first-hit tail agrees with the averaged one is open. A [different rearrangement](bands.md) preserves ordinary neighboring displacements within each of many growing bands while still supplying two averaging coordinates.
