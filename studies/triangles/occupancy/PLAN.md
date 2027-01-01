# Do the next grid points hold primes?

Local analysis plan, set before examining the new ranges. No external preregistration. We know the earlier +24 results through 1.2 billion. This follow-up targets occupancy separately from ordering.

## Population

For each g from 1 to 100 except 2 take positive s such that

$$
4p=s^2+3(g-2)^2,\quad q=p+6g,\quad r=2q-p+24 .
$$

Keep integral p congruent to 1 modulo 6 with both p and q prime. This parametrizes all of the shortest lattice steps with gaps up to 600 in the given family. For g=2 the first norm is a square. Do not require consecutiveness for the primary test. Use two disjoint ranges for p, (1,200,000,000, 100,000,000,000] and (100,000,000,000, 1,000,000,000,000]. Evaluate q and r even if they cross the upper boundary. No fitting in either range.

## Forecasts and controls

* Primary outcome is primality of r. Compare the conditional Bateman–Horn heuristic for these specific polynomials with (a) 3/log r and (b) the conditional three-linear-form heuristic ignoring the lattice. Use mean base-two log score gain per pair, total expected versus observed, and counts by g. Use natural logs for prime rates. Normalize the split/inert product with the character modulo three and truncate the corrected products at one million. These are conjectural finite-range models.
* Repeat the comparison after checking the same small divisors 5 through 31 of r for both main models. Use zero for known composites. Otherwise divide each model's unscreened probability by its own predicted small-prime survival, avoiding double counting. Repeat with 97 as a sensitivity check. Investigate whether any advantage remains after this control.
* Check the exact finite residue prediction for survival at 7 separately for each g modulo 7. Compare survival frequencies at g equal to 4 or 6 modulo 7 with g equal to 3 or 5 modulo 7. Conditioning on actual primes can differ from counting equally likely residues.
* On the subset where q is the next prime equal to 1 modulo 6 after p, grade r both for primality and for being the next such prime after q. Report intervening primes separately. The occupancy heuristics are not forecasts of consecutiveness.
* Reproduce the previous 1,533 consecutive starts and 65 hits. Verify the new arithmetic with independent checks. Additional analyses will be labeled exploratory. Conclusions concern these selected grid points, not arbitrary primes.

## Before the scan · focused contrast

The residue count predicts a particularly simple comparison. Conditional on the first two passing a finite sieve that includes 7, the chance of the third passing is exactly three times higher for g=3 (gap 18) than g=6 (gap 36), under uniform sampling over the full residue period. The ordinary linear comparison gives 5/4 when both 5 and 7 are included. Show the corresponding prime rates separately for the two windows. Do not treat a ratio of sample rates as a proof. Also enumerate four, five and six prime points along the same line, recording the separate counts requiring no intervening eligible prime.
