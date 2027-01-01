# How precisely must we place a second sensor?

The simulated ring has a mirror symmetry. A reading at 120° normally equals one at 240°. This suggests a way to get the benefits of three positions with two detectors. Place one at the pulse source and one at 120°, weighting the second reading twice. **This configuration removed simultaneous 1% amplitude errors in the first two cosine modes.** It proved much more sensitive to position than to a small gain error.

This is an exploratory extension of the [blind test](plan.md). We kept the original two time filters, grid A, the same scoring code and the same 0.001 tolerance. The detector reads simulated complex fields at both angles. It gets no reference positions. All comparisons with the [independent reference](reference_notes.md) occur afterward.

## Measurements

We applied a constant +1% amplitude change to cosine modes 1 and 2 together except in the mode 3 control, where only mode 3 changed. The position and gain offsets affect the entire second recording. The sine control adds a mode of amplitude 0.01 relative to one nominal cosine mode, with the same time dependence as mode 1.

| Case | Additional change | Matches of 6,147 | Higher band of 5,147 | Worst distance over full band |
|---|---|---:|---:|---:|
| fold12 | Exact geometry | 6,147 | 5,147 | 3.69 × 10⁻¹² |
| fold3 | Mode 3 alone | 546 | 536 | 0.0203 |
| fold6 | +0.000001 radian | 5,454 | 4,456 | 0.00785 |
| fold5 | +0.00001 radian | 791 | 264 | 0.0669 |
| fold4 | +0.0001 radian | 6 | 0 | 0.346 |
| foldgain | +0.01% gain | 6,147 | 5,147 | 0.00000205 |
| foldsine | Sine component | 541 | 531 | 0.0391 |

Heights run from 10 to 6,500. The higher band starts at 1,420. Worst distance measures each reference to its nearest accepted candidate, then takes the maximum. Both time mixtures agreed on every interior candidate, including those too far from any reference. Each run retained 6,147 candidates except the sine control, which retained 6,148. The two weightings cannot diagnose every error shared by the original field. An unmatched detection can be a displaced zero. These are deterministic stress tests with no added random noise.

## Why one probe can do double duty

Let the constant spatial mode be removed and write the field at angle θ as

$$ H_{\theta}(t) = 2\sum_{n\ge 1} a_n\cos(n\theta)\exp(-Dn^2t). $$

The isolated pulse has all coefficients equal to one. Set the physical sampling time to t/9 to undo the faster evolution of the surviving modes. For every integer n, the factor below is one when n is divisible by three and zero otherwise.

$$ \frac{1+2\cos(2\pi n/3)}{3}. $$

Consequently

$$ \frac{H_0(t/9)+2H_{2\pi/3}(t/9)}{3} = 2\sum_{m\ge1}a_{3m}\exp(-Dm^2t). $$

This erases even large errors in the first two cosine modes. An error in mode 3 becomes an error in the first surviving mode. Independent sine terms break the mirror symmetry and can pass through.

More generally, with d angles including the source choose q = 2d − 1, angles 2πj/q for j from 0 through d − 1, weight 1/q at the source and 2/q elsewhere. The weighted sum keeps exactly the modes divisible by q. It cancels the first 2d − 2 cosine modes, the most possible for a fixed normalized linear combination of d point readings including the source. Indeed, if it canceled even the first 2d − 1, its average of every polynomial of degree at most 2d − 1 in x = cos θ would equal the uniform angular average. But the following polynomial vanishes at every detector and has strictly positive integral.

$$ (1-x)\prod_{j=1}^{d-1}(x-x_j)^2,\qquad x_j=\cos\theta_j. $$

These are the classical Gauss–Radau nodes and weights for the first Chebyshev weight, after normalization. See [Milovanović and Joksimović, equation (2.5)](https://www.mi.sanu.ac.rs/~gvm/radovi/rad5-Bilten39n.pdf). The argument requires the source to be among the probes and the angular field to contain cosine modes only.

## Why angle and gain are different

For insight, return to the fault-free field. Strip out the common Mellin gamma factor and the two time filters. Write s for the complex scan coordinate and δ for the angular offset of the second probe. The remaining response is

$$ A(s,\delta)=3^{s-1}\left[\zeta(s)+2\sum_{n\ge1}\cos(n(2\pi/3+\delta))n^{-s}\right]. $$

The cosine series is the symmetric combination of two [periodic zeta functions](https://dlmf.nist.gov/25.13). At δ = 0 the response is ζ(s). Changing the second gain by a fraction g at this exact angle gives the product

$$ \left[1+g(1-3^{s-1})\right]\zeta(s). $$

This preserves the ideal zeta zeros. With the injected mode 1 and 2 faults there is also a residual proportional to g times the fault size.

For an angular shift, differentiate first in the absolutely convergent region Re s > 2 and then continue analytically. The derivative follows from the sine values at multiples of 120°. Write χ₃ for the character taking values 0, 1, −1 on residues 0, 1, 2 modulo three.

$$ \partial_\delta A(s,0)=-\sqrt{3}\,3^{s-1}L(s-1,\chi_3). $$

On the halfway line s = ½ + iT, the [Dirichlet L-function reflection formula](https://dlmf.nist.gov/25.15#E5) for the odd primitive character gives

$$ |\partial_\delta A(1/2+iT,0)|=\frac{3}{2\pi}\sqrt{T^2+1/4}\,|L(3/2-iT,\chi_3)|. $$

The last factor is bounded above and away from zero by absolute convergence of the Euler product at real part 3/2. **The normalized signal's sensitivity to angular error grows linearly with height, up to bounded factors.** At a simple zeta zero the first-order position shift also involves division by the local zeta derivative. This calculation alone cannot predict how many crossings pass a tolerance. The simulation additionally includes the two small mode faults, finite windows, and discrete sampling.

## Reproduce

Run from this directory with the repository dependencies. Pass case names after the output directory to run a subset. In the run metadata, mode code 12 denotes modes 1 and 2 together. The gain field refers to the second probe only. The tag identifies the angular offset or sine perturbation. No random draws are used.

~~~sh
python -B folded.py folded_output
python -B score.py folded_output
~~~

The following optional check compares a centered angular difference of the simulated field against the derivative formula at six fixed heights. It uses the relation between Dirichlet L and Hurwitz zeta solely for a separate check. The largest relative magnitude discrepancy in our run was below 2 × 10⁻⁸.

~~~python
from detector import samples, field, PI, D, np
from scipy.special import loggamma
from mpmath import mp
mp.dps = 30
x = samples('A')
delta = 1e-7
x3 = x - np.log(3)
s = .5 + 1j*np.array([20., 480., 1400., 3500., 6100., 6499.])
f = (field(x3, 2*PI/3+delta)-field(x3, 2*PI/3-delta))/(3*delta)
a = (x[1]-x[0])*(np.exp(s[:,None]*x) @ f)/np.exp(loggamma(s/2)-s/2*np.log(PI*D))
for z, r in zip(s, a):
    w = mp.mpc(2-z)
    L = 3**(-w)*(mp.zeta(w,mp.mpf(1)/3)-mp.zeta(w,mp.mpf(2)/3))
    target = 3/(2*PI)*np.hypot(z.imag,.5)*float(abs(L))
    print(z.imag, abs(abs(r)/target-1))
~~~

## Put the third detector back

A further exploratory test used the actual three locations 0°, 120° and 240° with equal weights. The same two 1% mode errors were present and only the two side detectors moved. At a common signed angular offset δ the angular coefficient becomes

$$
\frac{1+\cos(n(2\pi/3+\delta))+\cos(n(4\pi/3+\delta))}{3}
=\frac{1+2\cos(2\pi n/3)\cos(n\delta)}{3}.
$$

The first derivative at zero vanishes mode by mode. With opposite signed offsets the two side readings coincide, recreating the displaced two-detector measurement. This is a consequence of symmetry. It depends on the two side sensors moving together relative to the source.

| Offset of first side sensor | Two positions | Three positions, same shift |
|---|---:|---:|
| 0.000001 rad | 5,454 | 6,147 |
| 0.00001 rad | 791 | 6,147 |
| 0.0001 rad | 6 | 1,556 |

At 0.00001 radians, opposing offsets gave 791 matches. Reducing the second shift to 90% of the first gave 6,026. The maximum reference distance at equal shifts rose from about 0.00000771 to 0.000784 as the offset grew from one to ten microradians. In this small range, a tenfold offset caused about a hundredfold increase in error. The gain from symmetry is real in the model and highly dependent on fixture geometry. It does not establish a physical placement tolerance. See [triangle.py](triangle.py) and the corresponding tri, split and skew cases in [results.csv](results.csv).
