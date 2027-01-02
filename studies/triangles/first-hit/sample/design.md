# Fresh multiscale test

Before any new search, take four disjoint ranges of prime scales h between S² and 4S² for S=2^j. Set j=10,16,22,28, respectively, and use 1,024, 1,024, 640 and 320 distinct primes. Draw positive coordinates uniformly in the enclosing rectangle and accept prime norms in the range, skipping repeats. The stream uses Python's Random, seeded once with 20270101371. No overlap with the previous 1,024 large scales or the scales through 250,000.

For k=2,6,10 use all the points in the corresponding initial rows. Require distinct primes greater than 7 and different from the scale. Use R=max(a,|b|), a>0. For each range and k compare three predicted first-radius medians without fitting parameters.

1. Leading asymptotic with intensity 2 C_k R²/(log h)^k.
2. Central sizes using 3h and 27h in the separate logarithms and the factor (h−1)/(h−k).
3. Integrated sizes from actual positions throughout the real half-square, clipping log arguments below 11 to 11, with the same scale factor. This third prediction is primary. The integral uses 32 Gauss–Legendre nodes on each full axis. Check at 64 for stability.

Average exp(−intensity) over the sampled scales for each prediction. Use the radius at which this average reaches 1/2, via bisection. Compare to the sample median of the observed first radii, with a central distribution-free interval based on binomial ranks. Also record coverage at the floor of the primary median. The comparison uses finite extrapolations. The leading formula is a limiting conjecture. Where the midpoint terms are much larger than the step, the labels can be far from their central sizes.

Set the search cap to the ceiling of 1.6 times the primary median, with minimum 30 for two positions. Record one start of minimum radius per scale if one occurs by the cap. If ties occur any such start is acceptable. Entries unresolved at the cutoff are right-censored. No extension is planned unless either middle rank is censored. The content hashes are local integrity checks without third-party registration or time stamps.
