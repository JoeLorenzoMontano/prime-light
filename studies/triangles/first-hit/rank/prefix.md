# A retrospective scan by fraction of each list

For a fraction $t$ let $j_h=\lfloor tA_h\rfloor$. Compare the number of lists with a hit by $j_h$ to its expectation after independently shuffling the genuine labels within each list, keeping fixed the actual hit counts $x_h$. The difference in covered scales is

$$
 G(t)=\sum_h \left[\mathbf1_{1\le K_h\le j_h} -1+
 \frac{\binom{A_h-j_h}{x_h}}{\binom{A_h}{x_h}}\right].
$$

The archived files use first rank zero for an uncovered scale. These scales contribute zero. Divide by all 4,096 scales to obtain differences in coverage percentages.

**Simulation.** For a list with $x>0$ draw independent integers $U_l$ uniformly from $1,\dots,l$ for $l=A-x+1,\dots,A$. Their minimum has the exact conditional law of the first rank. Indeed the probability they all exceed $j$ is $\binom{A-j}x/\binom Ax$, by a telescoping product when $j\le A-x$, and zero otherwise. This gives one simulated first rank per covered scale and a single curve for all fractions. For a fixed observed curve the null expectation is calculated from the exact hypergeometric formula, independently of the simulations.

The maximum positive gap occurs just after an observed jump, and the most negative gap occurs just before such a jump, possibly at zero or one. The scan compares fractions by integer cross multiplication and uses the null probabilities immediately before and at each jump. This includes all changes between the whole percentages. Tied first-rank fractions are counted together. An alternative grid scan evaluates the 101 whole percentages. The signed integral of the gap divided by the total number of scales is the average of $((A+1)/(x+1)-K)/A$ on covered scales with contribution zero for uncovered scales.

**Results.** Across the cube-root lists the largest absolute gap was an excess of 98.54 covered scales at fraction $33/97$, with 2,304 observed and 2,205.46 expected. This is 2.41 percentage points of all scales. The independently simulated two-sided upper tail was 0.00529 (528 of 99,999 replicates, plus one). On the whole-percent grid the peak occurred at 34%, with 2,301 observed against 2,204.65 expected and a two-sided tail of 0.00445. The signed integrated excess was 0.00764 with two-sided tail 0.02353. At 10%, the observed count was below expectation by 28.34.

The first two samples pooled had a two-sided all-fractions tail of 0.05387. The additional sample gave 0.04078. These are retrospective calculations. They adjust for scanning fractions for the stated statistic and sample. They do not adjust for the selection of the screen, statistic, samples or other analyses prompted by the same data. The comparison concerns a random ordering model after a fixed finite filter. It does not establish the asymptotic first-radius law.

## Why this differs from the fixed follow-up

The [prespecified comparison](PLAN.md) used an absolute rank of 231. On the fresh sample alone the conditional shuffle predicted 1,448.60 covered scales by that rank and 1,452 were observed. A fixed fraction of each list poses a different question. At 34% of each list on that same sample, 1,165 were covered against 1,110.33 expected. An agreement at one absolute rank cannot certify all fractions. A prospective test would have to fix the fraction and the sample design before looking at new data.

The candidates here all pass the cube-root and 997 tests. In the [large-box shuffle reduction](../notes/clock.md#7-a-comparison-that-preserves-the-actual-number-of-genuine-hits), the early cutoff, outer box and fraction examined all scale differently. The finite deviation need not persist in that limit.

## Reproduction

Use Bash, Python 3.12 with assertions enabled and GNU C++17 with OpenMP. Run `bash prefix.sh` from this directory. The [deterministic calculation](prefix.py) uses the two [earlier samples](ranks.txt) and the [separate follow-up](follow.txt), called a, b and c respectively. The [output](prefix-counts.txt) includes the peak locations, counts and several fixed fractions. The [simulation](prefix.cpp) uses independent replicate seeds, with common draws within a curve. The [reference results](prefix-tests.txt) give the counts on each side of the comparisons for the pooled data and the two subsets. The exact sequence of integer draws can depend on the C++ standard library. Replicate numbers are reused across comparisons.
