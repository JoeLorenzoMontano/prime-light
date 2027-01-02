# Four triangular waves • December 31, 2026

[Open the interactive page](../../triangles.html) · [Phase pattern and proof](PERIODIC.md) · [Geometry and proof](GEOMETRY.md) · [Lean scope](lean/README.md) · [Study plan](PLAN.md)

**[First-hit distances](first-hit/README.md)** · Ten-prime witnesses for all 10,996 eligible scales through 250,000, plus a separate test of the conjectured distribution.

**[Choosing a step first](bridge/README.md)** · Two complete fivefold stretches work for all 2,556 eligible prime scales through 50,000. [Interactive test](../../primepaths.html#scales) · [Lean verification](lean/RevisedTen.lean) · [How the geometry affects the argument](bridge/TYPICAL.md).

**What changed?** Instead of requiring zeta zeros or earlier prime indicators, we start with the frequencies $0,1,3,6,10,\ldots$ of an idealized ring with quadratic dispersion and an antiperiodic boundary. Multiplying four complex fields and taking a Fourier coefficient counts representations by four triangular numbers. [Legendre's identity](https://campus.lakeforest.edu/trevino/triangular2.pdf#page=2) identifies the count with the sum of the positive divisors of the corresponding odd integer. For 13 there are 14 combinations. For 15 there are 24.

This classical identity explains why a perfectly centered system works. Our questions concern how much arithmetic information survives when probes move or waves accumulate errors. This route does not imply a physical interpretation of the Riemann zeros, a proof of RH, a shortcut to the next prime or a computational speedup.

## January 1, 2027 · Eighteen primes

[Interactive examples](../../primepaths.html) · [Proofs and scope](paths/README.md) · [Shortest-step search](branches/four/extension/README.md) · [Longer-step examples in Lean](lean/Eighteen.lean)

Three examples achieve four fives with a longer primitive step. Long routes have an exact local count and a unique maximal centered family. The shortest-step 18-prime target remains open.

## January 1, 2027 · From one prime to a full row

[Try the inverse test](../../frequencies.html#row) · [Count candidates](frequencies/RAYS.md) · [Bound simultaneous prime hits](frequencies/BOUND.md) · [Compare spectra](frequencies/README.md)

Two scans agreed on 57 complete 5× rows with an interior prime at most a billion. A single prime reveals a candidate row via its grid coordinates. Its eligibility can be transmitted through signed grid spectra. Primality of the other dots is a separate condition.

## January 1, 2027 · All neighboring pairs

[Choose a pair](../../center.html#choice) · [Minimum search](branches/README.md) · [Isolated primes](branches/SCATTERED.md)

The 14-prime three-five example has the smallest starting prime for three complete rounds even allowing any adjacent pair. Only a seven followed by another seven can succeed away from the center.

## January 1, 2027 · Follow the middle pair

[Interactive paths](../../center.html) · [One-way switch and local tests](center/README.md) · [Bounded search](center/HUNT.md)

A fivefold expansion can follow a sevenfold expansion. A seven after any five forces two composites. We certified paths of three fives and of seven then five, and bounded the starting prime for a possible three sevens from below.

## January 1, 2027 · Growing a prime pair

[Two examples](../../expansion.html) · [The forward test](expansion/README.md) · [Bounds and the central chain](expansion/GEOMETRY.md)

We found a pair of grid neighbors that gives four primes at 5× and six at 7×, and a second pair where the central step expands twice. The forward test and fivefold replication separate these selected examples from the frequencies of complete runs.

## January 1, 2027 · Six in a line

[Interactive examples](../../occupancy.html) · [Main results](occupancy/README.md) · [Remainder proofs](occupancy/MATH.md) · [Two scales](occupancy/SCALE.md)

Six consecutive ordinary primes can share the signed count 2,071,183,138,934. Equal shortest steps give gaps increasing by 24. A separate scan through 100 trillion distinguishes a prime at the next position from the next prime in the family.

## Follow-up · Consecutive angles and short runs

[Explore the +24 rule](../../angles.html) · [Test report](angles/README.md) · [Proofs and scope](angles/GEOMETRY.md)

In the sequence of primes congruent to 1 modulo 6, consecutive angles exhibit fine restrictions shared with composite lattice points. The shortest straight steps give a conditional gap identity. A replication through 1.2 billion found four four-point runs and no forecasting advantage. [Lean](lean/LatticeShells.lean) checks the discrete geometry and the seven-point obstruction.

## Follow-up · What makes three special?

[Select a prime and its square](../../residues.html) · [The signed count](trace/README.md) · [Matched comparison](controls/README.md) · [All fixed periods](periods/UNIVERSAL.md)

The 81-mode response was nearly the same at matched primes and composites. It canceled exactly for all 54 targets in the opposite class. The [Lean proof](lean/CANCELLATION.md) covers that cancellation. A smaller signed count recovers the coefficients of a classical modular form. Its prime-square recurrence agreed on all 483 eligible squares through 12,000,001. Its geometry and its failure as a simple primality test are in the [trace report](trace/README.md).

Our updated bounds use the limiting scaled failure angle $\sqrt p\,T_M(p)$ at a prime square $p^2$, with $M$ fixed. Smaller angles correspond to more disruptive patterns.

| Period | Lower bound on the limit inferior | Proof |
|---|---:|---|
| Every fixed positive integer | 0.454603668… | [Full bound](periods/UNIVERSAL.md) and [transfer to positive modes](periods/TRANSFER.md) |
| Every period coprime to 3 | 0.5 | [Conditional eigenvalue bound](periods/README.md) |
| Power of three times one other odd prime | 0.456312482… | [Small factors](MIXED.md) and [general single prime](CAP.md) |
| Power of three times any product of primes at least 41 | 0.456312482… | [Large factors](periods/MIXED.md) |

The period-81 rule reaches the last constant, including when repeated to a multiple of 81. The transfer argument lets us apply the finite residue inequalities without imposing reflection symmetry. These are mathematical arguments with computer-assisted steps. They have not received external peer review.

## Three original experiments

### 1. How far can the probes move?

We computed all 500,000 odd inputs from 3 through 1,000,001, including 78,497 primes. All layouts have the same root mean square displacement and use the same spherical attenuation correction. At scaled displacement 3.50 we saw the following.

| Probe layout | Composites called prime | Primes missed | Wrong sums after rounding | Maximum absolute sum error |
|---|---:|---:|---:|---:|
| Together | 124 | 4,817 | 422,676 | 5,977.688 |
| Balanced | 0 | 0 | 113,323 | 42.278 |
| Two layouts, weighted 8 to 5 | 0 | 0 | 0 | 0.045893 |

The two-layout result uses two field products. At 3.70 all sums still rounded correctly. At 3.80 there were 95 incorrect rounded sums. At 3.83 there were 2,397. The same two-layout method retained all prime decisions at these settings. A single balanced layout made 153 wrong decisions at 3.83. With zero displacement all layouts were already exact in the mathematical model.

[The geometry argument](GEOMETRY.md) guarantees the two-layout **prime decisions** through displacement 3.70 in exact arithmetic. It explains how to cancel errors through degree 11 and why degree 12 cannot be matched in every direction by two such layouts. [A companion theorem](geometry384/README.md) classifies the degree-11 pairs and gives an optimal 384-point example under the two-orbit restriction. Points are symmetry copies in four coordinates, distinct from physical probes.

[Initial simulation](run.py) · [Initial data](results.csv) · [Two-layout study](design.py) · [Follow-up data](follow.csv)

### 2. Which phase errors do the most damage?

This experiment uses the **centered magnitude** with the cutoff $m+1$ and unit gains. It does not include probe displacement. At $997^2=994{,}009$, an error of 0.830° on each mode is harmless with the three- and 27-mode patterns we tested. The 81-mode pattern lowers the magnitude to 994,004.647, below the 994,010 cutoff.

* [Range certificate](RANGE.md) and [matrix method](BRACKET.md) show that every odd input from 3 through one million is safe through 0.82640° per mode. A specific vector of signs causes failure by 0.82720°. The bracket width is under 0.1% of the lower bound. This is a worst-case guarantee in the specified model.
* [Three-mode calculation](PHASE.md) explains the fourth-root scaling of the phase tolerance and a four-dimensional reflection behind the tuple counts.
* [Period-81 result](PERIODIC.md) identifies an extremal phase pattern among fixed, reflection-symmetric periods that are powers of three, in the limit along larger prime squares. The proof uses [Xiong's four-square equidistribution theorem](https://doi.org/10.3390/sym18122115) and an exact [81 by 81 matrix check](residue_certificate.py). On all 135 additional prime squares with roots between 1,000 and 2,000, the 81-mode pattern reached failure sooner than the other two. [Data](periodic.csv)

### 3. Can repeated passes correct loss?

In a [separate real-gain model](gain/README.md), repeating a fixed linear loss of up to 0.75% and combining the two observations cut 19,750 wrong decisions to zero on 461,000 odd inputs. Reversing the gain errors in the second traversal gave 31,177 mistakes. Repeatability matters. This guarantee assumes a diagonal stage with no phase errors or mode mixing. We have not proved a joint noise budget for all three experiments.

## Reproduction

Use Python 3.12, NumPy and SciPy from the repository requirements. The full companion geometry check also uses SymPy 1.14.0. Use Node for the interactive numerical checks and Lean 4.19.0 for arithmetic. From this directory run

```sh
python -B verify.py
python -B verify.py --full
node check_site.js
python -B verify_periods.py
python -B verify_periods.py --full
node check_residues.js
lean -DwarningAsError=true lean/ThreeModes.lean
lean -DwarningAsError=true lean/DivisorSignal.lean
```

The full fixed-period check runs the rational certificates, compares the archived matched groups, checks the web export, and recomputes the trace and the distribution table. The browser check tests all 148 prime and square pairs.

The original quick run checks the exact moment identities and interpolation bounds, rational matrix certificate, small ordered sums and early phase identities. The full run regenerates both million-scale sweeps in memory, compares every row with the archived results, checks the 384-point proof calculations, reproduces the gain experiment and verifies the phase inequalities and larger square tests. The numerical search for a Gram factor can vary by platform. The decisive inequalities use integers. The [Lean file](lean/DivisorSignal.lean) formalizes the divisor-sum implications only. The identity, analytic estimates and numerical algorithms remain outside Lean.

## What was actually measured?

The spectrum uses $T_0$ through $T_{999}=499{,}500$. The next triangular number exceeds the largest requested bin. A 2,097,152-point time grid exceeds the product degree 1,998,000. The implementation exploits conjugate symmetry of transforms of real modal coefficients. It multiplies complex field samples coherently before taking the inverse transform. A separate divisor sieve and a primality sieve supply the evaluation labels. At the center the largest numerical error in a requested coefficient was about $1.05\times 10^{-9}$. The web page obtains the live coefficient independently by pairing complementary sums of two modes. The large result table replays stored data.

Above the earlier wave cutoff 78,000 there are 461,001 odd inputs, including 70,836 primes. For the optional link to [the earlier 23-reading experiment](../groups/COUNTERS.md), we passed the balanced predictions at displacement 2 through the 13 integer weights on the 16 classes coprime to 60. From each block's 23 totals modulo 17 we recovered all 35 bits. The final blocks overlap to cover the tails. All 7,040 blocks matched, spanning 245,867 distinct positions. That step repackages an already decoded signal.

These are exploratory, deterministic simulations. The original displacement comparison was planned before its sweep. The two-layout method and residue-pattern models were developed after inspecting earlier results. See [the plan and amendments](PLAN.md). The tests on larger prime squares use a deliberately narrow population, and the mathematical arguments remain open to independent review.

## Relation to existing work

Both four-triangular-number counting and wave-based prime sieves predate this study. [Simple wave-optical superpositions as prime number sieves](https://arxiv.org/abs/1812.04203) is a useful comparison. The [two-orbit note](geometry384/README.md) describes related work on spherical integration. Our candidate contributions are the specific extremal and robustness arguments in this model. No claim of historical priority is made.

The next open question is whether a product of small auxiliary primes can narrow the remaining 0.4% gap. Distortions without a fixed period require a separate argument. A separate practical question is whether a measured ring can maintain the required phase and gain stability while reading complex fields.
