# A spacing bound for every flat floor

This is a derivation for the finite, constant-speed model in this directory. It assumes damping coefficient one, the velocity load on the constant outlet channel, the strict mode gate and a positive common scale. It makes no claim about nonflat guides or Riemann zeros beyond the supplied target list.

Let the floor height be constant, so the depth satisfies \(4.6\le D\le 5.45\). The first eight **accepted** frequencies satisfy

\[
\frac{f_8}{f_1}< R=\frac{17\pi}{4.6\cdot5}=2.32204674\ldots .
\]

The target ratio is 3.06529. The flat guide supplies too many accepted resonances at low frequencies for the calibration to fix this.

## Eight disjoint regions containing accepted poles

Use a time factor \(e^{zt}\). An axial eigenfunction has spatial profile \(\cosh(r(y-b))\) where \(r^2=z(z+1)\). The bottom condition is automatic. The outlet condition gives
\[
r\sinh(Dr)+z\cosh(Dr)=0,
\qquad e^{2Dr}=\frac{r-z}{r+z}=\frac{z}{(r+z)^2}.
\]
Only the axial modes are needed for the bound. In a flat guide, higher horizontal modes have zero top trace and decay exactly 0.5 when oscillating.

For each integer \(n=10,\ldots,17\), take the closed rectangle of complex numbers \(r=-p+iq\) given by

\[
0.15\le p\le0.60,\qquad
(n-1/2)\pi/D\le q\le n\pi/D .
\]

On this rectangle define \(w=\sqrt{r^2+1/4}\) with positive imaginary part, \(z=w-1/2\), and
\[
F_n(r)=\frac{\operatorname{Log}(z/(r+z)^2)+2\pi i n}{2D},
\]
with the principal logarithm. This is a continuous map into the same rectangle, as follows.

1. Here \(5.47<q<11.62\). The square root is continuous in quadrant II since \(\operatorname{Im}(r^2+1/4)=-2pq<0\). We have \(w-r=1/[4(w+r)]\), so \(|w-r|<0.046\). Also \(\operatorname{Im}(w-r)<0\). Thus \(5<\operatorname{Im} z<q\) and \(0.604<-\operatorname{Re}z<1.146\).
2. Both \(z\) and \(r+z\) have arguments strictly between \(\pi/2\) and \(3\pi/4\). Hence \(\arg z-2\arg(r+z)\) lies strictly between \(-\pi\) and \(-\pi/4\). The logarithm stays off its cut and \(\operatorname{Im} F_n\) lies inside the required interval.
3. Since \(5.47<|r|<12\) and \(|z-r|<0.546\), the triangle inequality gives \(4.9<|z|<12.6\) and \(10.39<|r+z|<24.6\). Therefore
\[
0.15<\frac{\log(10.39^2/12.6)}{10.9}
< -\operatorname{Re} F_n
<\frac{\log(24.6^2/4.9)}{9.2}<0.60 .
\]

By the Brouwer fixed point theorem each rectangle contains a fixed point. Exponentiating the fixed point equation gives the outlet equation. Distinct rectangles yield distinct poles because \(r^2=z(z+1)\) specifies only one \(r\) with positive imaginary part. Each of these eight poles clears both acceptance gates and has \(\operatorname{Im} z<17\pi/4.6\). Extra accepted poles can only decrease the upper bound on the eighth frequency. The first accepted imaginary part exceeds 5, proving the claimed ratio bound.

## Consequence for the errors

For targets \(y_j\), predictions \(f_j\) and errors \(e_j=f_j-y_j\), we have \(R e_1-e_8>y_8-Ry_1>0\). Cauchy–Schwarz gives

\[
\operatorname{RMS}(e_1,\ldots,e_8)>
\frac{y_8-Ry_1}{\sqrt{8(1+R^2)}}=734.5647\ldots\text{ Hz}.
\]

The inequality is deliberately conservative. It uses just two targets, no numerical pole solver and no assumption that the flat-height sweep found the global best fit.
