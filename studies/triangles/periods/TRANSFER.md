# Why positive mode indices allow arbitrary fixed periods

The [original proof](../PERIODIC.md) used reflection symmetry and an odd modulus to avoid having to count positive solutions separately. This note removes both restrictions for the limiting variance problem. It uses standard results on modular forms. Only the analytic transfer needs those results.

## Statement

Fix any positive integer $M$, put $B=2M=2^b q$ with $q$ odd, and let $p$ tend to infinity through primes. Discard the finitely many primes dividing $B$. Take a uniform ordered quartet of nonnegative modes at target $p^2$. Its positive odd coordinates $x_i=2k_i+1$ satisfy $\sum_i x_i^2=4p^2$.

The distribution of $x\bmod B$ differs by $o(1)$ in total variation from uniform measure on the following finite set of residues $r\bmod B$:

$$
r_i\text{ all odd},\qquad \sum r_i^2\equiv4p^2\pmod{2B}.
$$

This condition on the norm is well defined modulo $B$ since $B$ is even. It is necessary for an exact solution. The model splits by the Chinese remainder theorem into an odd four-square sphere modulo $q$ and the odd-coordinate part modulo $2^b$. Only the latter requires a norm congruence one level higher. In particular the result applies to every choice of bounded phases on $k\bmod M$ because $k\mapsto 2k+1\bmod B$ is a bijection onto odd classes.

## 1. Modular inputs

For $Q(x)=\sum x_i^2$, a homogeneous harmonic polynomial $P$ of degree $h$, and a fixed residue $r$, consider

$$
\Theta_{r,P}(z)=\sum_{x\in\mathbb Z^4,\ x\equiv r\bmod B} P(x)\exp(2\pi i Q(x)z).
$$

This is a modular form of weight $2+h$ on a fixed congruence subgroup. It is a cusp form if $h>0$. See [the congruent theta-series theorem, Theorem 3 and Corollary 2, pages 8–10](https://www.math.mcgill.ca/goren/GS/Thetas.pdf#page=8). In that notation take $A=2B^2 I_4$, $N=4B^2$, and shift $4Br$. The summation variable is $4Bx$, the exponent is $Q(x)$, and homogeneity supplies only a constant factor. The shift is admissible since $A(4Br)$ vanishes modulo $N$. The even rank-four multiplier on $\Gamma(4N)$ is trivial. Integer exponents give invariance under translation by 1, so the form is modular on $\Gamma_1(4N)$.

For any fixed cusp form of integral weight $k\ge2$ on $\Gamma_1(L)$, the coefficient at $4p^2$ is $O_{f,L}(p^{k-1})$ for primes away from $2L$. Indeed, decompose into fixed multiples of normalized newforms evaluated at $dz$ with $d\mid L$. Only $d\mid4$ contributes when $p\nmid L$. Multiplicativity and the Ramanujan–Petersson bound at $p^2$ give the estimate. See [Stein, section 9.2](https://wstein.org/msri06/stein/main.pdf#page=180) and [the Deligne bound in (2.2)](https://arxiv.org/pdf/2109.14793#page=5).

## 2. Counting the signed residue classes

For admissible $r,s$, the weight-two difference $\Theta_{r,1}-\Theta_{s,1}$ is cuspidal. Here are details to track the even modulus. At infinity the constants vanish. At any reduced rational $a/c$ with $c>0$ the leading term at $a/c+it$ as $t\downarrow0$ is determined by

$$
G_r=\sum_{u\bmod Bc,\ u\equiv r\bmod B}\exp(2\pi i a Q(u)/c).
$$

Indeed partition into classes modulo $Bc$ and use Gaussian Riemann sums. Multiplying the theta function by $t^2$ gives limit $G_r/(4(Bc)^4)$. Vanishing of the difference of these limits is equivalent to zero constant term at the cusp, by the weight-two slash operation.

Factor the sum by prime powers. In each local additive character the multiplier is a unit. At primes not dividing $B$ the classes have no restriction. For an odd $\ell\mid B$ write $j=v_\ell(B)$, $t'=v_\ell(c)$. If $t'\le j$, the character is fixed by the prescribed norm and there are equally many terms. If $t'>j$, a coordinate of $r$ is a unit since the norm is a unit. Translate that coordinate locally by $\ell^{t'-1}$. It preserves the class, the quadratic change from the square of the shift vanishes modulo $\ell^{t'}$, and the cross term produces a fixed nontrivial root of unity. The local sum is zero.

At 2, if $b=1$, all admissible classes are identical in that component. For $b\ge2$ and $v_2(c)\le b+1$, the extra norm congruence fixes the character. For $t'=v_2(c)\ge b+2$, a local shift by $2^{t'-2}$ in one odd coordinate preserves the class and changes $Q$ by exactly $2^{t'-1}$ modulo $2^{t'}$. This negates each summand. Thus $G_r=G_s$ at every cusp. All shifts here act in one component of the Chinese remainder decomposition.

The coefficient estimate now bounds the difference of any two signed counts by $O_B(p)$. There are finitely many residues and possible pairs for the fixed period. All signed odd solutions together number $16(p^2+p+1)$ by the triangular identity. Each admissible class therefore gets the same leading share, uniformly bounded below by a positive constant times $p^2$ for large $p$.

## 3. Passing to the positive orthant

For $h>0$ the coefficient of $\Theta_{r,P}$ at $4p^2$, divided by $(2p)^h$, is the sum of $P(x/(2p))$ over signed solutions in class $r$. It is $O_{B,P}(p)$ by the cusp estimate. Dividing by the number of solutions in the class gives a limit of zero. All nonconstant spherical harmonic means thus tend to zero. Polynomial restrictions to the sphere are finite sums of spherical harmonics and are dense in continuous functions. This proves uniform angular distribution in each admissible residue class. The positive orthant has boundary of surface measure zero and mass $1/16$. The same fraction of every class therefore survives asymptotically. This step only gives $o(1)$ after normalization. It does not attach an $O(1/p)$ rate to the discontinuous orthant test.

## 4. Why powers of two do not increase the pair correlation

Modulo the odd part $q$, scale by $p^{-1}$ to get the norm-4 sphere. Modulo $2^b$ with $b=1$ there is a single odd residue. For $b\ge2$ the square of a uniform odd residue modulo $2^b$, viewed modulo $2^{b+1}$, is uniform on $1\bmod8$. Each value has exactly two preimages modulo $2^b$. This starts at $b=2$. At the next level the two lifts $x,x+2^b$ of each root have squares differing by $2^{b+1}$ modulo $2^{b+2}$, proving the induction.

Conditioning four such squares on the norm leaves every pair of coordinates independent and uniform. Fix any two, choose a third freely and the fourth has exactly two choices. The power-of-two conditional operator therefore averages to a constant. Its nonconstant eigenvalues are all zero. This justifies its inclusion in [the arbitrary-period bound](UNIVERSAL.md). For the sharp mixed-period results one can include these labels as additional independent copies in the averaging arguments. The variance uses only first and second moments. In the binary box proof the copies can be grouped into the existing cells, since their pair density is identically one.

All limits here take $M$ fixed. No uniformity over growing moduli or phase masks chosen with unbounded period follows.
