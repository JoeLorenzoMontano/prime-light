# A fixed cutoff on a fresh set of prime steps

Use the 512 steps and seed in [locked.txt](locked.txt), drawn by [plan.py](plan.py) from the entire eligible shell $(2^{42},2^{44}]$ without replacement. Keep radius 336,000, the ten original readings, the exclusions and the 997 screen of [levels](../levels/PLAN.md). No row selection or tuning on this sample. The seed and radius are new. The choice of statistics used earlier data.

**Primary test.** Keep every start passing through $v^{47/96}$ at each reading $v$. On one scale let $A$ be its retained count and $D$ the number of composite positions on those starts counted with multiplicity. Use the full square root for labeling. Set $U=A-D$ and $j=3$. Under ideal uniform sampling without replacement use

$$
 \frac{\lceil\sum_h (7U_h-U_h^2)/12\rceil}{512}
 -\sqrt{\frac{\log 100}{2\cdot512}}
$$

as a one-sided 99% lower confidence bound on **genuine finite-shell coverage**. Compare it to one half and report either way. The numerator is a deterministic lower bound on covered scales in the sample. Indeed $U$ is integral and is nonpositive on any empty scale, while $7u-u^2\le12$ for every integer. Apply the sampling bound to actual coverage indicators, which are bounded even when this polynomial is negative. The seed implements pseudorandom sampling.

**Secondary diagnostics.** Report genuine counts, ordered pairs and coverage. Compare to the separate polynomial method at the same cutoff and $j$, using $P(d)=(1-d)(2-d)(3-d)/6$ for single rows and $Q(e)=(1-e)(2-e)(20-e)/40$ for ordered pairs with $d,e$ their numbers of composite positions. Report the contribution of dependence to the signed second moment. Independently check factor labels and run Lean on the witness lower bounds. These are finite tests. No inference about an asymptotic law follows from passing them.
