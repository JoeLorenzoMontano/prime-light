# Fresh test: conditional placement of ten-prime hits

**Result: the earlier coverage deficit did not replicate.** The [protocol and job digest](https://github.com/JoeLorenzoMontano/prime-light/commit/ae6e0e418c76d4065889306d72e137db486f3234) were committed before searching. The sample contains 1,024 new eligible prime scales in the same shell and radius as the preceding [forecast](../forecast/README.md).

| Quantity | Previous 3,072-scale study | New 1,024-scale holdout |
|---|---:|---:|
| Cube-root+997 screened starts | 575,515 | 193,303 |
| Genuine complete rows | 3,064 | 1,058 |
| Actual covered scales | 1,899 | 660 |
| Conditional placement forecast | 1,933.19 | 657.52 |
| Reference SD | 17.32 | 10.07 |
| Coverage discrepancy in reference SD | -1.97 | +0.25 |
| Ordered pairs observed | 3,198 | 1,104 |
| Ordered pairs conditional forecast | 3,087.77 | 1,104.98 |

The predeclared one-sided test yielded 12,282 of 19,999 simulated allocations with coverage at most 660, giving plus-one p=0.61415. We do not reject the specified uniform placement reference. This is a smaller holdout; the result cannot rule out modest persistent effects, and is not proof of independence or evidence of the limiting law by itself.

The original unfitted free-reading model, conditional on the starting lists, predicts 998.37 complete rows and 635.61 covered scales here. The actual total is 59.63 higher. This again suggests examining the **mean survival** separately from placement. The final pair enrichment relative to uniform placement is 0.99912, compared with 1.03570 in the earlier sample. The stage diagnostics in [results.txt](results.txt) are exploratory, with correlated tests and occasional almost-zero reference variances. No stage-specific significance claim is made.

## Mathematical contribution

The [two-moment bound](MOMENTS.md) is unconditional for any nonnegative integer count. It gives the sharp lower coverage bound from first and second factorial moments, with no independence assumption:

$$P(X>0)\ge (2j E X-E[X(X-1)])/[j(j+1)],\qquad j\ge1.$$

On this finite sample j=2 gives a lower bound 50.9115%, versus the actual 64.4531%. This is a deterministic bound computed from measured counts, not a forecast or an asymptotic theorem. [Lean](moment_lean.txt) checks the integer inequality with standard axioms only; [score.py](score.py) also checks the optimizing threshold on 7,776 synthetic lists.

The ten-prime first-hit conjecture remains open. The established target is a positive lower bound on the genuine mean at R=t(log h)^5, in conjunction with an upper bound on the pair count. Exact limiting mean and pair bounds would establish the median order, not the full universal probability curve. The [new note](MOMENTS.md) gives these implications and preserves the geometry and frequency connections.

## Reproduce

Python 3.12, NumPy 2.3.5, SymPy 1.14, C++17 with OpenMP and Lean 4.19.0. The exact observed witness list and stage totals are archived here. The search uses the same code as the forecast study. The independent arithmetic expansion matched every stage and flag count recorded by the collector. All positive witnesses were independently recomputed and checked for primality. The separate factor-label replay also checked 1,933,030 retained readings with SymPy: 1,143,225 primes and 789,805 composites with verified prime factors. See [the label record](labels.txt). This is not an independent exhaustive enumeration of all boxes.

```sh
bash replay.sh
OMP_NUM_THREADS=8 bash replay.sh --full
JOBS=5 bash lean.sh
```

The final command passed with Lean 4.19.0, verifying 1,024 distinct eligible scales and lower bounds of 1,058 hits, 1,104 ordered pairs and 660 covered scales. The [Lean record](witness_lean.txt) uses native evaluation for the witness report. It checks positive witness bounds rather than completeness. No conditional rate or asymptotic estimate is certified by that computation.
