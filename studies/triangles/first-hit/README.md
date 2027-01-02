# How far to the first prime pattern?

Each point of a two-dimensional grid produces a list of numbers. Enlarge the box until all numbers at one point are distinct primes. Across many prime scales, how far do we usually have to look?

**The prediction remains open.** The finite existence theorem below passed Lean. The proposed distribution and the analytic drafts have no such proof. This is AI-assisted exploratory research, with no claim of novelty or independent peer review.

## Can we avoid selecting the last row?

A [fixed-cutoff test](pooled/README.md) used 512 new prime scales and radius 336,000. Lean checked at least 980 genuine rows on 432 scales and 1,970 ordered pairs. The planned two-moment test certified at least 286 scales, giving a 49.15% lower confidence bound for the finite shell. It fell short of a majority.

The [signed count](pooled/MOMENTS.md) subtracts the number of flagged readings from the number of surviving rows. One quadratic average above 6 would suffice for median order at the stated normalization. A proof draft bounds the error in both factorial moments as the screen approaches the square root. The main arithmetic estimate remains open. [Sharp thresholds in the comparison model](pooled/FRONTIER.md) show exactly when two or three flag positions can force a majority at some fixed radius coefficient.

## What happens to the last candidate?

At radius 265,000, a [new test](levels/README.md) found 2,571 ten-prime rows across 1,458 of 2,048 prime scales in $(2^{42},2^{44}]$. Lean checked the witness lower bounds. The precommitted one-reading audit gave a 47.04% lower confidence bound and failed to certify a majority. A [post-search three-position correction](levels/THREE.md) recovers a sample lower bound of 1,441 covered scales using the full labels.

The [crossing argument](notes/levels.md) follows the last few rows and treats shared readings explicitly. A [last-interval estimate](levels/TERMINAL.md) gives concrete sufficient targets for the genuine median. The large-shell lower bound is open. A separate [sieve draft](levels/CAPS.md) allows at most two readings with ten factors, at most nine factors in the remaining readings, and at most 84 across the row.

## How much genuine survival can we certify?

A [new precommitted test](survival/README.md) found 2,030 hits on 1,290 of 2,048 prime scales at radius 190,000. Lean checked lower bounds on hits, ordered pairs and coverage. Under uniform sampling without replacement the simultaneous 99% lower bounds for the finite shell were 0.859 hits per scale and 59.39% coverage. The [survival inequalities](survival/HAZARDS.md) isolate a missing estimate for the limiting genuine mean. The [two-gap argument](notes/gap_pairs.md) uses the triangular geometry to bound simultaneous very late failures.

A [separate proof draft](survival/FACTORS.md) reaches median order $(\log h)^5$ with a genuine prime scale and **at most ten prime factors per reading**, subject to a small-factor cutoff and squarefreeness. It permits composite readings. The original ten-prime law remains conjectural.

## What Lean checked

For every prime $h\equiv1\pmod 6$ through 250,000, at least one point within radius 520,184 produces ten primes. The [10,996 witnesses](../data/full_range.csv) can be checked without trusting the search that found them.

| Range | Eligible primes | Upper bound | Lean theorem | Recorded run |
|---|---:|---:|---|---|
| Through 50,000 | 2,556 | 390,866 | [corrected_bound](../lean/RevisedTen.lean) | [Output](../lean/records/prior_lean.txt) |
| Above 50,000 through 250,000 | 8,440 | 520,184 | [extended_bound](../lean/Extension.lean) | [Output](../lean/records/extension.txt) |

The two checks use Lean 4.19.0 with native evaluation. The CSV records the search's first radius. Lean verifies existence inside a box, leaving the exclusion of smaller boxes to the search. The [earlier screening error](../bridge/fives/FILTER.md) missed valid starts. Its correction reduced 1,235 radii through 50,000. [Reproduce the checks](#replay).

The [combined theorem](../lean/Through250k.lean) now covers the entire range in one statement. Lean also checks an [error bound for the original ten-reading search](../lean/Original.lean) and a [conditional estimate of the empty fraction](../lean/Empty.lean). See [what is proved and how to rerun it](../lean/PROGRESS.md).

## How often did genuine hits occur together?

A [test fixed before searching](genuine/README.md) found 4,715 hits across 2,048 new prime scales, versus 4,573 expected from the finite model. There were 10,922 ordered pairs versus 10,257 expected. Nearly all the pair excess was accounted for by the extra hits in the planned decomposition. The joint test gave $p=0.07465$. [Lean verified lower bounds](../lean/GenuineReport.lean) on all three totals, including 1,839 scales with a hit. A separate prediction transferred failure rates from another group of scales and estimated 10.48% empty against 10.21% observed.

The [mean and pair calculation](notes/hazards.md) asks how often a single reading fails when we sample one surviving row or a pair of survivors. A [draft proof](notes/early.md) estimates the first screening intervals. Later intervals with all earlier tests enforced are open. A [bound for early ranks](notes/prefix.md) uses the [single-prime comparison](notes/projections.md) to control how soon one or two genuine hits can occur. These arguments give no positive limiting frequency of ten-prime hits.

## Do the original waves identify genuine hits?

The [signed triangular counts](tones/spacing.md) form arithmetic progressions on each successful stage, with step magnitude $12d$ and alternating direction. On a separate sample of 2,048 prime scales the [fixed Riemann score](tones/README.md) won 893 of 1,769 comparisons, consistent with chance. Previously measured failure rates predicted 4,644 hits from the new screened totals. The search found 4,629. [Lean checked](tones/lean.txt) the witness lower bounds and the coordinate algebra. A [draft estimate](notes/logmass.md) gives partial information about large prime factors simultaneously in all ten readings.

## Can another grid count remove the errors?

The [combined test](coordination/README.md) caught a composite that passed the earlier signed-count test even at coprime coordinates. It agreed with the direct search on all 57 hits across the 10,996 archived scales when capped at radius 512. A [mathematical argument](coordination/proof.md) shows why odd parity alone should recover every prime label in the conjectured box outside a vanishing fraction of scales. This leaves a precise correlation question for the grid counts. The [finite Lean check](../lean/ParityFinite.lean) covers grid norms through 10,000.

## Does the conditional placement deficit replicate?

A [precommitted holdout](placement/README.md) on 1,024 new prime scales found 1,058 complete rows covering 660 scales. Conditional uniform placement predicted 657.52 covered scales and 1,104.98 ordered pairs; we observed 1,104 pairs. The planned lower-tail probability was 0.61415. The prior deficit did not repeat. An [integer two-moment inequality](placement/MOMENTS.md) gives a sharp finite lower bound on coverage and clarifies the conditional route to the median order. The required genuine mean lower bound is still open.

## Can we forecast survival without training data?

A [test fixed before searching](forecast/README.md) on 3,072 larger prime scales predicted 1,898.90 covered scales and found 1,899. There were 3,064 complete rows against 2,972 predicted. The [coverage breakdown](forecast/decomp.md) shows how the extra hits and their concentration on fewer scales offset each other. The planned first-failure test gave $p=0.050785$.

The [new early estimate](notes/first_rates.md) supplies predicted rates at individual positions through shrinking exponents. A [waiting law for losses](notes/loss_clock.md) considers the next elimination. A [late estimate](notes/late_rates.md) requires a freely varying single reading. For the genuine search, [a signed identity](notes/calibration.md) separates the mean and the effect of dependence on coverage. The full late calibration remains open.

## Can we follow the rows that survive each round?

The [forecast fixed before a new search](successive/README.md) used rates from the previous 4,096 scales and the number of four-prime rows on each of 2,048 new scales. It predicted 59.21% coverage and found 57.91%. [Lean checked](successive/lean.txt) 1,790 complete rows on 1,186 scales and a separate finite error bound.

A [draft for fine intervals](notes/fine.md) bounds how far the separate position rates measured on each surviving list can take us in reconstructing the final count. [Section 6](notes/fine.md#6-a-product-for-the-original-search-starting-without-prime-labels) reduces the ten-position problem to the distribution of a product of these measured rates. Predicting that distribution is open. [Wide intervals](notes/successive.md) admit a different estimate on average over the next test, even after [some data-dependent choices](notes/histories.md). For [early cutoffs](notes/paths.md) there is also a uniform comparison with three specified primes out of ten or four out of 22.

## With four primes in place, what happens to the other six?

A [new draft](notes/windows.md) keeps four to nine prime readings fixed and tests the remaining positions for factors in disjoint ranges. It bounds the average squared error over the choice of range on a theoretical count scale. This allows exceptional ranges and leaves open both the number of starting rows and what happens when we require all the tests in order.

In a [replay of the 4,096-scale search](windows/README.md), 86,808 rows had four chosen readings prime. All six others were prime in 3,685 rows, compared with 3,714.48 expected by shuffling the six positions within each scale. This comparison is exploratory. [Lean checked a finite inequality](../lean/WindowGram.lean) used in the method.

## Do the two halves succeed on the same row?

A [fresh search and planned test](halves/README.md) found 3,685 hits on 2,407 of 4,096 larger prime scales. Keeping five positions together on each side and randomly matching the two sides predicted 2,439 covered scales. The difference was −0.77 percentage points, with $p=0.2965$. [Two nine-prime rows](halves/example.svg) illustrate how opposite sides can succeed at different starts. Lean checked both examples and the new witness lower bounds.

The [joint proof draft](notes/joint.md) compares two screens while requiring two or three genuine primes on the same row. A [swap formula](notes/halfswap.md) and its [extension to four blocks](notes/blocks.md) separate the alignment discrepancy from the sizes of smaller groups. The argument preserves an unknown discrepancy when the screen changes. Controlling its limiting value remains open. A [lower bound](notes/trace_limit.md) shows why simply extending the same trace estimate to four genuine positions fails. A [calibrated comparison using composites](notes/band_marks.md) explains one limitation of matching the predicted probability curve.

## How often do the ten prime positions line up?

A [test on 4,096 new prime scales](columns/README.md) found 3,352 hits on 2,285 scales at radius 120,000. Shuffling each position independently within each scale while preserving its own prime count predicted 2,320 covered scales. The planned comparison gave $p=0.268$. The leading formula alone predicted 3,651 covered scales and is inaccurate here. Lean checked lower bounds on the observed hits and coverage.

A [draft proof](notes/cycles.md) compares the normalized count at each prime position under two different divisor screens, including its [fluctuations](notes/cycles.md#6-transferring-fluctuations). The [coverage argument](notes/columns.md) separates the unknown column sizes from the unknown frequency of ten successes in one row. A [two-prime lower bound](notes/pair.md) works when the step itself may be composite. A [second grid check](notes/trace_six.md) removes the square errors and gives a bound on joint errors from higher powers. The first possible extra exponent is seven.

An [alternative criterion](notes/singletons.md) would give the entire limiting count distribution from two bounded statistics involving exactly one randomly retained hit. Both required estimates are open.

## What would close the gap?

A proof needs to control **how often** a box contains a genuine hit as the scale increases. One [finite error bound](notes/empty.md) uses an upper bound on the number of pairs of hits and lower bounds on the number of hits contributed by searches above each count threshold. The first threshold already requires a lower bound on the average number of hits. These arithmetic estimates remain open.

A [second route](notes/flow.md) follows one reading through short intervals of possible divisors. It would suffice to control its chance of failing when a random selection isolates its row. The draft shows how errors accumulate across intervals and leaves the needed conditional rates open. In a [retrospective comparison](notes/flow.md#7-replaying-the-ten-reading-search-and-transferring-rates-between-bands), using measured rates from one band to estimate the empty fraction in the other gave absolute errors of 0.160 and 0.072 percentage points. Each calculation still requires the target band’s initial counts.

The [inspection replay](endpoint/README.md#5-checking-additional-rows) measures how extra row checks affect the first radius. Analytic drafts bound the error [at individual radii and for several inspections](notes/local.md) and give [two randomized estimates](notes/ordered.md). These comparisons still depend on knowing which rows survive a substantial divisor screen.

## Definition and conjecture

Write $h=c^2+3d^2$ with positive integers $c,d$. At integer coordinates $a>0,b$ measure radius by $\max(a,|b|)$. Compute

$$
(ma-3rd)^2+3(mb+rc)^2.
$$

Start with $(m,r)=(1,\pm1)$. For each level $i=1,\ldots,q$ add the four positions $(5^i,\pm1),(5^i,\pm3)$. A hit requires $k=4q+2$ distinct primes greater than seven, all different from $h$. Let $R_*$ denote the smallest radius of a hit, allowing infinity.

For a uniform eligible prime scale in $(S^2,4S^2]$ as $S$ grows, the conjecture for each fixed depth is

$$
\Pr\{R_*>t(\log h)^{k/2}\}\longrightarrow \exp(-2C_k t^2),\qquad t\ge0.
$$

The [precise statement](notes/result.md) defines the local factor $C_k$. Natural logarithms are used. The exponent $k/2$ comes from balancing about $2R^2$ opportunities against a conjectural density $C_k/(\log h)^k$. A Poisson approximation needs separate justification because some positions overlap. See [the overlap study](notes/orbits.md) and [a conditional moment argument](prior/RADIUS.md).

## How many candidates come before the first hit?

A [new proof draft](notes/clock.md) orders the starts left after an early divisor test. At the conjectured radius, the length of this list tracks the search area with fluctuations on the scale of the square root of its expected length. This reduces the first-radius conjecture to one open estimate on the rank of the first genuine hit. Section 6 uses a [bound for nearly equal prime factors](notes/gap.md) to state an equivalent target with divisor cutoffs strictly below the square root. [Section 7](notes/clock.md#7-a-comparison-that-preserves-the-actual-number-of-genuine-hits) derives the predicted waiting law after uniformly shuffling a much larger list with its actual number of genuine hits. Matching this probability in distance order remains open.

A [second draft](notes/thinning.md) derives a geometric waiting law in a smaller box between two restricted divisor cutoffs. Continuing that argument to genuine primes would exceed the range of its estimates. The [finite checks](checks/check_clock.txt) verify local averages, a truncation bound and the rank identities.

On [2,048 fresh scales](rank/README.md) the search found 4,740 genuine hits on 1,837 scales. A test fixed in advance found a small excess of early hits relative to a simple conversion model. By rank 231 we saw 1,452 covered scales against 1,429 predicted. Conditioning on the hit total in each list brought the prediction to 1,449. The order alone showed little discrepancy at that rank. A [retrospective scan](rank/prefix.md) found a 2.41 percentage point discrepancy near the first third of the list across all 4,096 searches. At the individual leading median radii only 572 scales had a hit, close to the finite forecast of 567 and far from the limiting target of 1,024.

**The early excess did not replicate.** A [test fixed in advance](third/README.md) on 3,072 new scales at exactly 34% of each list gave 1,632 searches with an early hit, against 1,622.43 expected conditional on the hit totals. The excess was 0.31 percentage points, with a one-sided probability of 0.352. The earlier exploratory excess at this exact fraction had been 2.35 points. The [animation](third/animate.py) follows one of the 6,821 new hits and explains the pooled comparison.

The [full integer-radius comparison](curves/README.md) used these same 3,072 searches. At the largest shortfall, the size-adjusted model predicted 2,631.58 successful searches and we found 2,587. The gap of 1.45 percentage points was within the simulated 95% band for the whole curve. This was an exploratory comparison with the finite forecast.

## What happens just before the final prime check?

The [two-mark draft](notes/two-marks.md) bounds the probability of two different composite readings surviving a strict divisor screen. If the cutoff exponent is $\epsilon$ below one half, the bound is quadratic in $\epsilon$ after taking the large-shell limit. A [one-row correction](endpoint/README.md) consequently gives the true first radius except for an error probability of that order. The calculation keeps the original grid. It still needs a very strict screen and gives no distribution for the survivors themselves.

On [1,024 further scales](endpoint/fresh/README.md) the first two candidates both failed in 28 of 760 searches with at least two candidates at exponent 0.495. The [fixed comparison](endpoint/fresh/PLAN.md) predicted 24.53. The first candidate's radius alone was wrong in 171 searches. The correction reduced this to 28. At exponent 0.499 the corresponding numbers were 30 and two, a descriptive comparison.

## Can whole neighborhoods lack even a single prime?

A [draft for the original grid](notes/patches.md) studies squares where every reading is composite. It gives a positive lower probability of a blank square at the origin at any fixed multiple of $\sqrt{\log S^2}$. In a much larger search, it gives a positive fraction of blank squares with probability tending to one. The fraction can depend on the chosen multiple. The [weight calculation](notes/holes.md) explains why the same method cannot rule out a full ten-prime hit at the proposed median radius. [Checks and a selected example](checks/check_patches.txt).

## Two versions with genuine prime readings

Both drafts use [Kai’s theorem on simultaneous prime values](https://arxiv.org/pdf/2306.16983v5#page=54). The extra averaging makes a difference.

* [Multiplying the entire grid](notes/scaled.md) by one independent point of prime norm gives the predicted first-hit law in grid steps and independent Poisson limits across finitely many fixed depths. The grid keeps its shape in the complex plane, while its physical spacing grows. [Arithmetic checks](checks/check_scaled.txt) include a ten-prime hit on a sublattice of index 31.
* [Swapping whole bands](notes/bands.md) moves large neighborhoods together using a single random vector. All genuine hits in the large box remain present. The draft obtains the first-hit law in the rearranged order. [Finite checks](checks/check_bands.txt) test the swaps and local calculations.

Two extensions of the band argument consider [smaller displacements](notes/squeeze.md) and [swapping only a bounded expected number of pairs](notes/sparse.md). In the latter experiment the set of points passing an early screen stays exactly the same. The choice of pairs uses the actual step. The last section gives a signed comparison with the original first-hit probability and identifies the missing cancellation. [Small permutation tests](checks/check_sparse.txt).

A [single-reading comparison](notes/last.md) keeps nine original primes and replaces only the last reading in each eligible row, using one shared random vector. Its conditional Poisson mean still depends on the unknown supply of those rows. Sections 5 and 6 give sufficient one-sided estimates for the unchanged search. Those estimates remain open. [Finite checks](checks/check_last.txt).

These drafts require an extra variable for the genuine-prime limit. All await independent mathematical review.

## First sample of 3,008 scales

For ten primes each forecast picks its own radius targeting 50% coverage in each band. All cutoffs are rounded down. [Design](sample/design.md) · [Forecasts](sample/predictions.csv) · [Observed medians](sample/results.csv) · [First hits](sample/first.txt) · [Verification scope](sample/verification/README.md).

| Forecast | j = 10 | j = 16 | j = 22 | j = 28 | Total hits | Coverage |
|---|---:|---:|---:|---:|---:|---:|
| Leading power of log | 33 | 191 | 206 | 106 | 536 | 17.82% |
| Logarithms at central sizes | 58 | 344 | 320 | 159 | 881 | 29.29% |
| Integrated over the actual box | 514 | 512 | 320 | 159 | 1,505 | 50.03% |
| Scales | 1,024 | 1,024 | 640 | 320 | 3,008 | |

Here $S=2^j$. The [adjustment](model.md) accounts for how the sizes of the tested numbers change across the search area. At the same integer cutoffs, doubling the quadrature resolution changes the expected total from 1,503.99 to 1,507.56. The close agreement across all four bands is more informative than a one-hit difference from half. The pure limiting formula substantially underpredicts the distances at these sizes. None of the median comparisons establishes the limiting curve.

## Replication

We committed the [plan and forecasts](https://github.com/JoeLorenzoMontano/prime-light/commit/1b90c7940c387050b6d9d6ed2ff30fb698321413) before searching **2,304 new scales**. The integrated forecast expected 1,151.99 ten-prime hits at the median cutoffs. We observed **1,136 (49.31%)**, within one reference standard deviation. The leading and central formulas reached 472 and 795 at their own cutoffs. Doubling the integrated median left 307 scales without a hit, compared with about 285 expected by the finite model. The limiting curve alone would suggest 144.

The continuous model consistently underestimated two-prime coverage in small boxes. A [follow-up on 4,096 separate scales](validation/README.md#small-grids) found that counting the points allowed by parity and divisibility by three reduced mean absolute error by 67.9%. This improvement concerns two primes only.

[Results, limitations and replay instructions](validation/README.md) · [Original plan](validation/PLAN.md) · [Ten-prime chart](validation/coverage.svg) · [Run the interactive chart](../../../README.md#explore-in-a-browser)

## Tests on 8,192 more scales

The [first stage and follow-up](density/README.md) compare the number of successful starts and the number of scales they cover. At the size-adjusted median, 1,009 of 2,048 scales had a hit (49.27%). The leading formula reached 425 (20.75%). At twice the adjusted median the total number of starts fell 3.15% below forecast, triggering the planned check. The shortfall on 6,144 additional scales was 1.19%. That test could not distinguish the original rate from a fixed 3% deficit.

![Successful starts compared with the forecast in three samples](density/rate.svg)

## Does the origin behave differently?

In a [paired study of 4,480 new scales](paired/README.md), the origin box won 1,150 of 2,229 comparisons where just one box had a hit. The finite model expected 1,142.70. Across the larger boxes we found 12,243 starts versus 12,059.20 predicted. A fixed 3% reduction missed by five reference deviations. The earlier [deficit of additional starts](density/calibration.md) did not repeat.

The graph below uses the individual leading radius $\lfloor b_{10}(\log h)^5\rfloor$ across all 17,984 scales in the five sets of samples. This retrospective cutoff differs from the band-level medians above. At that radius the new sample covered 32.39% of scales, still far below the limiting target of 50%.

![Observed and finite-model coverage at the scale-specific leading median](paired/coverage.svg)

## Does isolation predict primality?

On [1,024 further scales](isolation/README.md), the forecast gave 916.48 covered scales and 2,323.31 successful starts. We found **918 covered scales and 2,391 starts**. After rejecting small divisors through 997, 2,387 of those hits were the only remaining point at their norm. But 15,810,404 candidates were alone at their norm, about 6,624 for each isolated genuine hit.

A follow-up checked divisors of each reading $n$ through $n^{0.4999}$. It found exactly the same 918 covered scales as the full prime test and still put three first hits too early. [All nine false starts and their factors](isolation/late_check.txt) are available for inspection.

![Two ways the first radius can be wrong as the test approaches primality](isolation/errors.svg)

## What can one reading or one pair establish?

The [one-reading audit](probe/README.md) used another 1,024 scales. Before opening the full results, we obtained a 99% lower confidence bound of 470 genuine first candidates after a strong screen. Full verification found 656. Over the entire search we found **2,216 genuine starts covering 919 scales**, against 2,280 and 912 forecast. The confidence bound applies only to the random probes on this sample.

After opening the data we asked which summaries would have sufficed to recover the genuine counts. At exponent 0.49, keeping failure counts by position and by pair of positions resolved every scale in this sample and the previous one. At exponent 0.47, dividing the boxes into 16 equal-area bands resolved every band count in both samples. The [reconstruction draft](notes/position-pairs.md) bounds the chance of ambiguity, leaving the distribution of these summaries as the open question.

![Unresolved counts by number of distance bands](probe/bands.svg)

## Why counting successes can mislead

A box can contain two ten-prime starts that share six of their readings. At scale 75,211 the starts $(448,0)$ and $(2240,0)$ do just that. The combined fourteen primes appear below.

![Adjacent ten-prime starts at scale 75,211.](notes/overlap.svg)

The [overlap argument in §7](notes/correction.md#7-what-survives-for-genuine-primes) shows that through scale 250,000, a fourteen-prime start at $Z$ is equivalent to ten-prime successes at both $Z$ and $5Z$. The only possible way for two such successes to share an extra prime requires $h\ge259{,}309$. The [checker](checks/check_correction.py) verifies all 64 sign and position cases and all 74 recorded fourteen-prime examples.

**The extra coincidence really happens.** We found [two certified examples](notes/exceptions.md) at much larger scales. Both pairs share seven primes, so they have only thirteen distinct primes between them. At each scale we also certified a ten-prime hit closer to the origin. Neither exceptional pair gives the first hit. The argument about how rarely this happens is a draft separate from the integer certificates and the finite Lean proofs.

The broader [empty-box calculation](notes/correction.md) treats a weaker test that rejects numbers with small prime factors. It separates the effect of overlaps from the effect of rounding a box to the integer grid. The remaining obstacle for genuine primes is estimating simultaneous successes at starts with disjoint positions.

## What is missing for the ten-prime law?

The [divisor calculation](notes/divisors.md) isolates a signed average that measures how a single divisibility test depends on the other tests in the box. At the conjectured limiting median, treating the tests for larger primes as independent would leave about 11% of boxes empty. The law predicts 50%. The missing estimate must account for about 39 percentage points. These are theoretical targets. The [arithmetic checks](checks/check_transfer.txt) verify the identities in a small model.

[Why nine readings can miss the tenth](notes/nine.md) gives an example using artificial weights on prime values. It preserves averages involving up to nine distinct readings to high accuracy while giving every complete ten-prime pattern weight zero. This illustrates why a proof based only on those averages would be insufficient. The actual prime law remains open.

## Progress on positive coverage

A [translated-box argument](notes/shifted.md) gives a draft proof of positive coverage with genuine primes at the predicted radius for almost every placement drawn from a much wider region. This extra averaging leaves the original location unresolved.

The [prime and semiprime tests](notes/parity.md) keep the original location and isolate sufficient lower estimates. We checked them on a restricted finite sample. A [separate integer argument](notes/recovery.md) recovered the exact count for each of 1,152 scales from per-scale summaries up to order seven at the stricter cutoff. Estimating those summaries for large scales remains open.

A [fixed-start analysis](notes/origin.md) extends the draft result to smaller regions of placements and estimates the local factors even at the origin. Two new arguments keep the original box. The [radial calculation](notes/radial.md) counts positive changes of a divisor sum. The [equal-norm calculation](notes/norm.md) isolates genuine starts within groups using a much smaller initial divisor cutoff. Both leave the distribution of the later divisor tests open.

The [isolation profile](notes/transition.md) gives a draft proof of a transition in the fraction of candidates alone at their norm. For a cutoff $y=\exp((\log R)^\alpha)$, the proposed dividing exponent is $(\log 2)/k$ at fixed depth with $k$ readings. A [counterexample to uniformity](notes/transition.md#6-why-averaging-over-the-prime-step-matters) explains the averaging over prime scales. No positive prime density follows from this result.

The [endpoint bound](notes/endpoint.md) shows what would suffice for positive coverage in the original box. For each small fixed $\epsilon>0$, count starts whose readings $n$ have no divisor through $n^{1/2-\epsilon}$ other than one. A lower limiting mean of at least $c_t\sqrt{\epsilon}$ along a sequence of exponents approaching one half would suffice. Establishing that lower bound remains open. The [incidence argument](notes/incidence.md) gives an equivalent target using disjoint sets of prime labels.

The [thin-annulus calculation](notes/annulus.md) reduces the error in the cutoff bound from $1/L$ to $S^{-1/2+\eta}$. A [one-position argument](notes/first-probe.md) would give positive coverage at a fixed screen if a positive fraction of scales retained a start and the first survivor's probability of a composite at a random position stayed strictly below 10%. Both estimates over growing scales remain open.

The [partial moment calculation](notes/frontier.md) locates the exact cutoffs in the independent comparison model. The [marked construction](notes/marked.md) explains how agreement on an entire interval of weaker tests can still miss the true count. The [small-box norm calculation](notes/cubes.md) identifies a separate obstruction. Extending the power-sized Gowers estimate directly to the conjectured radius fails because of repeated vertices.

## Mathematical drafts

1. [Large-box argument](notes/result.md) and [local uniformity](notes/uniform.md). The proposed bound for almost all eligible scales is $h^{3/8+\epsilon}$ for every fixed positive $\epsilon$. Even if valid, this still greatly exceeds the conjectured radius. The new two-dimensional uniformity step especially needs scrutiny.
2. [Dilations](notes/coeff.md), [higher degrees](notes/peel.md), [high frequencies](notes/high.md), [Möbius](notes/mobius.md), [zero density](notes/density.md) and [low frequencies](notes/twists.md) supply Parts III–VIII.
3. [Almost primes](notes/switch.md) works at the desired order of radius with a weaker test. All ten readings may be composite. [Growing depth](notes/depth.md) bounds certain chains of overlapping tests.
4. [A uniform bound for the 23-factor test](notes/void.md) gives a proposed two-sided approximation across radii for the weaker test in [BOUNDED_FACTORS](prior/BOUNDED_FACTORS.md). The numerical inequalities have a [rational certificate](checks/check_void.py). The underlying sieve proof is a draft.
5. [An improved bound for the 23-factor test](notes/adaptive.md) uses an adaptive count of factor combinations. With the changed cutoff $y=S^{1/520}$ the draft gives a limiting absolute error at most 0.0002 for the probability of no such start. The [arithmetic certificate](checks/check_adaptive.py) verifies numerical bounds only. This is a different normalization from the ten-prime law.
6. [Boundary and overlap corrections](notes/correction.md) gives a quantitative first-hit estimate in the residue model and for prime scales with a restricted divisor cutoff. See the [finite checks](checks/check_correction.txt).
7. [Later genuine hits](notes/ranks.md) give a separate conditional criterion using the first three count moments and one-sided bounds on arrivals after the first. [Finite diagnostics](checks/check_ranks.txt) illustrate why the choice of normalization matters.

Background documents in [prior](prior/) retain their original notation and section numbering. For context, compare [Kowalski on conditional Poisson statistics](https://arxiv.org/abs/0805.4682) and [Kai on linear patterns in number fields](https://arxiv.org/abs/2306.16983). Neither is being cited as a proof of this first-hit conjecture. There is no claimed implication for the Riemann hypothesis.

## Replay

From this directory on Linux use Python 3.12 with NumPy and SymPy, Bash and a C++17 compiler with OpenMP. Keep Python assertions enabled. Lean and leanc 4.19.0 are needed only for the final command.

~~~bash
python3 -B finite/check.py
python3 -B finite/verify14.py
python3 -B checks/check_patterns.py
python3 -B checks/check_switch.py
python3 -B checks/check_void.py
python3 -B checks/check_adaptive.py
python3 -B checks/check_correction.py
python3 -I -B checks/check_exceptions.py
python3 -B checks/check_transfer.py
python3 -B checks/check_nine.py
python3 -I -B checks/check_parity.py | cmp checks/check_parity.txt -
python3 -B checks/check_shifted.py | cmp checks/check_shifted.txt -
python3 -B checks/occupancy.py | cmp checks/occupancy.txt -
bash rank/replay.sh --quick
bash rank/prefix.sh
python3 -B checks/check_scaled.py | cmp checks/check_scaled.txt -
python3 -B checks/check_bands.py | cmp checks/check_bands.txt -
bash density/replay.sh quick
python3 -I -B checks/check_origin.py | cmp checks/check_origin.txt -
python3 -I -B checks/check_radial.py
bash paired/replay.sh quick
python3 -B checks/overlap_figure.py | cmp notes/overlap.svg -
python3 -B checks/check_orbits.py
(cd sample && sha256sum -c fixed.sha256 && python3 -B analyze.py)
(cd sample/verification && sha256sum -c inputs.sha256 && bash run.sh && bash middle.sh)
bash validation/replay.sh quick
bash validation/replay.sh grid
JOBS=4 bash ../lean/check_extension.sh
~~~

The archived logs include the [early](../lean/records/early.txt) and [late](../lean/records/late.txt) witness batches. The fourteen-prime runs check [73 outer examples](../lean/records/lean14.txt) and [one central example](../lean/records/central.txt) separately. The finite ten-prime checker tests every input against the merged table. A further independent check of the extension uses trial division and the recurrence for the two central labels.

~~~bash
g++ -O3 -std=c++17 -fopenmp finite/trial.cpp -o /tmp/prime-light-trial
cat ../data/[EL][0-5].txt | OMP_NUM_THREADS=4 /tmp/prime-light-trial
~~~

The [sample replay notes](sample/README.md) describe exact columns and rebuilding the earlier search. The analytic claims would require independent mathematical review even if every computation here were repeated.
