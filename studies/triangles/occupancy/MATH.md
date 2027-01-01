# Which grid points can be prime?

[Results](README.md) · [Previous angle geometry](../angles/GEOMETRY.md) · [Model code](model.py) · [Lean residue checks](../lean/Occupancy.lean) · [Lean run arithmetic](../lean/Witness.lean)

The elementary restrictions below are exact. The frequency model is a conjectural specialization of established Bateman–Horn heuristics. No historical priority is claimed.

## 1. Turning the grid into polynomials

For primes congruent to 1 modulo 6 use the unique coordinates $(A,\sqrt3 B)$ with $A^2+3B^2=p$, $A=1\bmod3$ and $B>0$. A shortest step $W=(3u,\sqrt3 v)$ has squared length 12. If it joins primes $p<q$ with gap $6g$, the [square criterion](../angles/GEOMETRY.md#4-detecting-a-shortest-step-from-the-prime-gap) is

$$
4p-3(g-2)^2=s^2,\qquad s=|Av-3Bu|.
$$

A continued straight step adds 24 to each successive gap. By expansion the squared radii along the entire line are

$$
P_j=\frac{s^2+3(g-2+4j)^2}{4},\qquad
P_{j+1}-P_j=6(g+4j).
$$

In particular $P_0=p$, $P_1=q$, $P_2=r=2q-p+24$. The coordinate identities hold whether the later norms are prime or composite. In the scan the initial radius exceeds 15,000 and $1\le g\le100$. At even g the step is vertical upward. At odd g the initial positive coordinate $B=|g-2-us'|/4$ from the square criterion, with $|s'|=s$, is much larger than 6. Thus for the six displayed positions the canonical upper half-plane is preserved.

The positive parameters giving odd integral norms congruent to 1 modulo 6 satisfy $3\nmid s$ and either (i) $g$ odd and $s$ odd or (ii) $g$ even and $s\equiv g\bmod4$. This follows by reducing the numerator modulo 8 and 3. Their densities among integers s are $1/3$ and $1/6$ respectively. Exclude $g=2$ since $P_0$ is then a square. In each allowed progression the $P_j$ for $j\ge0$ are distinct irreducible quadratics with positive leading coefficient. In particular the constants inside the squared expressions are nonzero and their squares are distinct. A fixed progression may be taken modulo 12, making all coefficients integers.

## 2. An exact three-to-one contrast for a finite sieve

Fix a prime $\ell\ge5$. Let $\nu_k$ count residues s modulo $\ell$ that make at least one of $P_0,\ldots,P_{k-1}$ divisible by $\ell$. Write $\chi(\ell)=1$ at $\ell\equiv1\bmod3$ and $-1$ at $\ell\equiv2\bmod3$. Among the **distinct** squares $(g-2+4j)^2\bmod\ell$ let z indicate the presence of zero, and let d count the nonzero classes. Then

$$
\nu_k=z+(1+\chi(\ell))d.
$$

A zero constant forbids just $s=0$. A nonzero one requires a square root of $-3$ to make a norm vanish. Such a root exists exactly when $x^2+x+1$ has a root, equivalently when the multiplicative group modulo $\ell$ contains a primitive cube root of unity. Distinct squares exclude disjoint residues. For uniform s the conditional fraction passing the next divisibility test after the first two pass is $(\ell-\nu_3)/(\ell-\nu_2)$.

| $g\bmod7$ | Surviving s for two positions | For three | For four | For five | For six |
|---:|---:|---:|---:|---:|---:|
| 0 | 5 | 3 | 1 | 0 | 0 |
| 1 | 3 | 2 | 2 | 2 | 0 |
| 2 | 4 | 2 | 0 | 0 | 0 |
| 3 | 3 | 3 | 3 | 2 | 0 |
| 4 | 3 | 1 | 0 | 0 | 0 |
| 5 | 4 | 4 | 2 | 0 | 0 |
| 6 | 3 | 1 | 1 | 1 | 1 |

For $g=3$ (gap 18) the third position adds no obstruction at 7. For $g=6$ (gap 36) just one of three s residues survives, namely zero. At 5 both have conditional survival one. For every prime at least 11, the three squares for either g are distinct and nonzero modulo that prime. This follows from the two lists $(1,5,9)$ and $(4,8,12)$ by inspecting the sums, differences and entries.

Consequently for **any finite set of primes at least 5 that includes 7**, among parameters uniformly distributed over complete allowed residue periods and conditioned on the first two positions passing the sieve, the third-position survival ratio for gap 18 versus gap 36 is exactly 3. The Chinese remainder theorem multiplies the local fractions. It does not assert that actual prime pairs sample those residues uniformly.

For ordinary integer progressions starting at $p=1\bmod6$, the analogous offsets are $0,6g,12(g+2)$. Count their distinct residues modulo each prime. At 7 the conditional fractions for g equal to 3 and 6 are 1 and $4/5$. At all other primes at least 5 these two gap choices have equal fractions. This gives the corresponding ordinary sieve ratio $5/4$.

## 3. Why six is possible, and why 420 is the minimum span

At 7 the table leaves one possibility for six primes above 7. It requires $g=6\bmod7$ and $s=0\bmod7$. This is the only local obstruction to a six-position family for fixed g in our admissible set. At inert primes at most one residue is forbidden, and at split primes at least 13 there are at most twelve forbidden residues. Avoiding a fixed divisor gives no general proof that a line contains six primes.

The required residues give $P_j=12(j+1)^2\bmod7$. Combining with $P_j=1\bmod6$ yields the mirror sequence

$$
19,\quad13,\quad31,\quad31,\quad13,\quad19\pmod{42}.
$$

The immediately preceding and following norms are divisible by 49. Seven straight positions always include a multiple of 7, as shown separately in [LatticeShells.lean](../lean/LatticeShells.lean). The span for six is

$$
P_5-P_0=30g+240\ge420
$$

because $g>0$ and $g=6\bmod7$. The witness in [witness.py](witness.py) achieves equality with $g=6$, $s=2a$ and $P_j=a^2+12(j+1)^2$. In this formula choose the sign of a to give the canonical horizontal coordinate. The vertical coordinate in integer units is $2(j+1)$. By the [signed four-wave identity](../trace/README.md) the reading is $2A$ for every one of these primes. For $A=1035591569467$ the shared value is $2071183138934$. This follows from the exact identity without simulating a signal out to these indices.

**Allowing turns.** This span bound also holds for six successive primes in the 1 modulo 6 subsequence when each transition is shortest, even if straightness is not assumed. A hypothetical span at most 420 forces all five gaps to be at most $6\cdot70$. A change of direction would put the middle prime of that turn at most $3\cdot70^2+4=14,704$ by the [two-step argument](../angles/GEOMETRY.md#5-why-the-next-gap-can-grow-by-exactly-24). The last would be at most 15,124. Exhaustive trial division and coordinate enumeration in [witness.py](witness.py) give 871 eligible primes there, 27 shortest transitions and maximum run length three. Thus a run of six with span at most 420 would have to be straight. The example attains 420. We make no claim about the earliest such example, about longer bent paths with larger spans or about the minimum span of primes without the grid condition.

## 4. From sieve fractions to conjectural counts

Use the [Bateman–Horn framework, section 3.6](https://arxiv.org/pdf/1807.08899#page=10) and [Li’s finite-range logarithmic weighting, Conjecture 2.1](https://arxiv.org/pdf/1906.03370#page=2). On an admissible progression the primes 2 and 3 supply a factor $3^k$. The tuple constant is

$$
C_k(g)=3^k\prod_{\ell\ge5\ \mathrm{prime}}
\frac{1-\nu_k/\ell}{(1-1/\ell)^k}.
$$

If an obstruction occurs take the value zero. To avoid a slowly converging term, use the Dirichlet character modulo 3. Its value $L(1,\chi)=\sum_{j\ge0}(1/(3j+1)-1/(3j+2))=\int_0^1 dx/(1+x+x^2)=\pi/(3\sqrt3)$. Removing the factor at 2 from the reciprocal Euler product gives

$$
C_k(g)=\left(\frac{6\sqrt3}{\pi}\right)^k
\prod_{\ell\ge5\ \mathrm{prime}}\frac{1-\nu_k/\ell}
{(1-1/\ell)^k(1-\chi(\ell)/\ell)^k}.
$$

For $g\le100$, $k\le6$ all primes at least 127 give $\nu_k=k(1+\chi(\ell))$. Each remaining corrected factor is $1+O_k(\ell^{-2})$. [model.py](model.py) truncates the corrected product at one million, then applies 128-point Gauss–Legendre quadrature to

$$
\delta_g C_k(g)\int_{\sqrt{4L-3(g-2)^2}}^{\sqrt{4U-3(g-2)^2}}
\prod_{j=0}^{k-1}\frac{1}{\log P_j(s)}\,ds
$$

for $L<p\le U$ with the progression density $\delta_g$ from section 1. The displayed decimals identify the frozen numerical output. They do not give rigorous error bars.

For **already selected prime pairs**, score the estimated chance $C_3(g)/(C_2(g)\log r)$ separately. The ordinary comparison uses the corresponding ratio for the three linear forms from section 2 without the character correction. Both are local probability heuristics. Neither assigns a probability of being *next* without accounting for intervening primes. To screen through B, give zero to candidates with a detected divisor and divide the probability on survivors by the product of the model’s own conditional survival fractions through B. The base model uses $3/\log r$ and factors $1-1/\ell$. All actual candidates are much larger than the screen. Scores average the base-two log probability of the observed binary outcome over **all** starting pairs, including screened-out composites.

## 5. A conditional observation about intervening primes

For a **fixed** admissible g and k, suppose Bateman–Horn holds for the tuple on each allowed progression and for its admissible single-polynomial extensions. Inserting an intervening eligible number means requiring another quadratic $P_0+6m$ for some fixed positive m not among the prescribed offsets. It is distinct and irreducible. If there is a fixed divisor the extended tuple has at most finitely many simultaneous prime values. Otherwise the conjecture predicts order $S/(\log S)^{k+1}$ through parameter S compared with order $S/(\log S)^k$ for the starting tuple. There are finitely many possible intervening positions. Under those hypotheses their relative contribution tends to zero. This conditional limiting statement can be a poor guide to finite counts and is not uniform over growing gaps.
