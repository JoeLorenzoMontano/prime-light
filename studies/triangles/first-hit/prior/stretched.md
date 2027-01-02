# Ten genuine prime readings at a smaller radius

**Research draft.** We use the bound for the Siegel model in [Wataru Kai, v5, Theorem 9.1](https://arxiv.org/pdf/2306.16983v5#page=37) before discarding a possible exceptional character. This permits a radius smaller than $S/(\log S)^D$ for every fixed $D$. It is still larger than every $S^{1-\eta}$ for fixed $\eta>0$. The argument does not reach polylogarithmic radii.

## 1. Statement

Write $\delta=\sqrt{-3}$, $\mathcal R=\mathbb Z[\delta]$, $\mathcal O=\mathbb Z[(1+\delta)/2]$, $N(u)=|u|^2$ and $\ell=\log S$. For each prime $h\equiv 1\bmod 6$ in $S^2<h\le4S^2$, use the unique positive representation $H=c+d\delta$ in $\mathcal R$ with $N(H)=h$. Put
$$
 \mathcal P=\{(1,\pm1),(5,\pm1),(5,\pm3),(25,\pm1),(25,\pm3)\},
 \qquad E_i=mZ+r\delta H\quad(i=(m,r)\in\mathcal P).
$$
Let $B_R$ consist of $Z=a+b\delta\in\mathcal R$ with $0<a\le R$ and $|b|\le R$, and let $n_R=|B_R|$. Count as $X_R(h)$ the starts for which the ten norms $N(E_i)$ are distinct primes above 7 and different from $h$. Write
$$
 T_R(h)=\frac1{n_R}\sum_{Z\in B_R}\prod_{i\in\mathcal P}\Lambda_K(E_i),
 \qquad D_h=(\log(3h))^6(\log(27h))^4 .
$$
Here $\Lambda_K(z)$ is the von Mangoldt weight of the ideal $(z)$ in $\mathcal O$, taking value zero at $z=0$. Use
$$
 C=\rho^{-10}\prod_p t_p^{10}v_p,\quad
 \rho=\frac{\pi}{3\sqrt3},\quad
 t_p=\frac{p^2}{|(\mathcal O/p\mathcal O)^\times|},
$$
where $v_p$ is the fraction of $Z\bmod p\mathcal R$ avoiding all zero norms modulo $p$ at $H=1$.

There exists a fixed $\gamma\in(0,1)$ such that for every fixed $A>0$, outside a proportion $O_A(\ell^{-A})$ of these prime scales, **simultaneously** for
$$
 S\exp(-\ell^\gamma)\le R\le S/100,
$$
we have
$$
 T_R(h)=C+O_A(\ell^{-A}),\qquad
 \frac{D_h X_R(h)}{n_R}
 = C+O_A\!\left(\ell^{-A}+\frac{R}{S\ell}\right).
 \tag{1}
$$
The second formula gives genuine prime starts. In particular $X_R(h)>0$ for these scales when $S$ is sufficiently large. Section 5 strengthens the exceptional fraction and gives the integrated count on all translated rectangles of the indicated size. No explicit usable threshold or value of $\gamma$ is asserted.

## 2. Replacing the ten weights while testing the scale arbitrarily

Use the integral basis $1,(1+\delta)/2$ and choose $M=\lceil C_1 S\rceil$ with a fixed sufficiently large $C_1$ so that $H$ and every $E_i$ lie in the coordinate cube $[-M,M]^2$. Put $Q=\exp((\log M)^{1/10})$, $P=\prod_{p<Q}p$ and
$$
 w(z)=\rho^{-1}\left(\prod_{p<Q}t_p\right)
       \mathbf1_{(N(z),P)=1}.
$$
Use $w_*(z)=w(z)(1-\chi(z)N(z)^{\beta-1})$ on its support, zero elsewhere. The correction is omitted in the absence of a Siegel character. By [Kai, §1.2.2 and §§5–6](https://arxiv.org/pdf/2306.16983v5#page=22), the real character on principal ideals has conductor $\mathfrak q$ with $q_0=N\mathfrak q<Q$ and $0<\beta<1$. Its value depends only on the residue of $z$ modulo $q_0\mathcal O$ on the support of $w$. Indeed a real character is trivial at the connected complex place, and $q_0\mathcal O\subseteq\mathfrak q$. Set $q_0=1$ if there is no correction. All weights on the cube are $O(\ell)$ by the elementary bound $t_p\le(1-1/p)^{-2}$ and Mertens' product estimate.

Denote the versions of $T_R$ with $w_*$ and $w$ in all ten positions by $T_R^*$ and $T_R^0$. For some $c>0$ and every $F>0$,
$$
\begin{aligned}
 \mathbb E_h |T_R-T_R^*|
   &\ll (S/R)^2\exp(-\ell^c),\\
 \mathbb E_h |T_R-T_R^0|
   &\ll_F (S/R)^2\ell^{-F}.
\end{aligned} \tag{2}
$$
Here the average is uniform over the specified prime scales, and $1\le R\le S/100$. To prove the bounds, [Kai, Theorem 9.1 and Corollary 9.2](https://arxiv.org/pdf/2306.16983v5#page=37) on the full cube for $s=10$ give respective $U^{11}$ bounds $\exp(-(\log M)^{c_{10,2}})$ and $O_B((\log M)^{-B})$ for the two differences from $\Lambda_K$, for any fixed $B$. We use these estimates as external inputs. Here is the finite-group reduction in this setting.

The eleven maps from the four input coordinates to $\mathcal O$ are $H$ and the ten $E_i$. Every pair has rank four over $\mathbb Q$ jointly. Over $K=\mathbb Q(\delta)$ this follows from nonzero $m$ and distinct $r/m$. Let $\Delta$ be the product of the absolute values of their nonzero joint determinants in the chosen bases. Reduce modulo $q=4M\Delta+1$, so all joint maps are invertible. On $G=(\mathbb Z/q)^4$, $Y=(\mathbb Z/q)^2$, write $\phi_i$ for these reductions. Extend cube functions by zero to $Y$. Their $U^{11}(Y)$ norm is at most their cube norm, since every group cube inside the coordinate cube lifts to an integer cube by the square-face identities and $q>4M$.

For $|f_i|\le1$ and a character $\xi$ of $G$,
$$
 \left|\mathbb E_{x\in G}\xi(x)\prod_{i=1}^{11} f_i(\phi_i x)\right|
 \le\|f_{11}\|_{U^{11}(Y)} .
$$
Indeed, for each $j<11$ take a linear lift $b_j:Y\to G$ with $\phi_j b_j=0$, $\phi_{11} b_j=1_Y$ by joint invertibility. Average over shifts $x\mapsto x+b_j u$ and apply Cauchy–Schwarz in $x$ and all earlier differences. The factor consisting of translates of $f_j$ is shift invariant and bounded by one, so drops out. Expanding the square replaces the remaining product $F$ by $F(x)\overline{F(x+b_j v)}$ with $v$ uniform in $Y$. After ten such operations take one additional difference using $b_1$ and no dropped factor. Two differences kill the character. The final average is $\|f_{11}\|_{U^{11}(Y)}^{2^{11}}$ since $\phi_{11}x$ and all increments are independent uniform elements of $Y$.

Take the function of $H$ to be zero off the selected representatives and equal there to the sign of the difference of the two averages being compared. This is well defined as a function on $Y$ by injectivity on the cube. The representative support forces the original $c,d$ residues uniquely since the coordinate determinant is 2 and $q$ is odd. Restrict $a,b$ to their intervals by Fourier inversion. The sum of absolute normalized coefficients costs $O((\log q)^2)$ by the geometric sum bound for each interval. Telescope the ten weights and put the one difference last in each term. Normalize the ten factors by a common $O(\ell)$ bound. Reversing normalization and finite averaging costs $O(q^4\ell^{12})$ at most. The prime number theorem in the fixed progression gives $\asymp S^2/\ell$ representatives. Divide by this number and $n_R\asymp R^2$, absorb logarithms by decreasing $c$ or increasing $B$, and obtain (2). This argument does not require a restriction on the sign function beyond boundedness.

## 3. A comparison of the two radii at any fixed prime scale

For each $p<Q$ the step $H$ is invertible modulo $p\mathcal R$ since $h>Q$. The substitution $Z=H z$ shows that the fraction passing at $p$ is $v_p$. For $p=2,3$ these fractions are $1/2,2/3$. At $p>3$ the step $z=0$ passes and the failed fraction is $O(1/p)$ by the split or inert field description. Outside finitely many primes the ten excluded roots $-r\delta/m$ are distinct in each field component. Thus $t_p^{10}v_p=1+O(p^{-2})$ and $C>0$.

Take a fixed $\gamma<\min(c,1/10)$ and $R\ge S\exp(-\ell^\gamma)$. We record an elementary uniform residue estimate. A bounded function of $Z$ modulo $q_0\mathcal R$ of absolute value at most $2^{10}$, multiplied by the indicator that all readings pass every $p<Q$, has the same average over $B_R$ as over complete residues modulo $q_0P\mathcal R$, up to $O_B(\ell^{-B})$ for every fixed $B$. The claim also holds with $q_0=1$.

To see this, truncate inclusion–exclusion in the failed rational primes at $J-1$, with $J=\lceil\ell^{1/3}\rceil$. The absolute remainder in the indicator is bounded by the sum of all $J$-fold intersection indicators. Each term through order $J$, including the auxiliary periodic function, has coordinate period at most $q_0 Q^J=S^{o(1)}$ and its box average differs from its complete mean by $O(q_0 Q^J/R)$ by tiling. The number of terms is at most $(J+1)Q^J=S^{o(1)}$. For the remainder bound discard the auxiliary function at cost $2^{10}$. By Chinese remaindering the complete mean of the sum of intersection indicators is at most
$$
 \frac{(\sum_{p<Q}(1-v_p))^J}{J!}
 \le \frac{(O(\log\ell))^J}{J!},
$$
smaller than any inverse power of $\ell$. This proves the estimate. The same proof permits errors multiplied by any fixed power of $\ell$.

Consequently for every such $H$ and $R$ in (1),
$$
 T_R^0=\rho^{-10}\prod_{p<Q} t_p^{10}v_p+O_B(\ell^{-B})
      =C+O_B(\ell^{-B}).
 \tag{3}
$$
For $w_*$ freeze $N(E_i)^{\beta-1}$ at $(3r^2h)^{\beta-1}$. The change is $O(R/S)$ pointwise since $|mZ|\le50R$, $|r\delta H|\ge\sqrt3 S$, and $0<1-\beta<1$. All ten correction factors have absolute value at most two. The change to the product average is $O((R/S)T_R^0)=O(R/S)$. After freezing, the remaining correction product is a bounded function of $Z$ modulo $q_0\mathcal R$, extended by zero on nonunits at the conductor. The residue estimate now gives a number $U(H)$ independent of $R$, namely the complete average of the frozen product including its ten Cramér weights, for which
$$
  T_R^*=U(H)+O(R/S)+O_B(\ell^{-B}).
  \tag{4}
$$

## 4. From one comparison radius to all smaller radii

Given $A>0$, choose $D>A+3$ and $R_0=S/\ell^D$. At $R_0$ both bounds (2) are smaller than every inverse power of $\ell$. By (3), (4) and Markov's inequality, $U(H)=C+O_A(\ell^{-A})$ except on a proportion $O_A(\ell^{-A})$ of scales. Thus throughout the range in (1) below $R_0$, $T_R^*=C+O_A(\ell^{-A})$ on the same good set. At larger radii use (3) directly.

Use a geometric grid with adjacent ratio at most $1+\ell^{-A-2}$ including both endpoints and $R_0$. There are $O_A(\ell^{A+3})$ points. The first bound in (2) is smaller than every inverse power of $\ell$ on the lower range since $\gamma<c$. The second bound is equally sufficient on the upper range by taking $F$ arbitrarily large. Apply Markov's inequality and a union bound on the grid. Between grid points the numerator $n_R T_R$ is nondecreasing and the ratio of adjacent $n_R$ is $1+O(\ell^{-A-2})$. This proves the first part of (1).

For a fixed $H$ each map $Z\mapsto E_i$ is injective. Among $N(E_i)\ll S^2$ only $O(S\log S)$ elements with positive von Mangoldt weight have nonprime rational norm. Indeed their norms are powers $p^j$ with $j\ge2$, each corresponding to at most two prime ideals and at most six generators per ideal power. For two different positions the difference of the norm polynomials in $a,b$ is nonzero of degree at most two. Their quadratic coefficients differ when their $m$ differ, and otherwise their linear terms differ. There are $O(R)$ zeros in the box per pair by slicing. Every $|E_i|\ge\sqrt3|H|-50R>|H|$, so neither $h$ nor small primes occur. All discarded terms together cost $O((S\log S+R)\ell^{10}/n_R)$ in $T_R$, smaller than every inverse log power. Each genuine prime tuple contributes
$$
 \prod_i \log N(E_i)=D_h\left(1+O\!\left(\frac R{S\ell}\right)\right)
$$
because the six positions with $|r|=1$ and the four with $|r|=3$ have central sizes $3h$ and $27h$ respectively. This proves the second assertion.

## 5. A smaller exceptional set and a formula for every translated box

The same analytic inputs give a stronger result. We compare the two models on nearby steps, including composite norms. This avoids needing any distribution theorem for prime steps in large conductor classes.

Keep $0<\gamma<\min(c,1/10)$ as above and put $u=\ell^\gamma$. For every fixed $A>0$, outside a proportion $O_A(e^{-u})$ of eligible prime scales, the following holds **simultaneously** for every axis-parallel rectangle $U\subset[-S/100,S/100]^2$ with both side lengths at least $S e^{-u}$. Use $n_U$ for its integer point count, $T_U(H)$ for the average of the product of ten von Mangoldt weights there and $X_U(H)$ for the count passing the genuine prime tests among all integer points of $U$. In this translated version the rectangle specifies the entire domain, including any points with $a\le0$. Then
$$
\begin{aligned}
 T_U(H)&=C+O_A(\ell^{-A}),\\
 X_U(H)&=C\left(1+O_A(\ell^{-A})\right)
       \int_U\prod_i\frac{1}{\log N(m_i Z+r_i\delta H)}\, da\,db .
\end{aligned}
\tag{5}
$$
As in (1), $H$ is the positive representation of the prime. All norms in this formula exceed $h$. The error concerns the infinite product $C$. This does not justify replacing it by a fixed finite truncation at arbitrary precision. Taking $U$ to be the rectangle defining $B_R$ includes every radius in (1).

### 5.1. A comparison valid for arbitrary step sets

Fix $C_1$ in Section 2 large enough from the outset to cover $S/2<|H'|<3S$ and $|a|,|b|\le S/80$. Use the same $M,Q,P,q_0$ and characters for all the comparisons. For any nonempty lattice rectangle $V$ in that enlarged midpoint region and **any subset** $\mathcal D$ of the lattice steps in the enlarged shell, Section 2 gives
$$
\begin{aligned}
 \sum_{H'\in\mathcal D}|T_V(H')-T^*_V(H')|
   &\ll S^4 e^{-\ell^c}/n_V,\\
 \sum_{H'\in\mathcal D}|T_V(H')-T^0_V(H')|
   &\ll_F S^4\ell^{-F}/n_V
\end{aligned}
\tag{6}
$$
for every fixed $F>0$. Here $T_V^*,T_V^0$ use the two model weights. In fact, put the sign on $\mathcal D$ and zero elsewhere, and omit division by the number of prime steps. A translated interval has the same Fourier bound as before. The exponent $c$ can be taken common to (2) and (6) since the unnormalized estimate is the same.

Section 3's residue estimate also holds on translated rectangles with smaller side at least $S e^{-2u}$. In its proof replace the tiling denominator $R$ by that smaller side, still $S^{1-o(1)}$ or larger. The sole hypothesis on the step needed there is $\gcd(N(H'),P)=1$. Thus $T^0_V(H')=C+O_F(\ell^{-F})$ uniformly on these rectangles for all such steps.

### 5.2. Calibrating a local model using nearby steps

Fix a target prime step $H$ and any midpoint with real coordinates $Z_0$ in $[-S/100,S/100]^2$. Choose $D>A+3$ and set $b_0=S/\ell^D$. Use a reference square $V_0$ of side $b_0$ centered at $Z_0$, and a step square $W_0$ of side $b_0$ centered at $H$, both in coordinate units. They lie inside the enlarged regions for all sufficiently large $S$. In the step square take
$$
 \mathcal D=\{H'\in W_0\cap\mathcal R:\gcd(N(H'),P)=1,\ \chi(H')=\chi(H)\},
$$
with the sign condition omitted if the correction is absent.

We have $|\mathcal D|\gg b_0^2/\ell$. To see this, apply the residue estimate in the step variable, sieving just $N(H')$ and using the sign condition as the bounded periodic function modulo $q_0$. Extend that function by zero on nonunits at the conductor. The failed fraction at $p$ is $O(1/p)$, so exactly the same inclusion-exclusion and tiling bounds hold. On complete residues modulo $q_0P\mathcal R$ the norm test selects the units, since every prime dividing $q_0$ divides $P$, and the inverse of a unit-norm element is its conjugate divided by its norm. Conversely the norm of an invertible residue is invertible. The unit proportion is
$$
 \prod_{p<Q}\Pr_{H'\bmod p\mathcal R}(p\nmid N(H'))
  =\frac23\prod_{p<Q} t_p^{-1}
  \gg (\log Q)^{-2}.
$$
The factor $2/3$ corrects the index at two. The inequality follows from the same Mertens bound used in Section 2. The map $\chi$ on this finite unit group is a homomorphism into $\{1,-1\}$. The target sign is attained by $H$ itself, so at least half the units have that sign. Since $\log Q\asymp\ell^{1/10}$ and the tiling error saves arbitrarily many logarithms, the claimed lower bound follows.

Freeze the ten real powers in the correction at
$$
 \alpha_i=N(m_i Z_0+r_i\delta H)^{\beta-1}.
$$
For $H'\in\mathcal D$ and $Z\in V_0$ the change per factor is $O(b_0/S)$, because the arguments have size $\gg S$ throughout the interpolation and $0<1-\beta<1$. Thus the average change in the product is $O(\ell^{-D})$ by boundedness of $T^0_{V_0}(H')$ and of the ten correction factors. After freezing, apply the complete residue estimate. The substitution $Z=H'z$ is a bijection on residues modulo $q_0P\mathcal R$. For each surviving residue,
$$
 \chi(m_i Z+r_i\delta H')=\chi(H)\chi(m_i z+r_i\delta).
$$
The ten ordinary sieve tests also become those at step 1. Hence the complete frozen mean, denoted $U_0(H,Z_0)$, is **the same for every** $H'\in\mathcal D$. Without a correction the conclusion holds directly. Uniformly in these steps,
$$
 T^*_{V_0}(H')=U_0(H,Z_0)+O_D(\ell^{-D}).
$$

Use (6) for both models and the triangle inequality, then average over $\mathcal D$. Since $n_{V_0}\asymp b_0^2$,
$$
 |U_0(H,Z_0)-C|
 \ll_{D,F} \ell^{-D}
 +\ell^{4D+1}\big(e^{-\ell^c}+\ell^{-F}\big)
 \ll_D \ell^{-D}
$$
by choosing $F=5D+3$. These bounds are uniform in the target and the center. There is no exceptional set in this conclusion about the model. In particular on **any** square $V$ of side between $S e^{-2u}$ and $b_0$, centered at $Z_0$ and evaluated at the original step $H$, freezing at the same point and repeating the residue comparison gives
$$
 T_V^*(H)=C+O_D(\ell^{-D}).
 \tag{7}
$$

### 5.3. A single grid and removal of the weights

Partition the original midpoint region into $\lfloor e^{2u}/50\rfloor$ equal intervals per axis, giving squares of side $\eta$ between $S e^{-2u}$ and $2S e^{-2u}$ for large $S$. Assign boundaries to one cell each. In particular $\eta\le b_0$ eventually. On each square $V$ use (7) and the first bound of (6) restricted to prime representatives. Their number is $\asymp S^2/\ell$. The mean absolute difference between $T_V$ and $T_V^*$ is $O(\ell e^{4u-\ell^c})$. By Markov's inequality and a union bound over $O(e^{4u})$ cells, the fraction with a difference above $\ell^{-D}$ somewhere is at most
$$
 O_D\!\left(\ell^{D+1}e^{8u-\ell^c}\right)=O_D(e^{-u}).
$$
Outside that set every cell therefore has $T_V=C+O_D(\ell^{-D})$.

By the prime-power count and slicing argument of Section 4 applied in the whole midpoint region, each cell loses at most $O(S\ell^{11})$ in total weight upon requiring distinct genuine prime readings. This is $o(n_V\ell^{-D})$ because $n_V\asymp\eta^2=S^{2-o(1)}$. All ten logarithms are comparable to $\ell$, and each varies by $O(\eta/S)$ in a cell. Divide the remaining weight by their product at the center. Replacing that reciprocal product by its cell average costs a relative $O(\eta/(S\ell))$, and $n_V/\operatorname{area}(V)=1+O(1/\eta)$. This proves both estimates of (5) on complete cells with error $O_D(\ell^{-D})$.

For an arbitrary allowed rectangle the cells touching its boundary occupy at most $O(e^{-u})$ of its area, since its shorter side is at least $S e^{-u}$. Their lattice point count obeys the same relative bound, including any choice of endpoint conventions, as $\eta\to\infty$. Each point has weight $O(\ell^{10})$ and contributes at most one success. The integral in (5) is comparable to $\operatorname{area}(U)\ell^{-10}$. Thus even the crude relative boundary cost $O(\ell^{10}e^{-u})$ is negligible. Summing the complete cells proves (5).

The calibration used only the two uniformity estimates of Section 2 and elementary residue counts, with no character sum estimate. Its essential limitation remains the factor $S^4/n_V$ in (6). At radii of order $\ell^5$ the loss after averaging over prime steps still exceeds the available saving.
