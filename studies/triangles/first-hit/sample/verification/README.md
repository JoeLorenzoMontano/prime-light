# Independent check of reported first radii

From this directory on Linux run

~~~bash
sha256sum -c inputs.sha256
bash run.sh
python3 -B sample.py | awk '$5==10' | cmp checked10.txt -
~~~

The run uses Python 3, GCC with C++17, OpenMP and unsigned 128-bit arithmetic. It uses up to eight CPU threads. [Output](result.txt) records the number of decisions checked, including the subset censored at the cap, by band and pattern size. A reported success triggers a check through its recorded first radius. A censored case triggers a check through the full cap. Tied witnesses need only agree on the minimum radius.

The two- and six-reading checks cover **all 3,008 scales each**. The ten-reading check covers eight cases in each band. The ten-reading cases were selected retrospectively. Sort by the reported radius and then the scale, with censored rows last. Take the earliest, first quartile, third quartile and latest among the hits, the two central ranks of the entire band, and the smallest and largest censored scale. [Selected rows](checked10.txt) use j, h, c, d, k, cap, a, b, with zeros in both final columns indicating censoring. The sample is a targeted spot check of ten-reading cases. The additional boundary check below protects both central ranks without rerunning every long case through its full limit.

## Checking the median and forecast coverage independently

Run `bash middle.sh` in this directory. The script reads the fixed predictions and generates 1,508 deliberately empty test boxes. The number reported in the censored column for this run counts exclusion boxes, including those associated with later hits. It is unrelated to the number of searches unresolved at the original cap. The threshold test uses the same independent enumerator as the rank sample, with no dependence on the earlier enumeration inside each box.

For a reported central order statistic r at rank j, verified witnesses at or below r already give the upper bound. Each scale with reported radius at least r, including any censored scale, is independently tested through r minus one. This supplies at least n minus j plus one certified lower bounds of r, so the order statistic cannot be lower. Apply this reasoning separately at both central ranks. At the integer forecast cutoff, verified positive witnesses establish all reported hits. Every remaining scale is tested up to that cutoff. For a scale needing several checks it suffices to exclude through the greatest required bound. The result is middle.txt. The aggregate counts and the two central ranks per band are thus supported by the second search without a second full sweep for every other ten-reading rank.

## Why the alternative enumeration works

The code adapts the earlier two-dimensional tiling check. All norms are evaluated directly on residue pairs or integer inputs. The filters use neither square roots of minus three modulo primes nor modular inverses.

* For two readings the code loops over the entire half-square through the reported radius or cap.
* For six and ten readings the code enumerates the 49 pairs modulo seven for the actual scale. It checks that precisely the zero pair avoids all multiples of seven. Hence every valid midpoint has the form (7x,7y). Odd readings require the two coordinates to have equal parity. Reduction modulo three requires 3 not to divide x.
* For six readings, enumerate the surviving residue pairs at 13 and 19, lift both axes by multiples of 247, incorporating parity, then filter at 31, 37 and 43.
* For ten readings, a base tile of side 1,482 includes the checks at 2, 3, 13 and 19. A block comprises 8 by 8 tiles. Each remaining filter up to 151 has a precomputed 64-bit table matching its direct norm tests on the 64 copies. The blocks start on aligned boundaries and the final masks are clipped to the box. This differs from the original one-axis word layout.
* To cover small prime labels equal to a filter divisor, a separate pass inverts each position at all integer pairs u, v with 0 ≤ u² + 3v² ≤ 151. This uses −12 ≤ u ≤ 12 and −7 ≤ v ≤ 7. It tests all legal preimages directly, bypassing all residue filters. The two final output counts are rechecks and accepted rechecks respectively. These count test calls, potentially including repetitions or nonprime small values. In the final pointwise trial divisions, equality to a tested divisor always passes when the divisor exceeds seven.

The final test rejects a forbidden label, a repeated value, a strict small divisor, or a failed Fermat congruence. All admissible primes pass these necessary tests. The bound on each argument's complex modulus is at most 3√3 · 2²⁹ + 50 · 1,350,000, safely below 3 billion. Each norm fits in signed 64 bits and products during modular exponentiation use unsigned 128 bits.

**Scope.** A conclusive rejection for each candidate in a smaller box verifies the absence of earlier solutions in the checked cases. The Fermat screen alone does not prove primality. The positive witnesses require the separate primality checks in the main analysis. The comparison is computational and has no formal machine proof.
