# Can a three-position estimate close the remaining gap?

**An unconditional finite inequality, followed by an open arithmetic target.** A random position can detect a bad selected row, but summing such flags charges rows with several errors repeatedly. The following correction needs averages of products of at most three late flags on a single selected row. All ten readings still enter the selection.

## 1. A sufficient bound for the genuine median

Use $s=2$ and $b=1/2-10^{-20}$ from [the last-interval estimate](TERMINAL.md). Select at most one row per scale without using the later flags. One concrete choice is the [planned stopping rule](PLAN.md), starting at $1/3$ and stopping no later than $b_*=1/2-1/3072$ after 511 increments of $1/3072$. On an empty list select nothing. At a singleton select it immediately. If there are still several rows at $b_*$ use the stated radius order. In the asymptotic setting the extra 997 screen is redundant for large $S$.

On a selected row let $d$ be the number of positions failing the test through $v^b$ after the stop. With no row put $d=0$ and count a miss separately. Write $M$ for the probability of no selection and $p_i$ for the unconditional probability that a uniform sample of $i$ distinct positions on a selected row are **all** flagged. This event is false with no selection. Then

$$
 \Pr(A_b=0)\le M+10p_1-45p_2+120p_3. \tag{1}
$$

Indeed the expectations of $\binom di$ are $\binom{10}i p_i$. A row with at least one flag contributes exactly
$$
 d-\binom d2+\binom d3=1+\binom{d-1}3
$$
to the loss bound. A clear row contributes zero. Thus the only overcharge among selected rows comes from four or more simultaneous failed positions. The box can have other clear rows, so using only the selected one is conservative. No independence or assumptions on the size of survivor lists are used. Another valid bound uses $d-\binom d2/5$, since $(d-1)(10-d)\ge0$ at every positive $d\le10$.

[SelectedThree.lean](../../lean/SelectedThree.lean) checks the linear, quadratic and cubic inequalities for any list of counts from zero through ten ([output](three.txt)). The probability identity, arithmetic of the selection and limiting statements are outside the formal proof.

Consequently a single sufficient estimate is
$$
 \boxed{\displaystyle
 \limsup_{S\to\infty}(M+10p_1-45p_2+120p_3)\le0.4999.} \tag{2}
$$
Indeed the final interval costs at most 0.000067 in the upper limit at this normalization. This leaves the limiting lower coverage at least 0.500033. The small-radius bound in [§3](TERMINAL.md#3-concrete-sufficient-conditions-for-the-median) would supply the opposite inequality. This implication uses the stated analytic sieve estimates. We have **no proof of (2)**. The desired upper estimate is signed. An upper bound on the pair term alone works in the wrong direction. The term is conditional on a selected survivor, which is why single free-norm estimates cannot just be substituted.

## 2. How sensitive is this to multiple failures?

On the new sample the stopping rule selected 2,038 rows. Here the diagnostic explicitly uses all remaining tests through **the actual square root** and the finite radius 265,000. It was computed after seeing the one-position result.

| Composite positions on selected row | 0 | 1 | 2 | 3 | 4 | 5–10 |
|---|---:|---:|---:|---:|---:|---:|
| Rows | 1,449 | 401 | 138 | 42 | 8 | 0 |

The sums of singles, pairs and triples were 835, 312 and 74. Ten scales were unclaimed. The resulting upper loss count is $10+835-312+74=607$. This gives **at least 1,441 of 2,048 scales** with a hit from these aggregate inputs. The linear bound gives 1,203. Of the 17 scales between the cubic lower bound and actual coverage, eight come from overcharging four failures and nine from missing genuine hits outside the selection.

These are finite bounds from the full audited data. The three-position expectation identity does not mean that one random triple per scale would reproduce them with negligible sampling error. Nor is the sample at a proven asymptotic normalization $s=2$. See [diagnostics](diagnostics.txt), [calculation](selected.py) and [record](selected.txt).
