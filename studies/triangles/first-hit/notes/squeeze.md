# Smaller displacements and a bound on exceptional vectors

**Proof draft for review.** Use the notation, prime scales and band permutation of [bands §§1–2](bands.md), keeping $w=\lfloor D/\sqrt L\rfloor$. Two changes to that calculation let us shorten the displacement. Use the stronger of Kai's two approximation estimates and compute the resulting model with the vector held fixed.

## 1. Statement

Let $\mathcal P$ be the lattice vectors $P=x+y\delta$ with

$$
 L^{k+3}<x\le S/L^2,\qquad |y|\le S/L^2.
$$

All the bands and their translates still fit and stay separate. Take **any** law $\nu_S$ on $\mathcal P$, independent of the prime scale, with

$$
 \max_P\nu_S(P)\le S^{-2}\exp(b_S),\qquad b_S\ge1,\quad \log b_S=o(\log L). \tag{1}
$$

The two conditional limits for genuine counts and first-radius tails in [bands §1](bands.md#1-an-involution-and-two-conditional-limits) continue to hold. No equidistribution assumption on the vectors modulo small primes is needed. For example a uniform rectangle $V/2<x\le V$, $|y|\le V$ works with

$$
 V=S\exp(-\exp(\sqrt{\log L})).
$$

Even the largest displacement here is $o(S/L^A)$ for every fixed $A$. It is still far larger than $D$.

In particular, fix an event specifying counts in finitely many fixed intervals and a tolerance $\epsilon>0$. The number of individual vectors in $\mathcal P$ for which the probability over prime steps differs from its Poisson value by more than $\epsilon$ is at most

$$
 S^2\exp(-L^{c}) \tag{2}
$$

for some $c>0$ depending on the event, depth and tolerance, for all large $S$. Otherwise take a sequence of failures with $c=1/j\to0$ and use the uniform law on the exceptional sets along this sequence. It satisfies (1), a contradiction. The same argument gives (2) for the supremum of the first-tail error on any fixed compact interval.

## 2. A comparison that permits arbitrary vector weights

In the regular moment systems of bands §2, add the projection $P$ for each vector variable to the list of forms, with weight $S^2\nu_S(P)$. These additional maps also have joint rank four with any other map on the list. In particular every reading has a nonzero coefficient of a step variable. Keep the step and reading forms, the shell restrictions and the two doubled systems of that section.

Let $a$ be the number of independent steps and $n$ the total number of readings. Write $N_0=\lceil3S\rceil$ and take the integral-basis cube of radius $N=(d+1)A N_0$ for the targets, with $d$ the total number of integer input coordinates and $A$ a common integer upper bound for the affine sizes at scale $N_0$. We can take $A=L^{O(1)}$. For $\mathcal O=\mathbb Z[(1+\delta)/2]$ use [Kai, Definition 6.2 and Theorem 6.1](https://arxiv.org/pdf/2306.16983v5#page=22) at this $N$. The Siegel model evaluated at a nonzero element $E$ is

$$
 U(E)=c_K^{-1}\left(\prod_{p<Q} t_p\,\mathbf1_{p\nmid N(E)}\right)
 \left(1-\psi((E))N(E)^{\beta-1}\right).
$$

$N(E)$ denotes the field norm. The model uses Kai's $Q=Q(N)$ with $(\log N)^{1/100}\le\log Q\le(\log N)^{1/3}$. Omit the character correction when absent. Otherwise it uses a real exceptional character of conductor norm $F<Q$, periodic on principal arguments modulo the integer $F$. The constants $c_K,t_p$ are from bands §2.

The probability of all genuine tests for a regular tuple, single or doubled, is

$$
 \frac{1+O(1/L)}{(3S^2/2)^a L^n}
 \mathbb E_{\nu_S}\sum_{H_1,\ldots,H_a}
 \prod_{\text{steps and readings }E} U(E)
 +O_B(L^{-B}) \tag{3}
$$

for every fixed $B$. The sum is over **all lattice steps** in the positive shells. Vector copies are independent when doubled. To prove this, first replace genuine tests by ideal von Mangoldt weights as in bands §2. Prime powers and equalities contribute negligible errors uniformly even at fixed vectors.

Telescope the von Mangoldt factors to $U$. The global integral-basis cube estimate of [Kai, Theorem 9.1](https://arxiv.org/pdf/2306.16983v5#page=37) bounds each difference in every needed fixed Gowers norm by $\exp(-L^\alpha)$ with $\alpha>0$ small enough. Apply [Kai, Theorem D.3](https://arxiv.org/pdf/2306.16983v5#page=76) to each term on the input cube with the shells expanded as differences of convex restrictions. Divide the step and reading factors by $O(L)$ and the vector factors by $\exp(b_S)$ to make them one-bounded. Use the full target cube and unit modulus in Theorem 9.1. Truncate all normalized functions outside the target cube, which contains every argument on the input cube. Pairwise finite cokernel gives fixed complexity by the singleton partition. For any two maps, the image of the kernel of the second under the first has full rank, hence finite index. With $Y=\exp(L^{\alpha/2})$, $M=\sqrt Y$, the normalized cost, restoring the weights, is at most

$$
 L^{O(1)}e^{2b_S}\left(e^{-L^\alpha}Y^d+1/M+M\log(Y)/Y\right)=O_B(L^{-B}).
$$

The vector factors are kept intact. Their $S^2$ normalization accounts for the vector dimensions in the cube average. This proves (3). Through any prescribed finite moment order one can even take $b_S=L^\gamma$ for sufficiently small fixed $\gamma>0$.

## 3. Model calculation at fixed vectors

Consider first a single step $H$ with $n$ readings. This includes two tuples using independent vectors and a shared step. The centers are $0$ and the $\lambda Y_l$ of bands §4. Initially suppose these centers are all distinct. Within one regular tuple this follows from separation of the slopes $\lambda i_l$ by at least $1/3$ and $x>L^{k+3}$. For two tuples at one step, each cross coincidence prescribes a unique second vector given the first. Across every possible pair of regular tuples in a compact display window this costs $L^{O(1)}e^{b_S}/S^2$ in probability and can be discarded even with trivial polynomial-in-$L$ bounds for all weights.

With $H$ uniform in the units of the suborder $\mathcal R=\mathbb Z[\delta]$ modulo $p$, denote the local probability of all reading units by $b_p(\mathbf Y)$. After division by $3S^2/2$, the character-free part of the lattice sum is, up to $O_B(L^{-B})$,

$$
 \mathcal S_Q(\mathbf Y)=c_K^{-n}\prod_{p<Q} t_p^n b_p(\mathbf Y). \tag{4}
$$

The normalization of the step at 2 and its shell area are exactly as in bands §2. For each nonempty subset of character corrections, we have the same calculation with the extra periodic factors inserted into the complete residue average, and with a normalized archimedean integral of modulus at most one. In particular the main term in modulus is bounded by (4).

Here is a direct justification of the approximation. Expand avoidance of the rational primes $p<Q$ by inclusion-exclusion up to $r=\lceil L^{1/5}\rceil$. At each prime failure has probability $O_n(1/p)$ and the complete failure tests are independent across primes. The pointwise remainder in absolute value is bounded by the sum of order-$r$ intersections if we stop just before order $r$. This bound applies even with signed periodic factors of modulus at most one. Tile the shell in each retained term or remainder bound by complete squares modulo $F$ times the selected prime product, using $F=1$ in the absence of the character. Smooth norm powers have size at most one and gradient $O_n(1/S)$ near the shell. The tiling and truncation errors together, both for the lattice and the full residue calculation, are bounded by

$$
 L^{O(1)}\left((r+1)FQ^{2r}/S+(C_n\log L)^r/r!\right).
$$

This is negligible to all fixed logarithmic orders. Independence for the remainder is needed only after dropping the bounded character factors. The case of two independent steps at one vector factors at fixed vector.

## 4. Mean of the model over the short offsets

Use independent uniform display offsets in their full bands, allowing clipping by the desired intervals when taking sums as in [bands §§3,7](bands.md). Put $\Delta$ equal to the product of the cleared norms of the center differences, including differences with zero. For any fixed list of band indices and vectors the weight $W=\prod_{p\mid\Delta}(1+C_n/p)$ has bounded mean square on separated tuples, setting it to zero at coincidences. Indeed the proof of bands §7 applies to each difference, including across vector copies. At all sufficiently large $p$ the probability of $p\mid\Delta$ on separated tuples is $O_n(1/p+1/w)$ by varying a coordinate of one offset. These statements also hold for the identity $P=0$.

Outside the fixed bad primes and those dividing $\Delta$, the local factor in (4) equals $1+O_n(p^{-2})$ by counting excluded residues in the step. At the other sufficiently large primes it is $1+O_n(1/p)$. Thus (4) is $O_n(W)$. Truncation at $z=c_0\log L$ costs $o(1)$ in band mean. Indeed its error is bounded by a constant times

$$
 W\min\left(1,\sum_{p>z}p^{-2}+\sum_{p>z,\ p\mid\Delta}1/p\right).
$$

The parenthesized sum has mean $O_n(1/z+(\log L)/w)$ since $|\Delta|\le S^{O(1)}$ and Cauchy–Schwarz applies. In upper bounds extend clipped bands to full bands. The truncated product averages over offset residues just as in bands §3, now with the vector fixed, since translation by $i_lP$ still permutes those residues. With $c_0$ sufficiently small its aggregate mean is $C_k^{n/k}+o(1)$ in the sense of that section.

It remains to discard the nonempty character terms. By Kai's Theorem 6.1 the conductor norm tends to infinity whenever present. Some prime ideal dividing the conductor has rational characteristic $p\to\infty$. Indeed an odd local quadratic character has conductor exponent at most one by the odd order of the higher unit groups, and at 2 all sufficiently deep units are squares by Hensel's lemma. At the chosen residue field of size $f$, the primitive local component is the nontrivial quadratic character. Away from $p\mid\Delta$, the subset product is a quadratic character of a squarefree product of distinct nonconstant linear factors in the field variable $H$. The [Weil character sum bound](https://combinatorialpress.com/article/jcmcc/Volume%20055/vol-055-paper%2019.pdf#page=3) (Lidl and Niederreiter, *Finite Fields*, Theorem 5.41) gives $O_n(\sqrt f)$ for its complete sum. Excluding all forbidden roots costs $O_n(1)$. Relative to the plain local survival this saves $O_n(f^{-1/2})$. Other field components and primes cost at most their plain survival by absolute values. The offsets with $p\mid\Delta$ contribute $o(1)$ in band mean by the probability estimate above and the bounded second moment of $W$. This disposes of all corrections.

For the regular systems (3) now gives the same limiting mixed factorial moments and doubled moments as in bands §4. The irregular estimates there are uniform in $P$ and make the omitted counts negligible in probability. For the moment argument one can also pass from regular factorial sums to full factorial sums in conditional $L^1$ by these nonnegative bounds. This proves both conditional laws by the same moment and mesh arguments.

## 5. What the model proves at the unchanged origin

Even for $P=0$, a **model** process has the claimed limit. Choose a lattice step in the shell with probability proportional to $U(H)$, and then independently at each displayed site keep it with probability $\prod_{\rm readings} (U(E)/L)$. Use one common target scale $N=S L^{O(1)}$ throughout. Set the probability to zero at the equality exclusions from the original search, including coincidence with the step norm. The probabilities lie in $[0,1]$ for large $S$ since $U\ll\log Q=o(L)$. The normalizer is $(1+o(1))3S^2/2$ by §3 with no readings and the same character bound for the step alone. Equality exclusions cost a negligible error by slicing.

The separated tuples average as in §4, using every band including the inner one. In the small-prime residue average one can first include all tuples, removing repeated starts and exact center coincidences at a cost $o(1)$ in the normalized truncated mean by their cardinality. For tuples with $M<n$ distinct reading centers use the bound $O_n((\log Q)^{n-M}(\log L)^{O_n(1)})$ for the model sum normalized by $3S^2/2$. Indeed except for the fixed small primes the duplicate avoidance tests agree, and the extra prefactors cost $O(\log Q)$ each by Mertens. The component count in bands §4 gives $O(D^{2b})$ tuples with $b<j$ components and $M>kb$. Their contribution after $L^{-n}$ normalization vanishes. This proves the same limiting factorial moments.

This last calculation isolates the missing comparison. At $P=0$ the step and reading forms lose the rank required for (3). Neither the exceptional-set estimate nor the model calculation supplies that comparison for the genuine prime labels.
