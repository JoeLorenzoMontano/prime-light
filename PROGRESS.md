# What can a ringing wave tell us about its container?

**Research update · January 1, 2027** · [Run the lab](README.md#explore-in-a-browser) · [Repeat the checks](README.md#reproduce-the-experiments)

Eight frequencies led us back to a nearly circular wall and a wave speed almost proportional to height. Those assumptions gave good predictions for more tones. **The same eight numbers also fit other walls and speeds.** The next question is which extra measurements would let us tell them apart.

Everything here comes from mathematical models, numerical solvers and simulated signals. We have no measurements from a physical prototype.

## How well did the eight survival predictions work?

A [new forecast](studies/triangles/first-hit/forecast/README.md) used initial list sizes and no fitted survival rates. It predicted 1,898.90 covered scales out of 3,072 and found 1,899. The [chart](studies/triangles/first-hit/forecast/coverage.svg) shows why that agreement hides two offsetting errors. The full first-failure comparison gave $p=0.050785$. [A new argument](studies/triangles/first-hit/notes/first_rates.md) covers the early rates. We still need to explain the distribution of hits across scales and the later rates on prime steps.

## What changed when the tests ran in order?

A [forecast on 2,048 new scales](studies/triangles/first-hit/successive/README.md) predicted 59.21% coverage from the earlier sample and each new scale's four-prime starting count. The search found 57.91%. A [new draft](studies/triangles/first-hit/notes/fine.md) reconstructs the endpoint asymptotically from position rates measured along the actual surviving lists. The distribution of those rates is unknown. In a separate replay stopping one interval early, simply checking for surviving rows made fewer coverage mistakes than the product of rates.

## Can we predict joint success after four positions are prime?

A [new estimate for review](studies/triangles/first-hit/notes/windows.md) keeps four through nine actual primes in a row and compares separate divisor tests on the remaining positions, averaging over the choice of test. [Lean checked a finite part](studies/triangles/lean/WindowGram.lean). The frequency of the starting rows and the effect of imposing every test in sequence remain open.

The [replay](studies/triangles/first-hit/windows/README.md) found 86,808 rows with four specified prime readings in the previous 4,096-scale sample. Of those, 3,685 had all ten readings prime. Independently shuffling the remaining six columns within each scale predicted 3,714.48.

## Where do the two groups of five primes meet?

A [test on 4,096 larger prime scales](studies/triangles/first-hit/halves/README.md) found 2,407 scales with a complete pattern. Matching two intact halves at random predicted about 2,439. Lean verified the new lower bounds and [two illustrative near misses](studies/triangles/first-hit/halves/example.svg). The [draft joint estimate](studies/triangles/first-hit/notes/joint.md) now handles two or three genuine prime positions when comparing divisor screens. The frequency of complete rows remains open.

## How often do all ten positions succeed together?

On [4,096 fresh prime scales](studies/triangles/first-hit/columns/README.md) we found 3,352 complete rows on 2,285 scales. Independently rearranging each position within each scale predicts 2,320 covered scales. The difference was 0.86 percentage points. The leading formula alone gave 3,651, a large overshoot at these sizes. Lean checked the witness lower bounds. The [new draft](studies/triangles/first-hit/notes/columns.md) separates two open questions about how many prime labels each position gets and whether the ten positions line up.

## Can grid counts recognize a whole row?

The [two-count test](studies/triangles/first-hit/coordination/README.md) combines the signed triangular coefficient with the parity of a grid count. The signed test alone accepted a composite in an otherwise successful row at scale 16,447. Together the counts matched the prime labels at all tested grid points through one billion. Lean verified the finite grid rule through 10,000. A [proof draft](studies/triangles/first-hit/coordination/proof.md) reduces the first-hit law to a question about odd counts occurring together. That limiting frequency remains open.

## What survived from the original frequencies?

The [signed counts from triangular waves](studies/triangles/first-hit/tones/spacing.md) change in equal steps on each successful stage. At scale 13 the step is 24 and reverses after each stretch. The prime gaps themselves vary. A [separate test of 1,000 Riemann tones](studies/triangles/first-hit/tones/README.md) picked the genuine row in 50.48% of comparisons, consistent with chance. Lean verified the spacing arithmetic and at least 4,629 hits across 2,048 further scales.

## How far to the first ten-prime pattern?

The [finite check and first-hit study](studies/triangles/first-hit/README.md) separate two questions. A witness exists within radius 520,184 at all 10,996 eligible prime scales through 250,000. Lean verified that finite result with native evaluation. Predicting the typical first radius as the scales grow remains open.

[Lean now combines both ranges](studies/triangles/lean/PROGRESS.md) and checks how a failed reading can eliminate several candidates. On a [replay of 3,072 searches](studies/triangles/first-hit/endpoint/README.md#5-checking-additional-rows), the strictest archived divisor screen gave 105 wrong first radii. Checking up to three candidates removed all 105 errors on that sample. The new [conditional count bound](studies/triangles/first-hit/notes/empty.md) identifies the estimates still needed to prove the limiting law.

On [2,048 new prime scales](studies/triangles/first-hit/genuine/README.md) Lean verified at least 4,715 genuine hits and 10,922 ordered pairs. The search found 3.1% more hits than the size-adjusted model forecast. The higher count explained nearly all of the apparent excess of pairs in the linear decomposition. The planned joint test gave $p=0.07465$. A [new argument](studies/triangles/first-hit/notes/hazards.md) separates the estimates required to control frequency and clustering.

The [corrected screen](studies/triangles/bridge/fives/FILTER.md) lowered 1,235 earlier radii. In a separate four-band test of 3,008 scales, 1,505 had a ten-prime hit at the size-adjusted median cutoffs. Only 536 did so at the leading asymptotic cutoffs. A [second test](studies/triangles/first-hit/validation/README.md) with predictions committed in advance found 1,136 of 2,304 successes at the adjusted cutoffs, against 1,152 expected. At twice that distance 307 boxes still had no hit. The finite forecast predicted about 285 empty boxes and the limiting curve would give 144.

[Two more tests on 8,192 scales](studies/triangles/first-hit/density/README.md) found 1,009 hits on 2,048 scales at the adjusted median. At twice that radius the number of successful starts was 3.15% low. A follow-up on 6,144 other scales was 1.19% low at its fixed cutoffs. The original rate and a 3% reduction both fell inside that follow-up's two-deviation threshold.

A [new proof draft](studies/triangles/first-hit/notes/shifted.md) gives a positive chance of a genuine hit at the predicted radius for typical translated boxes. The original location is still open. An [integer argument](studies/triangles/first-hit/notes/recovery.md) explains when seven moments plus the total determine the genuine count among patterns of primes and semiprimes. On a restricted sample this recovered all 1,152 counts exactly.

On [4,480 new scales](studies/triangles/first-hit/paired/README.md), the full search returned 12,243 successful starts against 12,059 predicted. The earlier shortfall reversed. At the scale-specific leading median radius, coverage was 32.39%. The [17-band graph](studies/triangles/first-hit/paired/coverage.svg) compares the finite model with the limiting target. [Grouping starts by their norm](studies/triangles/first-hit/notes/norm.md) gives a way to separate the interference between candidates from the question of genuine prime frequency at the origin.

On [1,024 more prime scales](studies/triangles/first-hit/isolation/README.md) we found 2,391 genuine starts and 918 covered scales against 2,323 and 916 forecast. Almost all hits were isolated after testing divisors through 997. Only one in about 6,624 isolated candidates was genuine. A stricter test near the square root matched the final coverage exactly but gave three wrong first radii. The new [isolation profile](studies/triangles/first-hit/notes/transition.md) and [bound near primality](studies/triangles/first-hit/notes/endpoint.md) are analytic drafts. The full first-radius law remains open.

A [further 1,024-scale test](studies/triangles/first-hit/probe/README.md) found 2,216 genuine starts covering 919 scales. After opening those results we recovered the exact hit count on each of the latest 2,048 scales using only the number of survivors and the counts of composite readings by individual position and pair. The [reconstruction proof draft](studies/triangles/first-hit/notes/position-pairs.md) shows when those summaries must suffice. Predicting their frequency over arbitrarily large prime scales remains open.

The [first-rank calculation](studies/triangles/first-hit/notes/clock.md) reduces the original law to an open estimate on the first genuine hit among screened candidates. A [fixed follow-up on 2,048 fresh scales](studies/triangles/first-hit/rank/README.md) found a hit by rank 231 on 1,452 scales. Independent trials predicted 1,429 and a shuffle preserving each list's total number of genuine hits predicted 1,449. The early excess at this rank was small once those counts were fixed. All three of these figures concern a finite screening test.

A [scan over different fractions of the candidate lists](studies/triangles/first-hit/rank/prefix.md) found 2,304 of 4,096 searches had a hit by roughly the first third, against 2,205 predicted by the shuffle. This is exploratory. Two drafts obtain a genuine-prime first-hit law with [a rotating, expanding grid](studies/triangles/first-hit/notes/scaled.md) or [a rearrangement of whole bands](studies/triangles/first-hit/notes/bands.md). The unchanged grid remains open.

The [locked follow-up at exactly 34%](studies/triangles/first-hit/third/README.md) found 1,632 early successes among 3,072 new searches against 1,622.43 under the shuffle. The earlier excess did not replicate (one-sided $p=0.352$). There were 6,821 genuine hits overall. The sample and test were fixed in a [separate commit](https://github.com/JoeLorenzoMontano/prime-light/commit/4bfadb669f32a61d93894858202f0f5df976116b).

A [new mathematical draft](studies/triangles/first-hit/notes/patches.md) studies the unmodified grid on much smaller squares, where even one prime reading can be absent. Its radius grows like the square root of the logarithm, far below the fifth power of the logarithm in the ten-prime prediction. [Swapping a few selected pairs](studies/triangles/first-hit/notes/sparse.md) gives a separate comparison with the conjectured waiting law. Neither draft proves the original prediction.

On the [full radius curve](studies/triangles/first-hit/curves/README.md) the earlier 3,072 searches differed from the finite forecast by at most 1.45 percentage points. In a [new test on 1,024 other scales](studies/triangles/first-hit/endpoint/fresh/README.md) the first two candidates both failed 28 times, against 24.53 expected. The [two-mark proof draft](studies/triangles/first-hit/notes/two-marks.md) bounds the error from stopping after checking the first candidate once a near-square-root screen is in place. A [separate comparison](studies/triangles/first-hit/notes/last.md) keeps nine genuine readings and changes just the tenth. The main unresolved question is the frequency of genuine hits on the unchanged grid.

The finite forecast underestimated the chance of finding two primes in very small boxes. Counting the exact grid points allowed by parity and divisibility by three cut mean absolute error by 67.9% on [4,096 further scales](studies/triangles/first-hit/validation/README.md#small-grids). The two-prime forecast still tends to be low.

A [draft with a worked example](studies/triangles/first-hit/README.md#why-counting-successes-can-mislead) studies how shared primes affect those counts. Through scale 250,000, ten-prime successes at a start and at five times that start combine to give fourteen distinct primes. All 74 saved fourteen-prime examples passed the reverse check. This argument has no Lean certificate.

We found [two larger scales](studies/triangles/first-hit/notes/exceptions.md) where those two starts share one additional prime and give **thirteen distinct primes**. Integer certificates verify both examples and an earlier ten-prime hit at each scale. A draft upper bound suggests the fraction of scales allowing this exception tends to zero, even over all radii.

The [empty-box calculation](studies/triangles/first-hit/notes/correction.md) separates overlaps from grid effects for readings that avoid small divisors. A [separate estimate](studies/triangles/first-hit/notes/adaptive.md) allows up to 23 factors per reading with a different cutoff. The open problem is to estimate simultaneous primality for starts that share no positions.

A [reduction to divisibility tests](studies/triangles/first-hit/notes/divisors.md) identifies the correction needed at the predicted median. Independence beyond the initial tests gives about 11% empty boxes, while the law calls for 50%. These are limiting calculations. The correction remains unproved. A [construction with artificial weights](studies/triangles/first-hit/notes/nine.md) shows how even very accurate averages for nine distinct readings can miss a dependence involving all ten.

## Review · When does a step force a composite or a repeated prime?

At the smallest eligible scale, 7, two centered stretches by five produce ten distinct primes from $(1340,100)$ with $(c,d)=(2,1)$. This case completes the first 611 eligible primes through 10,000. A sevenfold stretch at this same scale always fails because it forces a multiple of 7. [Lean covers the obstruction](studies/triangles/lean/Obstruction.lean) and [the original 611 successes](studies/triangles/lean/AllTen.lean).

The [review and new bounds](studies/triangles/bridge/REVIEW.md) explain why the stronger every-scale claim fails in general. They also bound the fraction of scales reachable with a small search. Ford, Green, Konyagin and Tao already used the shared-prime second moment for integer progressions. Our argument adapts it to these norm patterns. We make no claim of priority or external validation.

## Update · Which step sizes support a full pattern?

[Light up the grid](primepaths.html#scales) · [Study and data](studies/triangles/bridge/README.md) · [Lean verification](studies/triangles/lean/RevisedTen.lean)

**All 2,556 eligible prime scales through 50,000** have a ten-prime start by coordinate radius **390,866**. The largest computed first radius occurs at scale 6,637. The 1,945 additional scales above 10,000 all worked by 367,997.

An error in the earlier primality screen discarded valid starts. The [corrected search](studies/triangles/bridge/MINIMUM.md) lowered 293 of the 610 radii for scales 13 through 10,000. The original witnesses remain valid. Another 942 radii fell on the 1,945 additional scales. Proving a start exists requires checking one example, while establishing its minimum radius also requires excluding every closer start. The revised rank correlation between the six-prime and ten-prime radii is 0.0356 for these 610 scales. A further run at 7,129 reached 16 of 18 primes, with both outer entries composite.

The [three-stretch experiment](studies/triangles/bridge/fives/RESEARCH.md) found 21 valid starts at 21 scales in the specified region. Of these, 16 came from the range above 10,000, compared with a precomputed forecast of 14.45.

We also have three mathematical arguments for review. [Two prescribed positions](studies/triangles/bridge/RANK.md) can be prime while the horizontal displacement stays fixed and the step approaches vertical. [A second-moment calculation](studies/triangles/bridge/TYPICAL.md) using Kai's preprint suggests almost every sufficiently large eligible prime multiplier works for each fixed, locally admissible pattern. [A proposed shortest-step refinement](studies/triangles/paths/SWITCH.md) aims for one prime and one number with at most two prime factors. These arguments leave the shortest-step 18-prime question open. The experiment concerns the triangular grid, with no inference about the Riemann hypothesis.

## Update · Eighteen primes and the number of possible routes

[Try the comparison](primepaths.html) · [Study](studies/triangles/paths/README.md) · [Search extension](studies/triangles/branches/four/extension/README.md)

Changing the step length and direction while keeping the same step throughout the run gives three explicit 18-prime examples. A separate computation excludes this pattern on the shortest grid through a smaller starting prime of 22.5 quadrillion. We found another 14-prime shortest-edge example. All four of its next values are composite.

At 1,000 rounds, 5,021 routes can avoid every fixed prime divisor individually. At most 1,001 pass simultaneously on a common edge, achieved locally only by always keeping the middle pair. The longer-edge existence argument uses Kai's theorem in a preprint. It allows the step to change between experiments. On the original shortest grid the sieve result guarantees a prime paired with a value having at most three prime factors infinitely often. Simultaneous primality at two prescribed positions infinitely often remains open here.

## Update · Which primes belong to a complete row?

[Interactive comparison](frequencies.html#row) · [Findings, tests and scope](studies/triangles/frequencies/README.md) · [Sieve argument](studies/triangles/frequencies/BOUND.md)

A single prime can reveal its candidate parent pair. At fivefold depth r, among primes congruent to 1 modulo 6, the limiting fraction that fit the position and pass the test at 7 is 1 divided by 72 × 25^(r−1). This allows composite neighbors. At depth one we found 353,429 such primes above 7 through one billion. Only 228 belonged to complete rows. An independent forward enumeration confirmed the counts. For any fixed 5× or 7× path, an upper-bound sieve gives one power of log x in the denominator for every required prime position. The missing result is a lower bound.

The unsigned grid recovered all 1,000 reference Riemann heights. Signed grids recovered the individual eligibility rule that generated them, with errors further out. Probing the total stretch with the original zeros revealed the expected prime powers and a misleading peak from eight neighboring primes. We found no additional signal for the order of the stretches in that measurement.

## Update · The smallest three-round starting pair

[Try all edges](center.html#choice) · [Reproduction and proof](studies/triangles/branches/README.md) · [Formal checks](studies/triangles/lean/README.md)

Allowing every adjacent pair, 78,066,127,929,919 and 78,066,144,330,121 give the smallest lesser prime for three complete rounds on the shortest-step grid with distinct starting primes above 7. The minimum comes from a bounded exhaustive computation and a 14-prime certificate. A continuation by five always needs the middle pair. A continuation by seven after five always fails. Two sevens can succeed with a side pair. We verified one such example.

No four successive fives occurred through a smaller starting prime of 2.5 quadrillion. That larger bound only concerns four fives. A [separate argument](studies/triangles/branches/SCATTERED.md) uses a number-field theorem stated in a preprint to explain how many isolated prime dots can coexist with no full rows, when we allow composite starts and continue evaluating the formulas.

## Update · The middle pair can switch in one direction

[Try the three paths](center.html) · [Proofs and certificates](studies/triangles/center/README.md) · [Search details](studies/triangles/center/HUNT.md)

We found a pair yielding three full fivefold stretches, with 14 primes including the parents. Another pair works at seven followed by five. Once we use five, every subsequent seven has two multiples of 25. The proof applies to the middle pair on this grid.

We checked every eligible starting pair with smaller prime at most 2.5 quadrillion for three sevenfold rounds. None worked. We also showed that every finite collection of the permitted central paths can jointly avoid any finite list of prime divisors when we vary the starting pair. Actual prime chains of arbitrary length remain an open question.

## Update · Which enlargements work?

[Explore two prime pairs](expansion.html) · [Study and replication](studies/triangles/expansion/README.md) · [Mathematical argument](studies/triangles/expansion/GEOMETRY.md) · [Lean scope](studies/triangles/lean/README.md)

Five and seven are the only integer enlargement factors above one that can give primes above 7 at every interior position of a shortest edge. We verified one starting pair attaining both scales. A second pair gives two complete sevenfold expansions along the center, followed by six composites. A fixed starting pair must eventually fail along this path. The possible depth across different starting pairs remains open.

In a separate test of 16,754,176 prime pairs with initial gaps of at most 600, 125 expanded completely at 5× and 16 at 7×. The model forecast 100.97 and 16.79. In a fresh fivefold replication we found 557 against a forecast of 583.24. The initial excess did not repeat. Most of the observed difference between prime starters and the comparison group disappeared after checking small divisors.

## Update · Six consecutive primes with the same wave reading

[Try both examples](occupancy.html) · [Counts, scope and reproduction](studies/triangles/occupancy/README.md) · [Verify all 421 integers](studies/triangles/occupancy/verify_six.py) · [Geometry](studies/triangles/occupancy/MATH.md) · [Lean](studies/triangles/lean/README.md)

A targeted search found six consecutive ordinary primes of the form $1035591569467^2+12j^2$ for $j=1,\ldots,6$. The gaps are 36, 60, 84, 108 and 132. This attains the upper bound of six on a straight line of repeated shortest steps above 7 and the lower bound of 420 for the span of six such points. All six signed readings equal 2,071,183,138,934. We have verified existence. Historical priority and the smallest possible starting number remain open.

In a separate scan with starting prime between 1 and 100 trillion and first gap up to 600, a forecast recorded before counting predicted 416,993 three-prime starts. We counted 416,201. Intervening eligible primes reduce that number to 15,848 consecutive triples. Screening divisors through 31 removed 99.84% of the average log score gain over a linear comparison. We have no general next-prime rule.

[Two-scale follow-up](studies/triangles/occupancy/SCALE.md) · Across all three ranges, one of 74 six-point lines shrank to a pair of prime grid neighbors. The forward test above now addresses how often fresh smaller pairs expand successfully.

## Update · Can we predict the next angle?

[Interactive +24 experiment](angles.html) · [All results and reproduction](studies/triangles/angles/README.md) · [Mathematical argument](studies/triangles/angles/GEOMETRY.md)

For successive primes in the subsequence 1 modulo 6, a twelve-sector forecast was no better than chance on 4,799,467 held-out pairs. But very small turns concentrate in narrow bands, just as the lattice predicts. In the same windows, 5,610 actual prime turns entered the close-up range and all stayed in those bands. Composite lattice points did too. We derived a shrinking-scale bound using a published theorem on primes in short intervals. Priority and external validation are open.

A separate calculation through 1.2 billion found four four-prime runs in the later window where the gaps increase by exactly 24. Two identical shortest steps imply the +24 identity. [Lean](studies/triangles/lean/LatticeShells.lean) also checks why a straight run of primes above 7 cannot reach seven points. The rule predicted the next eligible prime in 65 of 1,533 attempts against about 70 hits in a matched comparison. It has no demonstrated forecasting advantage.

## Update · What survives a change of prime?

[Experiment with a prime and its square](residues.html) · [Trace calculation](studies/triangles/trace/README.md) · [Full fixed-period argument](studies/triangles/periods/UNIVERSAL.md)

**The prominent 81-mode effect follows the remainder.** On 27 [matched groups](studies/triangles/controls/README.md), the median phase variances at primes, nonsquare composites and prime squares in the same class were 9.605605, 9.606335 and 9.605034. All 54 targets in the opposite class had zero variance under the original target-dependent rule. The [Lean check](studies/triangles/lean/CANCELLATION.md) explains why cancellation is exact there. Holding the square's signs fixed instead also produced a large change, with medians near 0.834 in the opposite class.

**A smaller signed count has a geometric description.** Among primes leaving remainder 1 after division by 6, write the prime as $A^2+3B^2$ with $A=1$ modulo 3. The signed four-wave count equals $2A$. We verified this for all 393,908 such primes through 12,000,001. We also checked the classical square recurrence at all 483 eligible prime squares and independently recovered all 2,000,001 trace coefficients with integer arithmetic. The scaled readings follow the expected arcsine profile. Even in this one class, 363,593 composites pass the simple size and nonzero check.

**How much room is left?** For the centered unit-gain model at large prime squares, we bound the scaled failure angle below by 0.454603668… for every fixed period, including even periods and asymmetric rules. The 81-mode pattern reaches 0.456312482… in the limit. This leaves less than 0.4% possible improvement. We close the gap for [one extra prime](studies/triangles/CAP.md) and for [products of large primes](studies/triangles/periods/MIXED.md). These are candidate results about an ideal detector. The bound has a mathematical argument and exact arithmetic certificates. Peer review, priority, exact optimality for general products and the effect of periods growing with the prime remain open.

## Update · A four-wave ring and a repeating phase error

[Try the ring](triangles.html) · [Read the full report](studies/triangles/README.md) · [Check the proof and certificate](studies/triangles/PERIODIC.md)

The ring generates triangular frequencies without prime labels or a zero table. A classical identity gives the sum of divisors at the center. Combining two displaced four-probe layouts in an 8 to 5 ratio recovered all 500,000 divisor sums after rounding at scaled displacement 3.50. At 3.80 it missed 95 sums while retaining every prime decision.

The more interesting result concerns the centered ring. A repeating 81-mode phase disturbance hid each of 135 larger prime squares sooner than the three- and 27-mode comparisons. We derived a sharp limiting bound within the family of reflection-symmetric patterns whose fixed period is a power of three. The proof uses an exact matrix check. Separate [phase bounds](studies/triangles/RANGE.md) place the first possible error through one million between 0.82640° and 0.82720° per mode, without assuming periodicity.

These results concern detector sensitivity. The [Lean proof](studies/triangles/lean/README.md) covers what the exact divisor sum tells us. The phase and geometry arguments are written mathematical proofs with computational checks and have yet to receive independent external review. Historical priority is open.

## Update · Six equally spaced primes, and what a counter can forget

[Play the experiment](index.html) · [Inspect the formal checks](studies/groups/lean/README.md) · [See the scan](studies/sixes/README.md) · [Test the noisy fit](studies/reach/README.md)

For these two filters, one measurement short of the worst-case guarantee, we can now describe exactly when the prime pattern is ambiguous. The [period argument](studies/groups/PERIODS.md) reduces it to finding a column filled by six equally spaced primes and another column containing only composites. A full sieve through starting positions of one billion found 5,020 runs in the two families. Of these, 3,262 admitted multiple labels. An independent binary decoder resolved all of them with one more measurement. This scan used arithmetic labels, independently of the wave simulation.

The [counter study](studies/groups/COUNTERS.md) shows that for 13 weights the smallest universal rollover is 17. A counter that rolls over at 18 loses information at start 13,489. For seven weights the minimum is seven. These results use exhaustive integer checks, including real prime witnesses for every smaller modulus. Three Lean 4 files cover the concrete 24,007 example and the finite difference conditions for sufficient moduli 128 and 32. The prime-to-difference argument is written out separately.

On the fresh interval from 60,001 through 78,000 the 13-weight direct fit missed two primes. The 15-weight direct fit recovered all 4,800 eligible labels despite 450 incorrectly rounded totals. The first tie is possible with a change of 0.09261777 to one stored reading. This is a measured-data guarantee in a numerical simulation.

A remaining research question concerns how often the exceptional patterns occur. The [counting study](studies/sixes/README.md) separates proven upper bounds from predictions conditional on the Hardy–Littlewood prime tuples conjecture. The frequency data already encode arithmetic information. The studies do not give a new rule for predicting where primes will occur independently of those inputs.

## Update · How 23 readings pin down 35 answers

[An exact result for two filters](studies/groups/UNIQUE.md) grew out of the simulation. For a progression in steps of 60 starting above 7, 23 overlapping totals with our 13 weights always identify the 35 prime indicators uniquely among all binary assignments. The example starting at 24,007 proves that 22 totals can be insufficient. The proof uses an exhaustive integer recurrence and a forced composite every seventh position. [Try the last reading](groups.html#limit).

In the [numerical test](studies/groups/README.md), 7,808 interior totals recovered all 2,812 primes among 8,000 candidates from 30,001 to 60,000. The corresponding point method made 1,599 errors. A separate check using only ordinary zeta heights recovered every label through 4,600. Three of eight noisy paired replays missed the last label. A guarded single reading avoided those errors.

The [sequential proof draft](studies/groups/ONESIDED.md) considers a different, asymptotic question about the necessary input data. It gives a sufficient height of $32768 N/\log N$ for sufficiently large $N$ given the full complex zeros in the band. The numerical experiments cannot validate this asymptotic threshold. The results concern recovery of prime information encoded in the spectrum. Their originality needs review.

## Update · When both readings agree on a mistake

A two-dimensional scan found 6,147 reference zeros through height 6,500 in each clean run. The independent reference entered only at scoring. With 0.01% gain errors the original two-weight rule accepted 25 extra edge readings in eight trials. Changing the log spacing and weight contrast removed all 25 at the original tolerance and retained every reference match. Stronger independent noise reversed the advantage on missed references.

The [separation argument](studies/echo/blind/SEPARATION.md) bounds the closest ideal filter pair in the band. The improvement exceeds 66 times. The first height at which a pair can fall within 0.001 is bracketed between 14,476.35788 and 14,476.35791 for the revised settings. A narrow scan confirmed this prediction. This limit applies to the filters, independent of the zeta zeros.

On eight new noisy trials a local check for possible filter zeros cleared all edge entries with one mix or two. Both retained 48,942 of 49,176 reference checks. A mode error shared before mixing defeated agreement. Placing three sensors around a circle canceled the leading effect of a shared angle offset on the two side sensors. Opposing offsets erased the benefit.

[Try the controls](blind.html) · [Methods and limits](studies/echo/blind/README.md) · [Geometry](studies/echo/blind/FOLDED.md)

## Update · Which zeros come from the detector?

We measured a simulated ring at one position and searched in two dimensions. A detector opposite the pulse produced 1,000 reference matches plus 310 crossings at the edges of the strip. A detector one third of the way around produced the same 1,000 matches plus 494 edge crossings. Changing the observation setting moved the extra crossings in a predictable way.

At the source, combining five rescaled copies of the signal cleared the edges in two scans. The [proof draft](studies/echo/PROOF.md) classifies the smallest finite real filter that cancels both background terms, preserves reflection symmetry and adds no zeros on the closed strip. Relax symmetry and three scales suffice. **This result concerns the measurement.** The underlying connection to zeta follows from a classical transform. Priority for the precise classification remains open.

The main obstacle for hardware is resolution. One filter zero lay about 0.000057 beyond the edge. Optimizing for a narrow band can place one even closer just outside that band. In a separate finite-ring test, improving the coupling law at 8,192 cells increased matches within 0.01 from 100 to 797. On two selected exterior crossings around height 480, checking two different mixtures rejected all 858 false entries produced by 0.01% gain error across the trials. The two neighboring reference crossings passed every time. Near 6,028, ideal exterior crossings from both mixtures are closer than our tolerance of 0.001. The next test needs a tolerance that adapts to frequency and calibration error.

[Try the single sensor](echo.html) · [Read the experiment and its controls](studies/echo/README.md) · [Explore a moving sensor](studies/echo/moving/README.md)

## Update · Can one ring supply all eight sets of tones?

[Interactive ring](ring.html) · [Methods and reproduction](studies/ring/README.md) · [Paired noise trials](studies/ring/repeat.csv)

One continuous ring with a damped, rotating field and 24 angular sampling positions reproduced the previous 11,476 crossings. The physical mode rates in this model grow as squares. The Riemann and Dirichlet zero heights appear in a weighted transform of the measurements. The choice of angular weights and logarithmic time is essential.

An extension to 60 positions uses four possible phases. Known prime locations gave a forecast for the first missed prime at 10,151, with a score of 0.747285. The independent ring computation gave 0.747264. With 24,793 tones each, the ordinary readout first failed at 5,639, the 24-position method at 8,093 and 60 positions at 10,151. By 30,000 the ordinary method had fewer errors. The simulations use the same eligible candidates and a cutoff of 0.75.

A late fade improved the 60-position result in all 12 fresh paired recordings at 0.1% fixed noise. Two errors remained in 31,980 classifications of the same 2,665 candidates. All records are simulated. The next device question is whether a real medium can maintain the required quadratic rotation and damping with correlated timing, gain and position errors.

## Update · What the extra tones tell us about primes

Counting points in square and triangular grids produced 1,000 shared transform zeros in the band from 10 to 1,420. All match the first 1,000 Riemann zero heights. The other tones carry arithmetic information too. Their signs repeat with the remainder after division by a small integer. A separate test combined measured sets of zeros and predicted all 2,606 crossings of a different signed pair of grids. This is a numerical demonstration of classical factorization. The geometry and transform were chosen using that theory.

In a comparison with 11,476 tones on each side, using eight families delayed the first error from 2,969 to 4,153 under Hann weighting. The first missed prime had a prime neighbor 24 away in all 46 nested comparisons. The mixed system had 40 errors through 5,000 versus 93 for the ordinary spectrum, then 356 through 10,000 versus 296. Both methods used the same integers coprime to 24, the same 0.75 threshold and a finite range of heights. Generating the multiple grids takes extra work.

[Explore the eight signs](lattice.html) · [Experiment and reproduction](studies/lattice/README.md) · [Twin-prime interference](studies/lattice/windows/README.md) · [Exact count from visible directions](studies/lattice/rays/README.md)

A useful next experiment is to compare spectral resolution at fixed noise and acquisition cost. The numerical success depends on finely resolved crossings. No device has been tested.

## Update · Can the chamber produce a zero directly?

The [Horizon experiment](studies/horizon/README.md) used a mathematical formula to turn peaks into estimated zero heights. In the [reflection study](studies/nulls/README.md) the quantity we search is the wave that the chamber sends back.

A phase calculation below height 106 suggested a common shift very close to 0.25. Applying that shift in a complex-frequency simulation gave 1,000 deep minima without using any prime list, target heights or Riemann–Siegel reconstruction in the solver. A denser repeat matched the reference heights with maximum error below 4 × 10⁻¹¹. This uses the known arithmetic modular geometry. The lossless real-frequency chamber had no magnitude zeros.

A second model converted closed-chamber modes into a passive 84-branch network. Eight of the 22 low-band complex zeros suggested nearly the same loss setting, which then gave 22 deep higher dips. Small changes in the curved wall spoiled this agreement. At ±0.1% variation in component values, 606 of 3,000 local dip estimates stayed within 0.01 of their nominal positions. No physical device has been measured.

[Interactive view](nulls.html) · [All chamber checks](studies/nulls/direct/scores.csv) · [Phase fit](studies/nulls/offaxis/README.md) · [Circuit and ngspice](studies/nulls/gradient/README.md)

## What a device could teach us

Imagine tapping a bell and recording the sound after the tap. Each tone has a pitch, a strength and a time it takes to fade. Our proposed electrical version uses a voltage pulse and a recording of the voltage as it dies away. The component values encode a mathematical shape. Moving the parts into a curved outline on a board would accomplish nothing on its own.

| Question | Measurement that could answer it | Why it matters |
| --- | --- | --- |
| Can we trust the recording? | Measure a single coil's pitch and decay, double the capacitor and repeat. The ideal predictions are 15.836 and 11.141 kHz. | Finds losses, timing errors and false peaks before any comparison with zeta zeros. The pilot has no zeta target. |
| Does the model predict what a real circuit does? | Measure the components, predict the ringing before the pulse, then compare the recording with that prediction. Deliberately change one capacitor and repeat. | Separates a design error from a sensor or analysis error. A successful test must track the changed circuit too. |
| Could we detect a small defect or infer a hidden shape? | Compare pitch alone with decay, a swept reflection measurement and a second pickup. Test unseen changes in shape and loss. | Shows which changes are detectable and how often two different systems look alike. This could inform resonator calibration or fault detection. |

The strongest first test is the **single-coil pilot**. One branch of the planned 16-branch circuit allows only about 0.084 Ω total series resistance. Measure the losses before trying the full design. [Pilot drawing](edge/FirstPulse.pdf) · [Bench protocol and analysis](bench/README.md) · [Component model](bench/branches.csv)

Even a perfect match would show that a designed device can realize a chosen mathematical model. It would leave open why that mathematics describes the zeros. It would give neither a primality test nor a proof of the Riemann hypothesis.

## Reading the numbers

- A zero is written β + iγ. We use the positive heights γ in order. The illustrative frequency is 500γ Hz, so the first target is about 7,067.36 Hz. The clock is adjustable. The speed of light in vacuum does not set this scale.
- The [known scattering relation](https://eprints.whiterose.ac.uk/id/eprint/147183/1/LS-journal-v2.pdf) in §7.4 motivated the guide. In our convention a critical-line zero corresponds to a ringing term with model frequency γ/2 and decay 0.75. The horizontal coordinate ½ and the decay are different quantities.
- The main open-guide searches keep modes with angular frequency above 5 and decay strictly between 0.6 and 1.5 in model units. They compare them in order. The wave equation, outlet and selection rule reflect prior knowledge. The measured quantity would be a voltage or field containing many contributions.
- RMS is the square root of the average squared frequency error. Small is better. The first eight targets set the fit unless stated otherwise. Later targets were withheld from that optimizer. The research team already knew the sequence. Follow-up experiments are exploratory.

## How we got here

| Earlier test | What happened |
| --- | --- |
| [Five optical paths](gaps.csv) | Across the 199 gaps between zeros 201–400, adding five prime-dependent phases reduced mean absolute gap error from 0.4303 to 0.2104 in zero-height units. Stretching paths by 1% raised it to 0.6381. The model uses the primes as inputs. |
| [Layered optical shell](data/summary.csv) | In the 10–100 band the 64-layer tapered receiver matched all 29 references. A [free-space exit](data/exits.csv) kept all 29 but raised mean absolute error from 0.0020 to 0.0077 in drive units. |
| [Pulse and ringdown](cusp/README.md) | The 42-branch simulation recovered ten selected heights within 0.000182 in doubled model rate. The compact smooth-pulse design passed [231 of 300 trials](cusp/local_batch.csv) with ±0.1% component variation and white noise at 0.01% of peak. |
| [Rectangular pulse](bench/README.md) | The nominal 16-branch trace passed its four-tone screen. With 6.8 nF added across C9, the voltage estimator returned six candidates where the component equations predicted five. A spurious peak can look convincing. |
| [Two-parameter shape](cusp/inverse-tests.csv) | For 100 synthetic walls at each noise level, fitting four tones gave median worst errors on the next two of 0.49, 1.61, 6.79 and 19.20 Hz at 0, 1, 5 and 15 Hz of input noise, respectively. |

## Why matching the tones cannot identify the wall

![Three circular bases share six resonances. The two smaller radii also have distinct extra resonances.](studies/three-walls/three-walls.png)

The three special radii 1, 1/√2 and 1/√3 share a zeta factor in their ideal scattering formulas. The numerical test recovered six common tones for each. Extra resonances suggested a second experiment using two driven frequencies, about 2.860 and 4.532 kHz.

At ±1% component tolerance, the rule labeled **6,000 of 6,000** nominal examples correctly. It also gave the original label to **11,948 of 12,000** examples whose radius had changed by ±1%. It can recognize these broad classes while missing a small defect. At ±5% component tolerance, only 4,026 of 6,000 nominal labels were correct. Thresholds were chosen after inspecting nominal responses.

[Three-wall model and code](studies/three-walls/README.md) · [Free modes](studies/three-walls/three_walls.csv) · [Probe trials](studies/three-walls/two_probes.csv)

## Searching without specifying the circular wall

With speed proportional to height, six adjustable control heights described the base. Across 14,456 distinct control vectors, 11 of 12 starts returned within 0.01% of a unit radius of the circular arc after allowing reflection. The winning run was seed 1032. None of 12 [shuffled-gap controls](studies/shape-search/open_search/scrambled/compare.csv) came within 5%.

| Model | RMS error on tones 9–14 in scaled Hz |
| --- | ---: |
| Open guide, fitted base, original mode selection | 0.1411 |
| Same guide including weak modes | 5,757.48 |
| Straight sloped base | 773.15 |
| Three-dimensional closed cavity, 8,192 initial roofs | 3,171.02 |
| Fixed-edge membrane, 5,417 coefficient vectors | 3,305.11 |

Changing the physical model also changes which modes are counted. The controls test specific families and search budgets. A [synthetic hidden membrane](studies/shape-search/drums/README.md) in the allowed family was recovered accurately. The [independent finite-element solver](studies/shape-search/crosscheck/README.md) agreed with the open-guide calculation within 0.000029 Hz on tones 1–14.

The [extension](studies/shape-search/open_search/results/extension.csv) kept the base and clock and used a taller outlet at height 13. On tones 9–30 the error was 0.1774 Hz RMS, with a largest miss of 0.3212 Hz. In a separate [sensitivity check](studies/shape-search/open_search/results/tolerance.csv), wall perturbations reaching 0.1% of the unit radius raised the median RMS on 9–14 to 9.53 Hz.

[Shape search report](studies/shape-search/README.md) · [3D cavity](studies/shape-search/volume/README.md) · [All fitted walls](studies/shape-search/open_search/results/locked.json)

## What a single simulated sensor saw

Selecting the strongest components immediately after the pulse failed. Waiting for fast transients to fade helped. A 720-sample delayed recording was analyzed without supplying a target count. We chose the delay after inspecting the response.

- At 0.01% noise relative to the delayed signal, all 16 runs on each of two grids returned 30 tones. The grids shared the same noise draws. Median RMS errors on 9–30 were 2.23 and 1.89 Hz.
- At 0.1% noise every run missed tones. With zero added noise the original estimator counted tiny extra contributions, returning 43 or 35 tones.
- Changing the threshold on clean traces could restore the count while leaving errors above 80 Hz. A correct count alone is a weak test.

[Signal analysis](studies/shape-search/open_search/README.md) · [Why the delay matters](studies/shape-search/open_search/visibility/README.md) · [Noise trials](search/microphone.csv) · [Threshold sweep](studies/shape-search/open_search/results/floor.csv)

## Letting the speed change too

Four of twelve power-law searches recovered a near-circular base and nearly linear speed. Seed 2019 gave **v(y) = y^0.999967579**. Going from height 1 to 2 took 0.693155 model time units, while going from 2 to 4 took 0.693171. The second trip is twice as far. With exactly linear speed both take ln 2. This is the connection to hyperbolic geometry.

| Fit or control | Result |
| --- | --- |
| [Power law](studies/wave-speed/laws/power/metrics.csv), 12,846 distinct vectors | 0.0969 Hz RMS on 9–14 at outlet height 6. An [independent solver](studies/wave-speed/lawcheck/README.md) reproduced it. |
| [Constant speed](studies/wave-speed/homogeneous/README.md), 704 profiles | The selected curved base gave 1,916.13 Hz RMS. A [spacing bound](studies/wave-speed/homogeneous/FLAT.md) applies to flat floors under these assumptions. |
| [Flexible law](studies/wave-speed/laws/flex/metrics.csv), 13,290 distinct vectors | The direct search scored 97.89 Hz RMS. This family contains the power law, so the search missed a good region. |
| [17 nearby fits](studies/wave-speed/laws/family/metrics.csv) | All fit eight tones within 0.005 Hz RMS, yet their next-six errors ranged from 0.0666 to 27.25 Hz RMS. |
| [Extra training tones](studies/wave-speed/laws/more/metrics.csv) and [decay preference](studies/wave-speed/laws/damping/metrics.csv) | Training on 12 left only 13–14 for testing, with 0.208 Hz RMS. Favoring uniform decay in a separate eight-tone fit gave 0.150 Hz RMS on 9–14. No lifetimes were measured. |

Six wall heights, one exponent and one clock already make eight unknowns for eight targets. Good predictions on additional tones are more informative than a tiny error on the original eight.

**Outlet height matters.** Holding the wall, speed and clock fixed, the error on tones 15–30 fell from 82.66 Hz RMS at height 6 to 0.155 Hz at height 9. At height 13, the RMS error on 9–40 was 0.16769 Hz and on 31–40 alone it was 0.19659 Hz. Moving the outlet changes the apparatus. These extensions test a different guide from the one used to fit the model.

The first direct calculation of the exact circle missed a numerical tolerance on tone 1. A second formulation brought the largest control error over 40 tones below 0.000000201 Hz. Both calculations are available.

[Wave-speed report and precision note](studies/wave-speed/README.md) · [Outlet sweep](laws/sweep.csv) · [Direct calculation](studies/wave-speed/laws/beyond.csv) · [Reciprocal check](studies/wave-speed/laws/audit_beyond.csv)

## Could light realize the same pattern?

A two-dimensional electromagnetic model uses a graded dielectric, controlled conduction, ideal magnetic mirrors and a local absorbing termination. It is designed to reproduce the scalar wave equation. The new power-law wall gave 0.0759 Hz RMS on 9–14 at height 6. At height 9 it gave 0.1410 Hz RMS on 9–30 and required a nominal refractive-index ratio of about 10.39 to 1.

With the earlier fitted wall, reducing the peak index from 6.928 to 6.900 raised the next-six error from 0.121 to 40.16 Hz. Refitting the clock left 8.10 Hz. With ideal electric walls, zero modes passed the original selection in the scanned band. Real material dispersion, attainable boundary conditions, stray coupling and detector range remain open engineering questions.

[Optics equations and assumptions](studies/wave-speed/optics/README.md) · [Material controls](studies/wave-speed/optics/refined_metrics.csv) · [Height checks](studies/wave-speed/optics/height_check.csv)

## Proposed next tests

For the four-wave study, first try to close the remaining fixed-period gap for products of small primes, starting with 5 and 7 together. For the prime-distribution question, isolate any residual effect after accounting for the known modular form and the exact residue classes. A comparison with its classical prediction should precede any novelty claim.

1. Keep the readout rule fixed, then simulate unseen deformations and losses with a separate solver. Compare a single recording, a frequency sweep and two pickups on identical cases. Count missed changes and false alarms.
2. Record the pilot and its doubled-capacitance control. Use measured loss to decide whether the full network is feasible. Keep raw captures separate from these simulations.
3. Test realistic dispersive material models and imperfect reflecting walls before choosing an optical implementation. Compare the entire measured response, including extra peaks, with the model prediction.

The [root verification command](README.md#reproduce-the-experiments) checks archived runs and executes short numerical tests. Each study links to the scripts for repeating longer experiments. With Matplotlib installed, run `python figure.py` in each of `studies/three-walls` and `studies/shape-search` to redraw the figures.
