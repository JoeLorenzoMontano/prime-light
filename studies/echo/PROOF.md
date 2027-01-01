# Five time scales for a ring measurement

## Separating a signal from its filter

A detector can create extra zeros when it combines copies of the same wave. We ask how many time scales one source detector needs to cancel two background terms, preserve reflection symmetry and avoid adding any zeros on the closed critical strip, apart from the two required endpoint cancellations.

**Result.** Five distinct scales are necessary and sufficient for a finite real linear combination with those properties. At the minimum, the complete family consists of two symmetric contributions with the same sign and an irrational ratio of logarithmic spacings. A concrete design uses one return signal H and five times.

$$ G(t)=7H(t)-H(t/4)-2H(4t)-H(t/9)-3H(9t). $$

**Scope.** Five counts time scales per output sample. A full scan still needs a record of the evolving field. The minimum does not apply to arbitrary spatial sensors, recursive filters or asymmetric measurements. This is a result about the measurement multiplier. It gives no restriction on where the zeros of the Riemann zeta function can lie.

### What the simulation saw

A search over both coordinates found 1,000 interior zeros in the height range from 10 to 1,420. All agreed with the earlier reference list. A symmetric three-scale measurement also gave 310 zeros on the two edges. The five-scale measurement removed those 310 while keeping the 1,000 interior matches.

<!-- chart -->

### Interpretation

We derived the classification below from standard transform and complex analysis methods. A targeted literature search found closely related techniques. It did not establish publication priority for this precise statement. This note is a draft for mathematical review.

<!-- page -->
## What the ring measures

Let H be the field at the source of an impulse on a unit circle, with the constant spatial mode subtracted. A complex coefficient D with positive real part describes decay and rotation of the two measured components. Time and angle are dimensionless.

$$ H(t)=2\sum_{n=1}^{\infty}e^{-Dn^2 t}, \qquad \Re D>0. $$

For the transform with weight t raised to s/2 and measure dt/t, integration term by term gives the following identity for real part of s greater than one. Use the principal logarithm for D.

$$ \mathcal{M}H(s)=2D^{-s/2}\Gamma(s/2)\zeta(s). $$

Combine real multiples of H evaluated at rescaled times. A change of variable separates the sensor design from the arithmetic.

$$ G(t)=\sum_j c_j H(t/e^{2\ell_j}),\qquad M(s)=\sum_j c_j e^{\ell_j s},\qquad \mathcal{M}G=M\,\mathcal{M}H. $$

At small times the Gaussian summation formula gives the two leading terms below. The remainder decays exponentially in reciprocal time for fixed D. At late times H decays exponentially.

$$ H(t)=\sqrt{\frac{\pi}{Dt}}-1+O(t^{-1/2}e^{-\delta/t}), \qquad \delta>0. $$

Thus M(0) = M(1) = 0 cancels both background terms. The transformed combination extends to an entire function. Its multiplier cancels the simple poles of the completed zeta expression at 0 and 1. A simple multiplier zero at either endpoint leaves a finite, nonzero product there.

### Design assumptions

Combine identical scales and remove zero coefficients. All remaining coefficients and log scales are real. We allow a common change of time units. After such a change, require exact symmetry and no multiplier zeros in the closed strip except simple zeros at 0 and 1.

$$ P(s)=e^{-cs}M(s),\qquad c\in\mathbb{R},\qquad P(s)=P(1-s). $$

The common factor has no zeros. Center the strip by writing z = s − ½. The symmetry says that the centered sum is even in z. On the center line its values are real. This symmetry is a design requirement for the classification. The separate two-dimensional numerical search used no prescribed horizontal zero coordinate.

<!-- page -->
## Why five is the minimum

**Claim.** Under the stated assumptions the minimum support is five. Every five-term solution, after centering and an overall choice of sign, has the form

$$ P(1/2+z)=A H_u(z)+B H_v(z),\qquad H_d(z)=\cosh(d/2)-\cosh(dz), $$
$$ A,B>0,\qquad u,v>0,\qquad u/v\notin\mathbb{Q}. $$

### 1. The central scale is necessary

Distinct real exponentials are linearly independent, for example by the Vandermonde system of their derivatives at zero. Evenness therefore pairs each positive exponent with its negative and forces equal centered coefficients. Without the zero exponent, the value on z = it would be a nonzero sum of cosines of distinct positive frequencies.

That sum has long-time mean zero and mean square equal to half the sum of the squared coefficients. If it never vanished it could be made strictly positive by an overall sign change. Bounded by C, the sum f would then satisfy f² ≤ Cf. Taking means contradicts the positive mean square. Thus the central scale must occur.

### 2. One pair is insufficient

A central term alone cannot vanish at the endpoints. A central term with one pair must be a nonzero multiple of H with spacing d. It has extra zeros at both edges at heights 2πm/d for every nonzero integer m. Only odd support sizes are possible once the center is present. At least five terms are needed.

### 3. Two pairs suffice

With two pairs the endpoint condition fixes the constant, giving the form in the claim. Commensurate spacings repeat the endpoint zeros. For positive coefficients the real part of each contribution is strictly positive in the interior and nonnegative on either edge.

$$ \Re H_d(x+it)=\cosh(d/2)-\cosh(dx)\cos(dt). $$

On an edge, both phases must be multiples of 2π for the sum to vanish. Irrational spacing ratio allows this only at height zero. The derivatives at the two endpoints are nonzero because the contributions have matching signs. This proves sufficiency. Taking u = log 2, v = log 3 and coefficients twice the square roots of 2 and 3 gives the opening example. Their ratio of spacings is irrational by unique factorization.

<!-- page -->
## Why the signs matter

### 4. Opposite signs force an interior zero

Orient the nonvanishing center line so its value is positive. If the pair coefficients have opposite signs, relabel them so A is positive and B negative. For an irrational ratio choose a sequence of vertical shifts for which the first phase tends to 1 and the second to −1. For instance, take shifts 2πm/u and use the density of irrational rotations. The shifted centered sums converge uniformly on compact sets to

$$ Q(z)=A H_u(z)+B\big(\cosh(v/2)+\cosh(vz)\big). $$

The limit satisfies Q(0) ≥ 0 since every translated center value was positive. Yet Q(½) = 2B cosh(v/2) is negative. The continuous real function Q has a zero in [0, ½), including the possibility of zero itself. Since Q is nonconstant, a sufficiently small circle around that zero lies in the open strip and contains no zero on its circumference. Rouché's theorem forces zeros of the translated sums inside that circle. Translation preserves the strip, a contradiction. This completes the classification.

### A more general case

If all positive spacings are rationally independent, the same sign condition is necessary for any number of pairs. Kronecker's approximation theorem lets the phases tend to 1 on the positive coefficients and −1 on the negative coefficients simultaneously. The same argument at 0 and ½ applies. For sufficiency, positive weights with even one irrational pair of spacings already prevent a nonzero common edge period.

### What changes without symmetry?

Three time scales can suffice. Take the asymmetric multiplier below. It corresponds to 2H(t/4) − H(t) − H(t/9).

$$ M(s)=2\cdot 2^s-1-3^s. $$

For 0 < x < 1, strict concavity of the function raising a positive number to x gives 2·2ˣ > 1 + 3ˣ. The triangle inequality excludes interior zeros. On either edge, equality requires both phases from 2 and 3 to equal 1, forcing height zero. The derivatives at 0 and 1 are nonzero. Two distinct terms cannot meet both background equations. Thus three is the minimum without symmetry. If the edges are ignored, the symmetric three-term filter also suffices for the open strip.

<!-- page -->
## How close can a false zero get?

Absence of an exact edge zero does not imply a fixed margin. With irrationally related spacings, the phases can return arbitrarily close to simultaneous alignment. An explicit bound helps on a finite band.

For the two positive contributions in the classification, set r = v/u. Take m and n to be the nearest integers to ut/(2π) and vt/(2π). Write a = ut/(2π) − m and b = vt/(2π) − n. For real part of z between −½ and ½, each real contribution is at least its coefficient times one minus the cosine of its phase. Use the elementary inequality below.

$$ 1-\cos(2\pi a)\geq 8a^2\quad (|a|\leq 1/2). $$

Since ra − b = n − rm, weighted Cauchy–Schwarz gives

$$ |P(1/2+z)|\geq\Re P(1/2+z)\geq \frac{8(n-rm)^2}{r^2/A+1/B}. $$

For u = log 2 and heights from 10 to 1,420, m ranges from 1 to 157. Minimize the bound over these integers with n the nearest integer to rm. For each scale k use the unnormalized multiplier 1 + k − kˢ − k¹⁻ˢ, so A and B are twice the respective square roots. The bound applies to the multiplier alone. It is not a guarantee on detector noise.

<!-- margin -->

### A tradeoff outside the design band

Choosing r = (251 + √2/100000)/158 nearly maximizes the minimum rounding distance for the first 157 multiples. The 158 points 0, r, …, 157r modulo one have a pair separated by at most 1/158. The rational ratio 251/158 achieves this spacing but repeats exactly at the next multiple. The small irrational perturbation avoids exact recurrence yet leaves a near miss.

At height 1,432.226 the tuned filter has a computed zero about 1.25 billionths beyond the edge. For the original scales 2 and 3, the near return at height 480.417 has a computed zero about 0.0000570 beyond the edge. These are numerical approximations of filter zeros, unrelated to a new zeta zero.

<!-- page -->
## A second check from the same recording

Combine the same five time scales twice, doubling the weight on the contribution from 3 the second time. In the ideal model the two transforms have exactly the nontrivial zeta zeros in common, including multiplicity, throughout the complex plane.

$$ F_k=(1-k^s)(1-k^{1-s}),\qquad M_1=F_2+F_3,\qquad M_2=F_2+2F_3. $$

Any common multiplier zero would force both factors F₂ and F₃ to vanish. Their only common zeros are 0 and 1 by the irrational ratio of log 2 and log 3. Each multiplier vanishes simply at each endpoint. Write the result in terms of the standard entire Riemann xi function.

$$ \xi(s)=\frac{1}{2}s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s),\qquad \mathcal{M}G_j(s)=4(\pi/D)^{s/2}\xi(s)\frac{M_j(s)}{s(s-1)}. $$

The two quotients extend to entire functions with disjoint zero sets. The exponential prefactor never vanishes. Both multipliers are nonzero in the open strip, so each transform preserves the order of every xi zero. This identity makes no assumption about their horizontal positions.

### A local test with calibration errors

We selected the two exterior crossings near height 480.417 and the two neighboring interior crossings. Each of five readings received a separate, constant gain error, shared across both weight settings. At 0.01% RMS gain error we ran 512 trials on each of two grids. We tracked the four known candidates locally and required agreement within 0.001 in the complex plane.

Using the first weighting alone, an exterior crossing moved inside the strip in 858 of 2,048 candidate checks. Requiring agreement across both weightings rejected all 858. Both neighboring interior zeros passed all 2,048 checks. The counts reuse each trial for two candidates of each kind. They only describe these four positions.

### When the cross-check loses resolution

The two clean exterior positions differ by about 0.001785 near height 480.417. Near height 6,028.039 the difference is only 0.0000373. A tolerance of 0.001 would count that second pair as coincident, although both are still outside. These higher positions came from evaluating the multipliers directly. We did not simulate a recording up to that height.

<!-- page -->
## Evidence and limits

### One detector at a fixed angle

For an antipodal observation, the field has mode weights (−1)ⁿ. Subtract the reading at four times the original time. Splitting into even and odd modes gives the multiplier below, relative to the source transform defined earlier.

$$ (2^{1-s}-1)(1-2^{-s})=2^{-s}(3-2^s-2^{1-s}). $$

This gives the same zeros as the three-scale source filter. A separate detector at one third of the circumference, with time ratio 9, gives the analogous expression with 3 and an overall factor of ½. These are different observation positions from the source used in the minimum theorem.

We searched for phase winding on a two-dimensional mesh and refined the crossings. Both positions gave all 1,000 reference matches within 0.00001, including a second test with a 37% change in the time rate. The detector at one third gave 494 edge crossings. Moving the antipodal detector by 0.037 radians gave zero reference matches at that tolerance. Finite numerical scans cannot certify completeness.

### Interpreting the half

Independently, we varied the exponential weight on the log-time record to maximize its overlap with a shifted, conjugate reflection. Both clean records gave 0.5 to at least ten decimal places. The model already specifies quadratic dispersion and the coordinate u = ½ log t. This measured symmetry is consistent with the classical theta transformation. It does not prove the Riemann hypothesis.

### Sources and reproducibility

The classical ingredients are the Jacobi theta Mellin identities, the Müntz summation framework and the theory of almost periodic exponential sums. The links below give background. They do not establish priority for the classification in this note.

<!-- sources -->

- [NIST DLMF §20.10, Jacobi theta integrals](https://dlmf.nist.gov/20.10)
- [NIST DLMF §25.4, reflection formulas](https://dlmf.nist.gov/25.4) and [§25.10, zeta zeros](https://dlmf.nist.gov/25.10)
- [Albeverio and Cebulla, Müntz formula, Propositions 2.4 and 2.7](https://webdoc.sub.gwdg.de/ebook/serien/e/sfb611/237.pdf)
- [Moreno, The zeros of exponential polynomials (I)](https://www.numdam.org/item/CM_1973__26_1_69_0.pdf)
- [Lapidus and van Frankenhuysen, nonlattice recurrences, Section 7](https://www.its.caltech.edu/~matilde/FractalStrings.pdf)
- [Prime Light measurements, controls and reproduction instructions](README.md) · [Finite-band estimates](guard.csv)
