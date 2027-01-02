# Choosing which single label must be a genuine prime

**Analytic proof draft for review.** This note compares prime conditions on the original forms with no shift, permutation or substitution of readings. It uses an auxiliary average over lattice steps of rough norm. The original average over prime steps is one of its conditional distributions. The result separates a solvable one-prime marginal from the unsolved joint event.

Use the notation of [the rank note](clock.md), with k=4q+2, δ²=−3, O=Z[(1+δ)/2], R=Z[δ], L=log S² and ρ=π/(3√3). Let u→∞ with log u=o(log L), y=exp(L/u), L_y=ρ^{-1}∏_{p≤y}t_p and θ=L_y/L. Thus θ∼e^γ/u. The ambient law is uniform on

    Ω = {H∈R : S²<N(H)≤4S²}.

Conditioning on N(H) prime gives the four-representative experiment of [the prime-step comparison](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies). For results using just the row counts, radii, and symmetric positions, this is exactly the positive-representative experiment. For other statements retain the four-representative convention. In particular do not condition on both the prime step and the anchor prime in the marginal theorem below.

## 1. Conditional marginals and a joint upper bound

Fix any bounded number j of starts Z=a+bδ in B_{L^B}, B fixed. Form the labels H and E=mZ+rδH at these starts. Merge equal centers mZ/r among the readings. Start coordinates have a>0. On any admissible tuple 3∤a, so a repeated center has the same signed r and hence the same element. Include H as a separate label. Write M for the number of distinct reading centers. Let F require the step and every reading to be free of rational prime divisors ≤y. Include the original size, distinctness within a row, and step exclusion conditions. Call a tuple admissible if its local survival probability is positive at every tested prime. Let P_i be the event that label i has rational prime norm, with i=0 for H.

Uniformly over all admissible tuples, for every fixed A>0,

    Pr(P_i | F) = θ (1+O_A(u^{-A}))                          (1)

for any one label, and for d distinct labels,

    Pr(P_{i_1} ∩ ⋯ ∩ P_{i_d} | F) ≪ θ^d.                    (2)

Constants may depend on q,j,B. In particular the prime-status vector, conditional on F, is within O(θ²) in total variation of independent Bernoulli variables of parameter θ. This follows by separating the events of no prime, exactly one, and at least two. This additive scale cannot establish any two-prime asymptotic. On genuine prime steps (1) and (2) give, uniformly in the prescribed rows,

    Pr(d specified readings at distinct centers are prime | F,P_0) ≪ θ^d. (3)

Thus every early row is overwhelmingly likely to consist entirely of composite readings after conditioning it to appear, even allowing any fixed number of neighboring or overlapping rows to appear as well. A lower bound of order θ even at d=1 in (3) is missing.

### Local probabilities

Let W_y be the survival probability of the readings in the model with independent uniform unit step residues at the primes through y. At 2 and 3 it requires a+b even and 3∤a at each start. At p≥5 the local factor is the product over the residue fields above p of the fraction of unit steps that avoid the forbidden roots. For admissible tuples it satisfies

    W_y ≫_{q,j} (log y)^{-M}.                                (4)

Indeed outside a fixed finite set of primes there are at most M forbidden unit roots per field, giving a lower bound ∏_F (1−M/(|F|−1)), comparable to (log y)^{-M}. The positive factors at the fixed exceptional primes are bounded below uniformly because their residue spaces are finite.

The unconditional survival probability of H alone in uniform local residues is c/L_y, where c=2/(3ρ). At 2 and 3 it is respectively 1/2 and 2/3 in the order R, and the product of the maximal-order t_p at these two primes equals 2. We will show

    Pr(F)       = (c/L_y) W_y (1+O_A(u^{-A})),
    Pr(F ∩ P_i) = (c/L)   W_y (1+O_A(u^{-A})).                (5)

### Anchor at a reading

The number of lattice points in Ω is 9ρS²+O(S). The second line of (5) with i=0 follows from the block comparison in prior/BOUNDED_FACTORS §§2–3 with the choice of r in notes/[the clock moments](clock.md#3-mixed-moments-on-actual-prime-scales). The number of prime steps in Ω is (6S²/L)(1+O(1/L)).

For any other i, write F_0=rδ and g=N(F_0)=3r². Change variables to E=mZ+F_0H. Because the tuple passes the two filters, mZ≡0 mod 2O and mZ is a unit at δ. The image of allowed steps at 2 and 3 consists exactly of the following two classes:

    E≡1 mod 2O,      E≡mZ±F_0 mod F_0δ O.                    (6)

In fact the second condition says H∈O and H≡±1 mod δ. The first then says H≡1 mod 2O since F_0≡1 mod 2O. This is precisely H∈R with odd norm. Conversely all the small tests for the other readings are automatic from these conditions. Both classes are invertible. The modulus in the second congruence has norm 3g and totient 2g, and Φ(2O)=3. Thus the two classes have total fraction 1/(3g) of the unit classes in the combined modulus.

The annulus gS²<N(E)≤4gS² translated by mZ can be replaced by the centered annulus, at the cost of O_{q,B}(S L^{O(1)}) points in all. This replacement can be made on the exact surviving indicator before expanding sieve weights. On the centered annulus the prime-element estimate used in [the prime-step comparison](../prior/BOUNDED_FACTORS.md#2-what-the-distribution-theorem-supplies) gives

    (1/(3g)) 6 (Li(4gS²)−Li(gS²)) = (6S²/L)(1+O(1/L))

as the main term over the two classes, the same leading factor as for H. Its weighted distribution estimate remains valid for auxiliary ideals d coprime to 6 of norm ≤S^{0.995}. Use modulus 2F_0δ d, of norm a fixed constant times N(d), in Pollack's estimate there. Multiplying the moduli by this fixed ideal is injective and the two classes cost only a factor two. Removing inert prime-square norms and passing to the divisor-weighted version work as in that section.

At every field above p≥5 the change H↔E is bijective. Under uniform H the fraction of residues in which all M+1 labels are units divided by the fraction in which E is a unit equals that fraction divided by the probability H is a unit. Indeed each affine map has invertible linear coefficient. This ratio is exactly the old W_y field factor. The new variables to sieve are H and the other M−1 reading elements, each excluding at most one root per field under the E anchor. They need not have distinct roots modulo p.

### Uniform transfer

Use the block inclusion-exclusion argument of [the block comparison](../prior/BOUNDED_FACTORS.md#3-a-uniform-comparison-for-tuples) with order parameter ⌊u/16⌋, fixed small exceptions treated exactly, and at most M+1 forbidden classes per field. Its ideal support is ≤S^{1/2+o(1)}. The relative factorial-tail error is O(exp(−c' u log u)), and the absolute distribution error is O_D(L^{-D}) for every fixed D. The omitted inert tests for √y<p≤y cost O(y^{-1/2}) plus such a distribution error, since y²=S^{o(1)}. This proves the prime line of (5), by (4). Factors 1+O(1/L) are 1+O_A(u^{-A}) for every fixed A.

For the first line of (5) apply the same block argument to all M+1 labels using unconditioned local step residues, imposing the fixed conditions at 2 and 3 first. For each auxiliary ideal d and fixed residue class, ordinary tiling gives the normalized lattice discrepancy O(1/(S√N(d))+1/S²). The cosets of d have a basis of lengths O(√N(d)) by principality, and the fixed modulus 2δ for the small filters changes constants only. Summing even the weaker O(1/S) against the block coefficients with N(d)≤S^{1/2+o(1)} costs a negative power of S. Here one can use (M+1)^{ω(d)}≪_η N(d)^η and the O(X) ideal count. In both calculations a within-row equality costs O_q(S) steps per pair by slicing the nonzero quadratic. All readings exceed the step for large S. This completes (5).

### Simultaneously requiring d genuine primes

Apply the elementary upper-bound sieve square of [the sieve square](../prior/RADIUS.md#4-step-counts-for-a-fixed-tuple) to the lattice steps with support D=⌊S^{1/10}⌋. Use split primes above a fixed large constant depending on M. Up to y impose unit tests on **all** labels, keeping the exact forbidden root counts including collisions. Above y impose only the d prime-label tests. Every center difference, including differences with zero, has nonzero cleared norm L^{O(1)}. Thus above y these d exclusions are distinct in each field. If α_p is the forbidden fraction, α_p≤2(M+1)/p and α_p<1/2 on this support. The denominator satisfies

    G ≫ ∏_{p≤D^{1/(8(M+1))}} (1−α_p)^{-1},

over the sieving primes, by the same weighted log-product argument. Up to y the reciprocal of that product is ≪ (c/L_y)W_y. This follows because the tests on the split primes were exact, the fixed omitted local probabilities for admissible tuples are bounded below, and the omitted inert probabilities have uniformly positive product by summability. From y up to D^{1/(8(M+1))}, the reciprocal product contributes O((log y/L)^d) by the Mertens estimate on split primes. The boundary error in the sieve square is absorbed as in RADIUS §4. Hence

    Pr(F ∩ P_{i_1} ∩ ⋯ ∩ P_{i_d}) ≪ (c/L_y) W_y θ^d.

Dividing by (5) gives (2). Retaining the exact root counts below y is needed for uniformity when the chosen centers agree at many small primes.

## 2. Arbitrary use of a complete sparse ordered list

The one-prime calculation continues to hold after looking at the ordered geometry of a list of bounded mean size. This yields an actual prime on a specified reading with the step merely screened, or a genuine prime step with the readings merely screened. Both anchors have asymptotically the same ordered-list law.

Condition Ω on the step having no prime divisor through y. Write A for the set of all rows passing the same cutoff in the observed box, with the original exclusions. Keep the ordinary site coordinates, hence also their complete order. Either of these observation rules works:

* Use the full list in B_{⌊tL_y^{k/2}⌋} for fixed t>0.
* Use B_{⌊tL^{k/2}⌋} but independently retain each passing row with probability θ^k. This second rule is an auxiliary thinning solely for the observation theorem.

For each observed set A form its flags J, one genuine prime indicator for the step and one for each reading of each row in A. Let J' consist of independent Bernoulli(θ) coins conditionally on the same observed set A. Then

    d_TV( Law(A,J), Law(A,J') ) = o(θ).                         (7)

Repeated-center occurrences can instead be merged in both records. The result allows arbitrary selection using the entire ordered list, not the numerical readings, actual step or other undisclosed data. In particular if one chooses any reading of any observed row whenever the list is nonempty, its chance of being prime jointly with a nonempty list is

    θ Pr(A nonempty)+o(θ).

This is a lower asymptotic because |A|→Pois(2C_k t²). Conditional on the selected reading being prime, the list distribution is o(1) away in total variation from that conditional on the step being prime and the list nonempty. No assertion here requires simultaneous primality of these two labels.

### Proof

For a fixed set U of j observed sites, let F(U) denote its inclusion event. For every prescribed label i belonging to U or the step, (1) gives

    Pr(F(U),P_i) = θ Pr(F(U)) (1+O_A(u^{-A})).

Inclusion includes the independent retention factors when applicable. Inadmissible U contributes zero. Summing the probabilities of these inclusion events over all j-sets gives a limit λ^j/j!, with λ=2C_k t². Indeed (5) with no prime anchor reduces the sum to the independent uniform-unit-step local probabilities W_y. Apply the separated-tuple singular-series mean and the shared-center estimate of prior/RADIUS §§2–5. For the larger box the separated mean still applies, and each tuple receives the extra factor θ^{kj}. A configuration of b<j components then contributes

    O(θ^{kj} L^{kb} L_y^{-kb-2(j-b)-2})=o(1).

This proves the required fixed factorial moments and the Poisson count law in both cases. In particular the moments of |A| of every fixed order are bounded. The probability of any pair of observed rows sharing a center is O(L_y^{-4}). It is o(θ^B) for every fixed B. The same-row centers are distinct.

The probability of two true flags on distinct centers in the observed list including the step is O(θ²) by (2), applied to one or two specified rows and summed using the bounded moments. The same bound holds for the independent flags. It remains to compare the first-order intensities including the exact observed set. In precise terms,

    ∑_U ∑_{i in U or step} |Pr(A=U,P_i)−θ Pr(A=U)| = o(θ),        (8)

where the inner sum is over the 1+k|U| labels. To see this, truncate the exact size |U| at a fixed m. The tail on the coin side divided by θ is O(1/m) from the first two moments. On the true side use 1_{|A|>m}≤|A|/m and expand the product of |A| with the sum of the true flags. The one- and two-site inclusion estimates above give O(θ/m).

For exact size l≤m use inclusion-exclusion on supersets of each l-set U, stopping just before total size J>m. The error is bounded by the sum of size-J inclusions, also with the fixed event P_i in the marked calculation. Summed over U and i and divided by θ, the two tails together have limit superior at most

    2(1+kl) binom(J,l) λ^J/J!.

At every intervening fixed order the summed absolute differences divided by θ tend to zero by the uniform relative estimate. Send J to infinity and then m to infinity. This proves (8). Replacing single-flag intensities by probabilities of exactly one flag costs at most twice the expected number of pairs of flags, O(θ²), in each law, including the negligible shared-center contribution. The no-flag mass in each exact set follows by subtraction. This proves (7).

For comparison the independent model in (7) can also be replaced by an artificial law where two prime flags are impossible. Given the observed set, assign probability θ to each one-flag configuration and put all remaining mass on the empty configuration whenever (1+k|A|)θ≤1. If this fails use only the empty configuration. Uniformly bounded count moments make this exceptional contribution O_B(θ^B) for any fixed B. The distance from the independent model is O(θ²) by the elementary pair bound. Thus first-order agreement after any geometric selection still leaves simultaneous primality open.

## 3. First d survivors on the unthinned, original grid

Now use the complete, unthinned box of radius ⌊tL^{k/2}⌋ with fixed t>0. Let A^{[d]} keep the first d rows of the rough list in ordinary order, or the whole list if shorter, for any fixed d≥1. Give the step and these rows the true flags J or the artificial coins J' as above. Still averaging over steps of rough norm,

    d_TV( Law(A^{[d]},J), Law(A^{[d]},J') ) = o(θ).              (9)

In particular the chance that any one reading chosen by an arbitrary rule on the first d locations is genuinely prime is θ+o(θ), counting nonexistence as failure and requiring the rule to select one when there are d rows. The ordered prefix itself has asymptotically the same law in total variation under that chosen prime condition as under genuine prime steps. Under a genuine step, all the readings of the first d survivors are composite with probability 1−o(1). The latter assertion alone also follows by truncating to a fixed multiple of L_y^{k/2}, applying (3) in that smaller box and letting the multiple grow. Formula (9) remains only a first-order statement, so it does not give the leading probability of an extra prime in that final conditional experiment.

To prove (9), first truncate the radius to ⌊T L_y^{k/2}⌋, with T fixed and large. Formula (7) gives (9) for its prefix by mapping the full records to that prefix. To remove the truncation at the required precision one needs to bound prime flags on the missing tail, not just the probability of a short initial list.

Write A_w for the number of survivors in radius ⌊w L_y^{k/2}⌋, for T≤w≤2tθ^{-k/2}, and let D_w count prime flags on these rows plus the step. With m as in clock §1 put λ_w=m·2C_k w²θ^k, so λ_w≍w² uniformly. For a fixed integer r≥2,

    E[(A_w−λ_w)^{2r} D_{2w}]
       = θ E[(A_w−λ_w)^{2r} (1+k A_{2w})] + O_B(θ u^{-B})
       ≪_r θ w^{2r+2}.                                        (10)

Here enlarge the upper range of w by any fixed factor as needed. For the first equality expand the polynomial into products of site indicators, keeping track of the single marked label. Apply (1) to the corresponding union of fixed sites. Every term without the prime flag has total mass bounded by a fixed power of u even at the full radius. Indeed the same comparison for the step anchor gives all unmarked factorial moments up to any fixed order with relative errors O_B(u^{-B}) against the genuine-step law, including mixed products of counts. Those genuine-step moments are given uniformly in w by [the clock moments](clock.md#3-mixed-moments-on-actual-prime-scales), with Poisson mean λ_w and error smaller than any inverse power of u. One chooses the relative accuracy in (1) sufficiently large before expanding. Consequently E(A_w−λ_w)^{4r}≪_r w^{4r} and E(1+kA_{2w})²≪w⁴, proving the last estimate by Cauchy–Schwarz. The artificial flags satisfy the same inequality directly.

In the dyadic interval from w to 2w a survivor among the first d requires A_w<d. For large fixed T the absolute deviation on this event is ≥λ_w/2. Divide (10) by (λ_w/2)^{2r} and sum over w=T,2T,4T,… through the original cap. This bounds the expected number of true prime flags on the omitted prefix rows by O_r(θ T^{2−2r}). The same calculation at w=T bounds all flags in the initial box and the step on the event A_T<d. Both bounds hold for the independent comparison flags too.

For precision, compare the two laws as signed measures after subtracting the common law of the observed coordinates with every flag set to zero. On A_T≥d the initial prefix and the final prefix coincide. On A_T<d the norm of either difference of a flagged law from its all-zero counterpart is at most twice the probability of a nonzero flag there. The preceding tail bounds thus allow passage from the truncated comparison to (9) by letting T→∞. Since P(A_T<d) tends to the corresponding Poisson probability for each fixed T, the full prefix has d rows with probability tending to one.

The step-conditional statements use the symmetrized prime experiment. In particular the claim that all readings in the first d rows are composite passes to the usual positive representative if desired. The fraction with a different ordering caused by a radius tie is o(1) on every fixed initial box by the RADIUS tuple sieve and counting pairs on one boundary (or the same argument as clock §5). More directly any exceptional event for a prescribed positive representative costs at most four times its probability in the symmetrized experiment.
