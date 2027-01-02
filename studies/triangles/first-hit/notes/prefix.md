# Genuine primes among the first n early survivors

**Analytic proof draft for review.** This upper bound concerns exactly the original positive prime scales, the unchanged search box, and its ordinary order. It holds uniformly down to n=1. An auxiliary average over lattice steps is used only in the proof.

Use [the rank notation](clock.md#1-statements). Fix k=4q+2, T>0 and the radius cap R(T)=⌊L^{k/2}√(T/(2C_k))⌋. Let u→∞ with log u=o(log L), y=exp(L/u), L_y=ρ^{-1}∏_{p≤y}t_p, θ=L_y/L∼e^γ/u. Let m=L^k V(y)/C_k∼θ^{-k}, as in that note. Keep every original start passing the size, distinctness and step exclusion tests and having no prime factor through y in any reading. Order these survivors by (radius,a,b).

For any integer n≥1 let C_{n,r} count rows with at least r genuine prime readings among the first n survivors, or among all survivors if there are fewer. For 1≤r≤k and every fixed positive integer j,

    E (C_{n,r})_j ≪_{q,T,j} (n θ^r)^j.                       (1)

The brackets denote a falling factorial. More generally the expected number of ordered j-tuples of distinct rows in the prefix whose respective prime counts are at least r_1,…,r_j is O_{q,T,j}(n^j θ^{r_1+⋯+r_j}). The scale may tend to infinity along any sequence allowed in the clock result. The implicit starting point may depend on u.

In particular the probability of finding a row with r primes anywhere in an initial o(u^r) ranks tends to zero. For r=k one obtains

    Pr(first genuine rank ≤n within the cap) ≪ n/m,
    Pr(at least two genuine rows in the prefix) ≪ (n/m)^2.

There is no extra rank-rounding error or term for a bad fluctuation of the screened list. The proof controls those fluctuations under a simultaneous prime upper bound. No corresponding lower estimate follows.

## 1. A sieve majorant preserving the early moments

Let Ω be the full lattice annulus of [the projection calculation](projections.md) and let H be uniform in Ω conditioned only on its norm avoiding prime divisors through y. Denote this auxiliary law by Q. Conditional on the step itself being prime one obtains the symmetrized prime law P. For statements over the positive representatives we may bound an expectation of a nonnegative statistic by four times its expectation under P.

For any fixed number of prescribed rows, including the empty tuple, let J be the indicator of their joint early survival. By [the projection estimate](projections.md) (5) for the step anchor alone,

    Q(step prime)=θ(1+O_B(u^{-B})),
    E_Q J = (1+O_B(u^{-B})) E_P J                             (2)

for every fixed B>0, uniformly over the rows of the box. Only the ordinary lattice and prime-step versions of the early block comparison are used here. No change of variables to a reading is needed. If a local factor vanishes both expectations are zero.

Prescribe b distinct labels that are required to be prime, always including H. All their centers, including zero for the step, are different. They may depend on the particular tuple being counted. At split primes p>y the labels exclude exactly b different roots in each field, since the nonzero cleared center differences have norms at most a fixed power of L, smaller than y. In the elementary upper sieve square of [the sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) use only split primes y<p≤D=⌊S^{1/32}⌋. Put

    α_p=1−(1−b/p)^2,
    g_p=(α_p−I_p)/(1−α_p),    w_p=α_p/(1−α_p),

where I_p indicates a forbidden root in either coordinate. Use products on squarefree moduli supported on those primes, including 1. Write

    G_b=∑_{d≤D} w_d,     U(H)=(∑_{d≤D} g_d(H))²/G_b².

The value of G_b does not depend on the chosen centers. The same weighted log-product argument as in that sieve gives G_b≳_{b}(log D/log y)^b≳_b θ^{-b}, using the split-prime product through D^{1/(8b)}. U is nonnegative and equals one on the desired simultaneous prime event. For any fixed early tuple J, including tuples containing the b prescribed labels or sharing centers with them,

    E_Q[U J] = G_b^{-1} (1+O_B(u^{-B})) E_Q J.                (3)

The relative error is uniform for all bounded tuple sizes. This joint estimate, rather than an upper bound on individual uncentered moments, permits cancellation in a centered moment.

Here are details. Before conditioning on step roughness, sandwich the joint early indicator of J and step roughness by the block polynomials of [the block comparison](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples), with order parameter ⌊u/16⌋ and the fixed conditions at 2 and 3 included. The same proof works for unconditioned steps, including the step among the forbidden roots and taking uniform field residues in place of unit residues. Multiply the pointwise sandwich by U≥0. In the complete residue calculation the early factors and late factors separate exactly, and the mean of U is G_b^{-1} by orthogonality of g_d. The two relative sieve errors are O(exp(−c u log u)).

For clarity the lattice error in this application is small even with crude estimates. The early ideals have norm ≤S^{1/2+o(1)} with at most S^{o(1)} coefficients and classes per ideal for fixed tuple size. For each of the ≤D² late index pairs, l=[d,e]≤D², expand g_d g_e over at most l²≤D^4 residue classes in the lattice. Each function value has magnitude at most one. The combined ideal has norm O(S^{1/2+o(1)}D^4). The small fixed congruences may be imposed using 2δ O. Since all ideals are principal, the normalized discrepancy per class in Ω is O(1/S) by ordinary lattice counting. Thus the total absolute discrepancy is

    O(S^{-1/2+o(1)}D^6),

a negative power of S. The omitted inert tests at √y<p≤y can be bounded individually with U by the same calculation using a single extra ideal pO instead of the early polynomial. There are S^{o(1)} such primes, each excludes O(1) of p² classes, and the total main term is O(G_b^{-1} y^{-1/2}). Equalities inside any fixed row cost O_q(S) steps and U≤D². The local survival main term is bounded below by a fixed inverse power of L on admissible tuples by projections.md (4). Also G_b is at most a fixed power of L by the full Euler product. These estimates absorb all absolute errors into the asserted relative errors. Removing the conditioning factors gives (3).

## 2. Centered moments with genuinely prime rows

For 0≤x≤mT write A_x for the number of early survivors through radius R(x/m). For 0≤z≤mT let B_{z,r} count the early survivors with at least r genuine prime readings through radius R(z/m). For every fixed integer h≥0 and j≥1 we claim

    E_P[(A_x−x)^{2h}(B_{z,r})_j] ≪ θ^{rj}(1+x)^h(1+z)^j.       (4)

All constants may depend on h,j,q,T. By [the clock moments](clock.md#3-mixed-moments-on-actual-prime-scales), with absolute errors smaller than any fixed inverse power of u, A_x has the fixed moments of a Poisson variable of mean x uniformly on this whole range. This gives

    E_P(A_x−x)^{4h} ≪ (1+x)^{2h},   E_P A_z^{2j} ≪ (1+z)^{2j}.

The same bounds hold under Q by (2). Indeed all polynomial expansions here have absolutely summed mass at most a fixed power of u, by the ordinary count moments, the deterministic bound x≤mT=O(u^k) and (2). Choose B sufficiently large first.

In expanding (B_{z,r})_j we may discard the contribution of tuples with shared reading centers at cost O_B(u^{-B}) for every B. The probability any two early rows in the full box share a center is O(u^{O(1)}L^{-4}) under P by the shared-center calculation in [the clock moments](clock.md#3-mixed-moments-on-actual-prime-scales) and prior/RADIUS §2, with the block comparison. Cauchy–Schwarz against the polynomial moments of the full count absorbs the multiplier (A_x−x)^{2h}A_z^j. This argument applies also to Q by (2).

For each remaining ordered tuple T of j distinct rows choose r prime positions per row. An upper bound can sum over the bounded number of choices. Together with H there are b=1+rj distinct labels. Majorize all b primality tests by the U_T in §1. Writing J_T for the early inclusion indicator yields the bound, under Q before dividing by Q(step prime),

    ∑_T E_Q[U_T J_T (A_x−x)^{2h}]
      = G_b^{-1} ( ∑_T E_Q[J_T (A_x−x)^{2h}] + O_B(u^{-B}) ).

This equality follows by expanding the centered power and applying (3) to every joint inclusion, using the arbitrarily small relative error before summation. The absolute expansion with all signs removed is bounded in expectation by E_Q[A_z^j(A_x+x)^{2h}]=u^{O(1)}. The main sum is at most E_Q[A_z^j(A_x−x)^{2h}], bounded by Cauchy–Schwarz and the centered moment estimates above. Dividing by Q(step prime)≍θ and using G_b^{-1}≪θ^{1+rj} proves (4). With different r_i use b=1+∑ r_i.

## 3. Stop at the prescribed rank

First count tuples entirely inside time z_0=min(2n,mT). Their expected number is O(θ^{rj} n^j) by (4) with h=0. If z_0=mT we are done. Otherwise use doubling intervals (x,min(2x,mT)] starting at x=2n and ending at the cap. A tuple in the first n ranks whose last member appears during this interval requires A_x<n. This implies |A_x−x|≥x/2. Taking z=min(2x,mT) in (4), the expected number of such tuples is

    ≪ x^{-2h} θ^{rj}(1+x)^h(1+2x)^j ≪ θ^{rj} x^{j−h}.

Choose h>j and sum the geometric tail. The floor in R and ties at a radius do not change the implication, since every row in a strictly earlier shell precedes the later ones. This proves (1) and its version with different prime counts.

The argument uses the clock estimates only for fixed moment orders. It does not assume any conditional independence of primality among screened rows. In particular two genuine rows appearing on the same step are included.
