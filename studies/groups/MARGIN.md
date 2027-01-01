# Why integer groups can survive a bandwidth limit

This is a statement about an ideal **uniform lattice**. It applies to every binary sequence. The actual logarithms of integers are unevenly spaced. The proof below does not bound the extra error from that change in coordinates, a truncated explicit formula, inaccurate tones or measured data.

## Statement

Write a symmetric integer stencil from its center outward, so the entry at offset $-j$ equals the entry at $j$. Let $H(\theta)=\sum_{j=-r}^r h_j e^{ij\theta}$. Keep frequencies through angle $b$ with a taper of width $d$, in radians per lattice step. For $|\theta|\le\pi$ set

$$
L(\theta)=x^3(10-15x+6x^2),\qquad x=\max(0,\min(1,(b-|\theta|)/d)).
$$

Let $g$ be the Fourier coefficients of $HL$. For any sequence $0\le a_n\le1$, the error in the smoothed group $(g*a)_n$ relative to the target $(h*a)_n$ is bounded by the fourth column below. All inequalities are strict.

| Stencil from center outward | b | d | Error below | Additional error allowed |
|---|---:|---:|---:|---:|
| 6, 5, 3, 1 | 1.7 | 0.21 | 0.415 | 0.085 |
| 40, 37, 29, 19, 10, 4, 1 | 1.4 | 0.15 | 0.345 | 0.155 |
| 6, 5, 3, 1 | 1.8 | 0.31 | 0.400 | 0.100 |

For binary inputs the target is integral, so rounding recovers it even with additional absolute error up to the last column. If a known fractional contribution is present in the target, subtract that contribution before rounding. The outer weight is one, so a known group and the preceding $2r$ bits determine the last bit. This needs initial data. For instance, the two alternating binary sequences give identical groups here because $H(\pi)=0$.

The stencils can be obtained by setting $y=2\cos\theta$. The first is $y(y+1)(y+2)$, and the second is $R(R-1)$ with $R=y^2(y+2)$. These integer polynomials suppress the part of the spectrum near $\pi$.

## Proof and arithmetic check

The residual coefficients $e=h-g$ sum to zero because $L(0)=1$. Absolute summability follows from the tail bound below. Subtracting ½ from every input leaves the residual unchanged, hence $|(e*a)_n|\le\|e\|_1/2$. This worst-case bound is sharp on the binary lattice by choosing bits according to the signs of the residual coefficients.

Put $A=b-d$ and $K_j=\int_0^\pi L(\theta)\cos(j\theta)\,d\theta$. Then $K_0=b-d/2$. Integration by parts on the transition gives $K_j=j^{-1}\int_0^1 30u^2(1-u)^2\sin(j(A+du))\,du$. Integrating the quartic yields, for $j>0$,

$$
K_j=\left(\frac{60}{j^4d^3}-\frac{720}{j^6d^5}\right)(\cos(jb)-\cos(jA))
-\frac{360}{j^5d^4}(\sin(jb)+\sin(jA)).
$$

The finite sum uses $\pi e_j=\pi h_j-\sum_{k=-r}^r h_k K_{|j-k|}$ for $|j|\le N=2048$. For the rest, use the triangle inequality, bound each sine or cosine by one, and compare the sums of inverse powers with integrals. With $z=d(N-r)$,

$$
\pi\sum_{|j|>N}|e_j|\le 2\|h\|_1\left(40z^{-3}+180z^{-4}+288z^{-5}\right).
$$

[margin.py](margin.py) verifies $\|e\|_1<0.83,0.69,0.80$ respectively, using only integers and rational numbers. Run `python -B margin.py --check` to test the inequalities or omit the flag to print numerical estimates.

For reproducibility, the scale is $S=10^{36}$. The script bounds π within $2/S$ by Machin's identity and alternating series. It approximates each initial unit complex exponential using degree 66 Taylor series with remainder below $1/S$ per component, then floors each scaled component. The resulting complex error is below $3/S$. Repeated fixed-point multiplication gives error below $8j/S$ at step $j$ by induction, since rounding costs at most $2/S$ and $24j<S$. Thus the error in each scaled $K_j$, including one final floor, is at most $1+16(60/d^3+360/d^4+720/d^5)$. The code propagates this bound through the absolute sum and adds the analytic tail before comparing to the stated rational limits.
