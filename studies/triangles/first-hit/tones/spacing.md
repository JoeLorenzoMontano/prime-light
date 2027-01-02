# The signed counts on a successful row move in equal steps

**A consequence of the triangular-wave identities.** The arithmetic progression is in a signed count attached to each number. The primes themselves need not be equally spaced. The count uses triangular frequencies $0,1,3,6,\ldots$, a different input from the [1,000 Riemann ordinates](PLAN.md).

## 1. From a count to coordinates

For $n\equiv1\bmod6$ form the ordered quartets of triangular numbers summing to $(n-1)/2$. Mark an index $j$ when $3\mid 2j+1$. Either none or three of the indices in each quartet are marked. Call the respective counts $N_0,N_3$ and put $T(n)=N_0-2N_3$. Two inputs are needed.

* $N_0+N_3=\sigma(n)$, the sum of positive divisors, by the [four triangular numbers formula](../../README.md).
* For a prime $p=x^2+3y^2>3$, $T(p)=2x$ if $x\equiv1\bmod3$ and $T(p)=-2x$ if $x\equiv-1\bmod3$. See the [reflection argument](../../PHASE.md#a-four-dimensional-reflection-gives-the-counts) and [sign derivation](../../trace/README.md#a-geometric-interpretation). A prime cannot have $y=0$ here.

For instance $N_0=10,N_3=4$ for 13. Its reading $T(13)=2$ gives $x=1$ and the positive choice $y=2$. This determines the step used below. It does not give the starting point of a successful row.

## 2. The spacing rule

In the [original search](../README.md#definition-and-conjecture), take a successful row with start $(a,b)$ and step $(c,d)$. At stretch $m=5^i$ let $r=-1,1$ for $i=0$ and $r=-3,-1,1,3$ thereafter. Write

$$
 x_r=ma-3rd,\quad y_r=mb+rc,\quad n_r=x_r^2+3y_r^2.
$$

Here $3\nmid a$, since otherwise every reading would be divisible by three. Choose $\epsilon\in\{1,-1\}$ so $\epsilon a\equiv1\bmod3$. Each $n_r$ is an odd prime above seven, congruent to one modulo three by its representation. Because $x_r\equiv(-1)^ia\bmod3$, the sign is the same across a stage. Therefore

$$
 T(n_r)=2\epsilon(-1)^i(5^i a-3rd),\qquad
 T(n_{r+2})-T(n_r)=-12\epsilon(-1)^i d.
$$

This proves three things at every fixed depth. Within each stage the step has magnitude $12d$. Its sign flips between stages. The mean is $2\epsilon(-5)^ia$ since the $r$ values sum to zero, so each new mean is $-5$ times the previous one. The shifts depend on the second coordinate of the **step**, while the means depend on the first coordinate of the **start**.

### An example and a near miss

At $h=13=1^2+3\cdot2^2$, use the [archived start](../../data/full_range.csv) $(2464,-16408)$. The ten numbers are distinct primes. Direct coefficient calculations give the following result.

| Stage | Signed counts in position order | Change | Mean |
|---|---|---:|---:|
| Original | 4,940 → 4,916 | −24 | 4,928 |
| ×5 | −24,676 → −24,652 → −24,628 → −24,604 | +24 | −24,640 |
| ×25 | 123,236 → 123,212 → 123,188 → 123,164 | −24 | 123,200 |

At the same scale, the start $(10822,9590)$ gives nine primes and one composite. The last group **would** read $541136,541112,541088,541064$ for a complete row. The observed third count is **386104**. That position holds $245635681939=6637\cdot37010047$. All nine other counts agree with the coordinate prediction.

These are illustrative examples selected with knowledge of the labels. [Code](spacing.py) evaluates the wave coefficients from the integers alone. It uses the coefficient of $q^{(n-1)/6}$ in $\prod_{j\ge1}(1-q^j)^4$ by multiplying Euler's pentagonal series and Jacobi's cubic series. It cross-checks that implementation by counting ordered quartets directly at $n=1,7,\ldots,151$. [All 20 readings and checks](spacing.txt).

## 3. When does the converse hold?

Keep the original geometric exclusions and screen out every reading $n$ with a prime divisor at most $\sqrt[3]n$. For the remaining readings assume $n\equiv1\bmod6$, which holds automatically here since the screen removes factors two and three and the readings are norms greater than seven. Since $T(n)=\sigma(n)-3N_3$,

$$
 n\ \text{is prime}\quad\Longleftrightarrow\quad T(n)\equiv2\bmod3.
$$

Indeed a prime contributes $1+n\equiv2$. A composite remaining after the screen has exactly two prime factors with multiplicity. Distinct factors $p,q$ have the same residue $1$ or $-1$ modulo three, so $(1+p)(1+q)$ is $1$ or $0$ modulo three. For $p^2$, the sum $1+p+p^2$ is $0$ or $1$. This exhausts the cases.

Consequently **all ten exact coordinate predictions agreeing** suffices to certify the ten prime readings after this screen, because each predicted signed count is two modulo three. Equivalently, one can require the stated gaps within each stage, the ratio of successive means, and one signed count congruent to two. The gaps vanish modulo three, and the group sizes two and four are invertible there, so the means carry the same residue across stages. Keep the residue anchor in this latter test.

The screening condition matters. Even the full coordinate prediction at one position can be imitated by a composite. For $45787=7\cdot31\cdot211=(-128)^2+3\cdot99^2$, the signed count is $-256=2(-128)$. This is a counterexample to the unrestricted single-position converse.

## 4. Scope of the checks

[Lean](../../lean/ToneSpacing.lean) checks the coordinate step, centered pair, sign reversal, modular arithmetic given the three divisor-sum formulas, and the concrete ten-prime witness at 13. [Axiom report](../../lean/records/spacing.txt). The witness uses native evaluation. The wave identities, interpretation of the screen, and derivation for arbitrary depth above are separate mathematical arguments.

This is a way of recognizing a pattern with exact arithmetic information. No sampling frequencies, speed improvement or proof of how often a row succeeds follow. The open quantitative question is how often the ten signed counts attain the required residues together after conditioning on the earlier tests.
