# Can the previous sample forecast coverage after successive tests?

**Fixed before the new scan.** Use the [earlier 4,096 scales](../halves/README.md) for training and the [seeded list](design.py) of 2,048 disjoint scales for evaluation. Keep all of them. The radius is 150,000 in both groups. First use the same preliminary [screen](../isolation/near.inc) through 997 and the cube root, with the original geometric exclusions. Require the first four positions in scanner order to be genuinely prime. Call the number of remaining rows at each scale $C_0$.

## Primary prediction

Divide the exponent interval $(1/3,1/2]$ into eight equal parts. For each of the last six readings $v$, its failure mark is $\log p/\log v$ where $p$ is its least prime divisor for a composite. Prime readings have no mark. At each stage among the **currently surviving training rows**, pool across scales. Measure the fraction with no mark in the next interval separately for each of the six positions. Multiply the 48 fractions to obtain $q$. In training, drop a row as soon as any position fails.

At each new scale use only its starting $C_0$ to predict coverage by $1-(1-q)^{C_0}$. This treats rows as independent with a common completion probability. Compare the observed fraction of scales with a hit to the average prediction in percentage points, observed minus predicted. Report the standard error of these paired differences across new scales conditional on the trained predictor. This is a forecast check with a single primary comparison. No significance test or claim that the training estimate is exact.

## Secondary checks

Compare actual total hits with $q\sum C_0$. Also measure the errors when re-estimating the six fractions within each scale at each stage on its own remaining rows, using 1, 2, 4, 8, 16, 32 and 64 equal intervals. Report summed absolute discrepancies in counts, including the effect of discretization. These retrospective comparisons use current outcomes. They do not forecast new data. Independently check the retained prime and factor labels and the first four full boxes.
