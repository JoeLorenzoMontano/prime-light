# A sharp integer two-moment lower bound for first-hit coverage

**Unconditional finite inequality; asymptotic arithmetic inputs still open.** This note separates the weaker radius-order objective from the full Poisson first-hit conjecture.

For a uniform eligible prime scale in the original shell, let X be the genuine count at radius R, m = E X, f = E[X(X-1)], and u = P(X>0). The same argument holds for every finite list of nonnegative integer counts, without any randomness assumption about primes. For each positive integer j,

$$
\boxed{u\ \ge\ \frac{2jm-f}{j(j+1)}}\qquad (u\le\min(1,m)).
$$

For x=0 both sides of the pointwise inequality vanish. For x>0, subtracting its numerator from j(j+1) gives (x-j)(x-j-1), nonnegative for every integer x. Taking the average proves the claim. [MomentCoverage.lean](../../lean/MomentCoverage.lean) verifies the integer pointwise and list-sum statements without native evaluation. Division by the positive sample size and j(j+1) is ordinary mathematics outside the Lean file.

## Optimal integer threshold

If m>0 take j=1+floor(f/m). Writing B_j=(2jm-f)/(j(j+1)), direct subtraction gives

$$
B_{j+1}-B_j=\frac{2(f-jm)}{j(j+1)(j+2)}.
$$

Thus this j maximizes the lower bound (ties are allowed). In fact the bound is sharp given feasible first and second moments. Put probability (jm-f)/j at j, probability (f-(j-1)m)/(j+1) at j+1, and the remaining probability at 0. These probabilities are nonnegative by the choice of j and the fact that the bound is no greater than one. Substitution gives m and f, and coverage B_j. This is a synthetic count distribution, not a claim about primes.

Equivalently, under size-biased sampling of a genuine row, the number of rows on that scale has mean 1+f/m. The coverage equals m times the mean reciprocal of that number. The integer bound is the piecewise-linear convex-envelope version of the ordinary Cauchy–Schwarz or Paley–Zygmund bound m²/(m+f). The latter also follows directly from E X = E[X 1_{X>0}]. The integer improvement requires no higher moments.

## What would suffice at the logarithmic radius?

Use the original ten norm forms N(mZ+r sqrt(-3) H), with k=10, R=floor(t L^5) and L=log(S²). The earlier [upper-sieve argument](../prior/RADIUS.md#2-a-bound-for-multiple-successes) bounds f=O_t(1) and m=O_t(1) in the prime experiment; this note does not independently establish those analytic estimates. Assuming them, a positive uniform lower bound m>=c_t>0 for all sufficiently large shells gives

$$
\liminf u\ \ge\ \frac{2jc_t-B_t}{j(j+1)}>0
$$

for any fixed positive integer j with 2jc_t>B_t, where f<=B_t eventually. The genuine lower mean estimate is still the missing arithmetic input. The measured survival curves and the free single-reading Buchstab calculation do not give it: conditioning on all other readings and the prime step must be preserved.

A positive proportion at some fixed t is **not** a median upper bound. If instead m tends to s=2C_10 t² and limsup f<=s², Cauchy–Schwarz gives liminf coverage >= s/(1+s), strictly above 1/2 for s>1. The upper sieve's small-radius first moment gives coverage O(t²), less than 1/2 for sufficiently small t. Together these yield median order L^5, conditional on the stated arithmetic inputs. They do not establish the exact median constant or the conjectured exponential curve; e.g. the count distribution with probabilities 1/2 at 0 and 1/2 at 2 has the same first two factorial moments as Poisson(1), but a different empty probability.

## Stage-wise dependence diagnostic

For pooled counts A_{hi} at stage i and T_i=sum_h A_{hi}, D_i=sum_h A_{hi}(A_{hi}-1), define J_i=D_i/[T_i(T_i-1)] when T_i>=2. This is exactly the probability that two distinct uniformly sampled surviving rows lie on the same scale. Conditional uniform placement of T_{i+1} retained rows among all T_i rows gives expected D_{i+1}=D_i (T_{i+1})_2/(T_i)_2; equivalently E J_{i+1}=J_i. The signed changes of J telescope, and their sum is the difference between observed final pair count and its original conditional-placement forecast, divided by (T_final)_2. No independence assumption is needed for this identity; only the reference prediction uses uniform placement. It complements the earlier coverage decomposition and the [hazard comparison](../notes/hazards.md). Stage deviations are diagnostic, not independent tests or arithmetic bounds.

## Scope and link to frequencies

The proof is applied to counts of the actual triangular norm forms, not surrogate frequency labels. The archived [tone comparison](../tones/README.md) found no useful ranking gain from the fixed Riemann score, and the [signed count identities](../tones/spacing.md) remain a separate exact geometric connection. Neither establishes a positive genuine mean. The underlying wave/geometry research is preserved; no new spectral implication is claimed.
