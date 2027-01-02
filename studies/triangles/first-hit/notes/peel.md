# Removing the degree restriction for corners

The preceding elementary version required $(d+1)\eta<1$. We improve the argument for the balanced ranges of the application. Keep the notation of the coefficient lemmas and take
$$
 0<\eta<1/3,\qquad M,N\gg S^{1/3},\qquad MN\asymp S .
$$
Under the other hypotheses of §4 the conclusion (P) holds for **any fixed degree** $d$. The coefficient bound (C) for all degrees simultaneously is no longer needed.

## 1. Two degrees at a time

Proceed by induction on the degree. Degree one follows from the earlier result. At degree $d\ge2$ perform the descending calculation in §4.1 **only for the top two degrees** $d,d-1$. This is valid since
$$
 \frac{U^{d+1}}{M^{d-1} N}\ll
 S^{(d+1)(\eta-1/3)}.
$$
Indeed $M^{d-1}N\asymp SM^{d-2}$. Write $P'=qP-P_{\rm int}$ for the resulting scaled polynomial. All coefficients in its two highest homogeneous parts are $\ll BU^{d+1}/S^j$ at their respective degrees $j=d,d-1$. Consequently every mixed derivative of orders $d-1$ in $u$ and 1 in $v$ has absolute size $o(1)$ at lattice points on a good box. Its distance bound becomes an absolute bound
$$
 \ll B I^{-(d-1)}K^{-1}.
$$
The same holds throughout the enlarged real box by Taylor expansion. For higher derivatives used in that expansion, terms of degree below $d-1$ still vanish and the same no-winding argument applies, with an additional inverse side length for each derivative in the smoothness bound.

Take one good pair of boxes and fix a nonzero $v_0$ in the second. At $u=c/v_0$ the product equals $c$, and the first box enlarged by $O(B)$ reaches that point. For $e=1,i$,
$$
 E_e P'(uv_0)= D_v P'(uv)[e v_0]\big|_{v=v_0}.
$$
Apply $d-1$ derivatives in $u$ and invert the real similarity of scale $|v_0|$ to pass to $w=uv_0$. This gives
$$
 |D^{d-1} E_e P'(c)|\ll
 B\,N^{-(d-2)} I^{-(d-1)}K^{-1}\ll B U^d/S^{d-1}.
$$
Thus we know both logarithmic directions to one better power of $U$ than the original size estimate.

## 2. What the two directions force

Expand at $w=c$ in the complex coordinate $z=(w-c)/c$,
$$
 P'(c(1+z))=\sum_{a+b\le d} p_{ab} z^a\bar z^b.
$$
The two top levels have coefficients $O(B U^{d+1})$. The operators $(1+z)\partial_z$ and $(1+\bar z)\partial_{\bar z}$ are fixed complex linear combinations of $E_1,E_i$. By §1 the degree $d-1$ part of either applied to this polynomial has coefficients $O(B U^d)$. For $a+b=d-1$ we have
$$
 (a+1)p_{a+1,b}+a p_{ab}=O(B U^d),\qquad
 (b+1)p_{a,b+1}+b p_{ab}=O(B U^d).
$$
Starting at $a=0$ the first relation gives $p_{1,d-1}=O(BU^d)$. For $a=1,\ldots,d-2$ the second relation then bounds $p_{a,d-1-a}$ and the first bounds $p_{a+1,d-1-a}$ by the same order. This accounts for every mixed coefficient of degree $d$.

The remaining pure coefficients are conjugates. Choose a complex number $\alpha$, $|\alpha|\le B U^{d+1}$, so the degree-$d$ Taylor part of $\Re(\alpha\log(1+z))$ equals $p_{d0}z^d+p_{0d}\bar z^d$. This is possible since the coefficient of $z^d$ in $\log(1+z)$ is $(-1)^{d-1}/d$. Subtract that real logarithm's Taylor polynomial through degree $d$ and also the mixed degree-$d$ polynomial. The result is a polynomial of degree $\le d-1$.

## 3. Passing to the next degree

On the original box the removed mixed polynomial is bounded by $B$ and its gradient in $w$ by $B/R$. The Taylor remainder of the logarithm has the same bounds, by $|z|\ll1/U$. On each good product box the mixed polynomial and remainder after composition with $uv$ have all derivatives of fixed order bounded by $B$ in the coordinates rescaled by $I,K$. Indeed $z=O(B/U)$, its positive rescaled derivatives are $O(B/U)$, and the logarithm remainder starts with degree $d+1$. The convergent power series gives these estimates on enlargements by any fixed power of $B$ as well.

The exact logarithm of $uv/c$ near 1 has identically zero corner, since the log separates in the two factors on each such box. This can also be seen by exponentiating the corner and using its small absolute size to remove any multiple of $2\pi i$. Hence the corner of the removed **polynomial** has normalized real derivatives bounded by $B$, which suffices for its coefficient bounds by Taylor expansion. To apply the induction hypothesis use the resulting lower-degree polynomial divided by $q$. It is the original $P$ minus an integer polynomial divided by $q$ and the two removed polynomials divided by $q$. Its corner therefore has the required smoothness after common multiplication. This division before induction avoids extracting roots of periodic functions.

Combine the induction conclusion with the removed logarithm and absorb the mixed part and Taylor error into the smooth phase. Round the total angular parameter to an integer, changing the remaining gradient by $O(1/S)$. The total parameters are $\ll BU^{d+1}$, as claimed. The reduction repeats at most $d-1$ times.
