# A second test of the first-hit distribution

Freeze [the sample](bands.txt), [the forecast table](predictions.csv) and [the generator](predict.py) before searching this sample. This is a project record, without independent registration. Keep every result, including any discrepancies.

## Sampling

Use the same centered geometric patterns and positive representation as in the [original study](../sample/design.md). In each interval $4^j<h\le4^{j+1}$, draw positive integer coordinates uniformly in the enclosing rectangle. Accept a new prime norm only once. Use the fixed Python Random stream seeded with 20270101417. Preserve all 2,304 selected scales. The bands do not intersect the previous four bands, the 30-million step study or the finite range through 250,000.

| j | Scales | Ten-prime median cutoff | Search cap |
|---:|---:|---:|---:|
| 12 | 768 | 61,220 | 122,440 |
| 18 | 768 | 107,759 | 215,519 |
| 23 | 512 | 292,488 | 584,976 |
| 26 | 256 | 513,342 | 1,026,684 |

## Primary comparison

The primary endpoint is the total number of scales with a genuine ten-prime pattern by the band-specific integrated median rounded down. Sum the probabilities at the integer cutoffs. The forecast is about 1,152. Report the raw discrepancy and its size relative to the model reference standard deviation $\sqrt{\sum p_h(1-p_h)}$. A discrepancy over two such deviations, in either direction, is a flag for investigation. A smaller discrepancy does not prove the model. This reference assumes independent indicators and uses a deterministic sample of inputs to the search.

## Additional checks

* Report the result in each band. Compare the leading and central predictions at their own integer median cutoffs. For two, six and ten primes, measure coverage at half, one, one and a half, and twice the unrounded integrated median, always taking the floor after multiplication.
* Count **all** successful starts through the largest planned cutoff in each band and depth, including multiple starts on the same scale. For each reported box compare totals of $X_h$ and $X_h(X_h-1)/2$ with the respective sums of $\lambda_h$ and $\lambda_h^2/2$. An empty search is a zero count and a censored first radius. Do not replace it with a success at the cap.
* Use the original finite model, 32 nodes per axis, local factors through 500,000 and no free scale adjustment. Keep the 64-node sensitivity figures at the same integer cutoffs. The median column of a sensitivity row repeats the 32-node forecast. Report deviations even if the other checks agree. Secondary comparisons are correlated and exploratory.
* Confirm each positive with exact integer arithmetic and a separate primality check below $2^{64}$. Independently enumerate at least the primary negative boxes. No changes to inputs or predictions after opening outcomes.

Verify the files with `sha256sum -c frozen.sha256` in this directory. Run the generator only in a disposable copy, with the neighboring sample directory in place. The generator reads no search outcomes. The original study used a 1.6 times cap. The new two-times cap also checks how the limiting fourth-power relation for the empty probability behaves at finite sizes.
