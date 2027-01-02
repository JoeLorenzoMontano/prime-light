# Divisor sums and the gap between factors

See [the proof status and replay instructions](PROGRESS.md) for the combined witness theorem, the ordered screening rule and the conditional probability bound. Run `JOBS=5 bash check_progress.sh` to reproduce the [full build](records/progress.txt).

## Ten prime readings through 250,000

[RevisedTen.lean](RevisedTen.lean) proves the existence of a start within 390,866 for the first 2,556 eligible prime scales. [Extension.lean](Extension.lean) gives the bound 520,184 for the next 8,440 scales through 250,000. Each result concerns a common start giving ten distinct prime readings, all above 7 and different from the scale. The first-hit distribution and the minimality of individual reported radii remain outside these statements.

From this directory, run `JOBS=4 bash check_extension.sh` with Lean and leanc 4.19.0 on Linux. This builds the batch files and both theorems in a temporary directory. The checks use native evaluation through Lean.ofReduceBool. See [archived run outputs](records/) and the [independent numerical replay](../first-hit/README.md#replay).

[DivisorSignal.lean](DivisorSignal.lean) checks what can be read from the exact sum σ(n) of the positive divisors of a natural number n ≥ 2. It defines σ by adding each divisor once from 1 through n. A prime is an integer n ≥ 2 whose only positive divisors are 1 and n.

Removing the two end terms leaves **g = σ(n) − (n + 1)**. For example, the divisors of 15 are 1, 3, 5 and 15. The two middle terms give g = 8, so g² = 64 = 4 × 15 + 4.

| Statement checked in Lean | Theorem |
| --- | --- |
| σ(n) = n + 1 iff n is prime | `sigma_prime_iff` |
| g = 0 iff n is prime | `gap_zero_iff` |
| For composite n, g² ≥ n | `gap_bound` |
| g² = n iff n is the square of a prime | `gap_eq_iff` |
| For n = ab with 2 ≤ a < b, g² ≥ 4n + (b − a)² | `separation` |
| For composite n other than prime squares, g² > 4n | `other_composites` |
| For distinct primes a < b, g(ab) = a + b | `semiprime_gap` |
| For odd composite n other than prime squares, g² ≥ 4n + 4 | `odd_bound` |
| For odd n, g² = 4n + 4 iff n is the product of twin primes | `twin_iff` |

## Why the last two statements hold

Every composite other than a prime square has an unequal factor pair 2 ≤ a < b. Even if the first factorization is n = a² with a composite, we can write a = cd with c, d ≥ 2 and then n = c × (da). Both unequal factors contribute to g, so

$$
g^2 \ge (a+b)^2 = 4n + (b-a)^2.
$$

For odd n both factors are odd, so their difference is at least two. Equality at 4n + 4 forces b = a + 2 and leaves no room in g for any extra divisor. If either factor were composite, its smaller nontrivial factor would be at most (a + 2)/2 < a. This extra divisor would make the inequality strict. Conversely, a product of twin primes has precisely those two middle divisors.

## Run the proof

From the repository root with Lean 4.19.0 on PATH, run

```sh
lean studies/triangles/lean/DivisorSignal.lean
```

The file imports only Lean's standard library. It includes exact examples for 13, 25, 15 and 21. The final `#print axioms` commands show the dependencies of the main theorems. Checking with Lean 4.19.0 returned only `propext`, `Classical.choice` and `Quot.sound` across those lists.

The formal proof starts from the divisor sum. Relating a wave coefficient to this sum requires a separate identity. The file makes no claim about numerical reconstruction, physical measurements, or the infinitude of twin primes.

See also [the separate Lean proof for the three-mode and 81-mode signs](CANCELLATION.md).

## Lattice steps

Run `lean -DwarningAsError=true studies/triangles/lean/LatticeShells.lean` from the repository root. [LatticeShells.lean](LatticeShells.lean) uses Lean 4.19 and Std. It verifies separation, residue restrictions, the six shortest displacements, the corresponding trace changes, the +24 second difference for identical shortest steps and the existence of a multiple of 7 among seven consecutive positions on such a line. The standard axiom reports list only `propext`, `Quot.sound` and `Classical.choice` across these checks. The analytic estimate and short-gap argument are in the separate [mathematical note](../angles/GEOMETRY.md).

## Six-point runs and contraction

Each new file is independent and uses Lean 4.19.0 and Std. Run the commands below from this folder.

```sh
lean -DwarningAsError=true Occupancy.lean
lean -DwarningAsError=true Witness.lean
lean -DwarningAsError=true Scale.lean
```

* [Occupancy.lean](Occupancy.lean) checks local divisibility at 5, 7 and 11, the gap relations, and the complete counts of surviving residues up to seven positions at 7. In particular six survive exactly when $s=0$ and $g=6$ modulo 7.
* [Witness.lean](Witness.lean) uses the forced congruences and the quadratic position equations to verify the mirror pattern modulo 42, the multiples of 49 on each side, and the minimum straight span of 420. It checks the arithmetic of both explicit examples.
* [Scale.lean](Scale.lean) checks coordinate contraction from the two projections and the eight-position residue table modulo 13.

These files cover the stated integer arithmetic. The [Lucas certificate](../occupancy/verify_six.py) independently proves primality and excludes all other primes in the 421-integer interval. [witness.py](../occupancy/witness.py) checks the finite case for turns. [scale.py](../occupancy/scale.py) checks the two-scale example. The [mathematical note](../occupancy/MATH.md) distinguishes these results from conjectural counts.

## Forward expansion

Use Lean 4.19.0 with Std. Run each file independently with the warnings-as-errors option as in the [study commands](../expansion/README.md).

* [ScaleLimit.lean](ScaleLimit.lean) checks the divisor obstruction at every integer scale above one except 5 and 7. The proof uses the first interior position at small scales and seven successive positions at larger scales.
* [Expansion.lean](Expansion.lean) verifies the sevenfold formula, reversal, the exact endpoint criterion modulo 13 and the counting distinction between endpoint and parameter residues.
* [Joint.lean](Joint.lean) verifies the common signed sum, the joint tests at 7, 13 and 19 and the twelve example numerators.

The [twelve-prime trial division](../expansion/verify_joint.py) and [fourteen-prime certificate](../expansion/verify_central.py) are standard Python checks. The [central stopping argument and finite branching analysis](../expansion/GEOMETRY.md) are separate from the formalizations.

## Centered paths

[Center.lean](Center.lean) uses Std with Lean 4.19. Run `lean -DwarningAsError=true Center.lean` here.

* `compose` and `middle_gap` check the scaled formulas for the middle positions.
* `after5_norms` gives divisibility by 25 at both outer positions of a sevenfold stretch once both parameters are divisible by 5.
* `projection`, `force13`, `force31` and `force37` give necessary congruences when all tested numerators avoid the respective prime through 3, 8 and 9 sevenfold rounds. The Lean projections are twice the projections in the [study](../center/README.md).
* `mirrored13` checks a congruence for sums of opposite positions. `stop` checks the return divisibility implication under the stated modular hypothesis.

These proofs cover the integer identities and modular steps. The Fermat argument, local construction for arbitrary depth, explicit primality certificates and exhaustive finite search have separate justifications in the study.

## Arbitrary neighboring pairs and repeated fives

* [Five.lean](Five.lean) proves the initial restriction modulo 7, the exact projection and gap tests modulo 19, the divisibility by 133 at six rounds and the factor 19 in the record pair’s fourth row, under the displayed residue hypotheses.
* [Choice.lean](Choice.lean) proves the parameter updates for a chosen edge. Its middle-pair test assumes the previous scale was 5 or 7, with the first restriction above when it was 5. The theorem on a following 7 proves a multiple of 25 for every choice after a 5.

Both files compile independently with Lean 4.19 and Std. Run `lean -DwarningAsError=true Five.lean` and `lean -DwarningAsError=true Choice.lean` here. The [minimum computation and prime certificates](../branches/README.md) are separate.

## Which stretch can contain a given dot?

[Channel.lean](Channel.lean) checks both directions of the 5 and 7 eligibility rules and uniqueness in the three chosen directions, interior residues, the screens at the opposite scale and the forced divisibility after a five. The CRT step checks the four residues modulo 210 under the stated local hypotheses. Run `lean -DwarningAsError=true Channel.lean` with Lean 4.19.0. The [spectral identities](../frequencies/PROOF.md), [density proof](../frequencies/RAYS.md) and [upper bound](../frequencies/BOUND.md) are ordinary mathematical arguments outside the scope of this Lean file.

## Two 18-prime examples with longer steps

[Eighteen.lean](Eighteen.lean) uses the ordinary definition of primality by divisors and proves that the bounded trial-division check suffices. It verifies 18 distinct prime values for each of two examples and one prime ratio of squared lengths. The finite checks use Lean's trusted native evaluator. The mathematical deductions in the [study](../paths/README.md) and shortest-edge search are outside its scope. Run `lean -DwarningAsError=true Eighteen.lean` with Lean 4.19.0.

## Choosing the scale first

[Scales.lean](Scales.lean) verifies a six-prime run within coordinate limit 1,036 at each eligible prime multiplier in the range 13 through 10,000. It also verifies 23 distinct multipliers with ten primes through 3,360. [AllTen.lean](AllTen.lean) retains the original witnesses for ten primes within radius 591,745. This earlier bound remains valid. The multiplier is excluded from the readings. Each file proves an existence theorem with all values distinct within the run. The [first-success search](../bridge/MINIMUM.md) and asymptotic arguments are separate.

With Lean and leanc 4.19.0 on Linux, use the following commands in this folder. The second check builds a shared library from [Fast.lean](Fast.lean) for the proved machine-integer trial loop. The finite computations trust Lean's native evaluation and the compiler. Both every_scale declarations printed only propext, Quot.sound and Lean.ofReduceBool as dependencies.

~~~sh
mkdir -p /tmp/prime-light-lean
lean -DwarningAsError=true -o /tmp/prime-light-lean/Eighteen.olean Eighteen.lean
LEAN_PATH=/tmp/prime-light-lean lean -DwarningAsError=true Scales.lean
sh check_ten.sh
~~~

[RevisedTen.lean](RevisedTen.lean) verifies `PrimeLight.Revised.corrected_bound` for all 2,556 eligible primes through 50,000 with radius 390,866. It combines the separate scale-7 example with the [610 revised rows](../bridge/fives/revised/base.txt) and [1,945 additional rows](../bridge/fives/revised/fresh.txt). Run `sh check_recovery.sh` with Lean 4.19.0. The theorem uses `native_decide` and reports `propext`, `Lean.ofReduceBool` and `Quot.sound`. It proves existence. The [minimum search](../bridge/MINIMUM.md) separately checks smaller boxes.

## The smallest eligible prime and the general obstruction

At $h=7$ the original filter on midpoints would discard all successes. The separate witness in [AllTen.lean](AllTen.lean) gives ten distinct primes above 7. The theorem `every_prime_scale` combines it with the 610 earlier witnesses and covers all primes $h\le10000$ with $h\equiv1\pmod6$. Run the same `sh check_ten.sh` as above. The computational checks use native evaluation.

[SevenFilter.lean](SevenFilter.lean) gives the exact test for avoiding divisibility by 7 after one or more centered fivefold stretches. For prime scales other than 7 both midpoint coordinates must be multiples of 7. For $(c,d)=(2,1)$ at scale 7, the test is $7\nmid b$ and $a\equiv-2b\pmod 7$. Run `lean -DwarningAsError=true SevenFilter.lean`.

[Obstruction.lean](Obstruction.lean) proves that $h=N(H)>1$ dividing any coefficient $m$ forces $h$ to divide the corresponding reading. A prime reading distinct from $h$ is then impossible. Run `lean -DwarningAsError=true Obstruction.lean`. The general proof and its specialization to 7 use only `propext` and `Quot.sound`. This part uses no native evaluation.

## From three moment estimates to a bound on exceptions

[OrderedMoments.lean](OrderedMoments.lean) proves the finite inequality in [Section 6 of the general argument](../bridge/TYPICAL.md#6-few-steps-can-have-an-atypical-count). For nonnegative weights and a target $m\ge0$, assume the total weight is at most $A+e_0$, the weighted sum of scores is at least $Am-e_1$, and the weighted sum of squared scores is at most $Am^2+e_2$. If $E$ entries have weight at least $q>0$ and absolute deviation at least $d>0$, then

$$
qd^2 E \le e_2 + 2m e_1 + m^2 e_0.
$$

In the paper, use $A=C_0 W$, $m=\mu$, weight $\Lambda_K(H)$ and score $F(H)$. The Lean theorem assumes the explicit arithmetic properties in `Laws`, which hold over the reals. The file includes an integer instance as an example. The real instance, the number field estimates and the asymptotic conclusion remain outside this formalization.

Run `lean -DwarningAsError=true OrderedMoments.lean` with Lean 4.19.0. The axiom check lists only `propext` and `Quot.sound`.

## Three stretches on the recovered scale ranges

[Third.lean](Third.lean) uses the same exact arithmetic checks on [21 examples](../bridge/fives/third.txt) at 21 distinct prime scales, including 16 above 10,000. The proof checks the bounds, distinctness and primality of the 14 readings at each start. It uses native evaluation. Run `sh check_recovery.sh` from this directory on Linux with Lean 4.19.0. See the [counting experiment](../bridge/fives/RESEARCH.md) for the separate question of completeness.
