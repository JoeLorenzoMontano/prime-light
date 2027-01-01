import Std

/-!
The centered 7-fold path. For each (m,k), m = 7^r, the numerator tested
is (m*t)^2 + 3*(m*d + 2*k)^2. This file checks restrictions on these
integer expressions. The primality of any particular example is separate.
-/
namespace PrimeLight.Center

/-- Initial pair and six further points at each round. -/
def positions (depth : Nat) : List (Int × Int) :=
  [(1,-1),(1,1)] ++ (List.range depth).flatMap fun j =>
    ([-5,-3,-1,1,3,5] : List Int).map fun k => ((7:Int)^(j+1), k)

def form (m k d t : Int) := (m*t)^2 + 3*(m*d+2*k)^2

def clear (p : Int) (depth : Nat) (d t : Int) : Bool :=
  (positions depth).all fun (m,k) => form m k d t % p != 0

/-- A one-dimensional sieve. -/
def survivors (p : Int) (depth : Nat) : List Int :=
  ((List.range p.toNat).map Int.ofNat).filter fun z =>
    (positions depth).all fun (m,k) => (m*z+2*k)%p != 0

private theorem sq (x : Int) : x^2 = x*x := by
  rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]

private theorem factor (x y c : Int) :
    y^2+3*x^2 = (1+3*c^2)*y^2 + (x+c*y)*(3*(x-c*y)) := by
  have h : (x+c*y)*(x-c*y) = x^2 - c^2*y^2 := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm x (c*y),
        sq x, sq c, sq y, Int.mul_assoc c y (c*y),
        Int.mul_left_comm y c y, Int.mul_assoc c c]
    omega
  rw [Int.mul_left_comm (x+c*y) 3,h,Int.mul_sub, Int.add_mul, Int.one_mul,Int.mul_assoc 3]
  omega

/-- A vanishing linear projection forces a vanishing numerator. -/
theorem divides (p c m k d t : Int) (hc : p ∣ 1 + 3*c^2)
    (h : p ∣ m*(d+c*t)+2*k) : p ∣ form m k d t := by
  have heq : m*(d+c*t)+2*k = m*d+2*k+c*(m*t) := by
    rw [Int.mul_add, Int.mul_left_comm m c]
    omega
  rw [heq] at h
  unfold form
  rw [factor _ _ c]
  exact Int.dvd_add (Int.dvd_trans hc (Int.dvd_mul_right _ _))
    (Int.dvd_trans h (Int.dvd_mul_right _ _))

/-- If all positions avoid p, the projection d+c*t must be on the
finite list. This holds for both choices of sign of c. -/
theorem projection (p c d t : Int) (depth : Nat) (hp : 0 < p)
    (hc : p ∣ 1 + 3*c^2) (h : clear p depth d t = true) :
    (d+c*t)%p ∈ survivors p depth := by
  have hn := Int.emod_nonneg (d+c*t) (by omega : p ≠ 0)
  have hl := Int.emod_lt_of_pos (d+c*t) hp
  refine List.mem_filter.mpr ⟨?_,List.all_eq_true.mpr ?_⟩
  · exact List.mem_map.mpr ⟨((d+c*t)%p).toNat,List.mem_range.mpr (by omega),
      Int.toNat_of_nonneg hn⟩
  rintro ⟨m,k⟩ hmem
  have avoid := List.all_eq_true.mp h (m,k) hmem
  change (form m k d t % p != 0) = true at avoid
  change ((m*((d+c*t)%p)+2*k)%p != 0) = true
  rw [bne_iff_ne] at avoid ⊢
  intro hx
  rw [Int.add_emod,Int.mul_emod,Int.emod_emod,← Int.mul_emod,← Int.add_emod] at hx
  exact avoid (Int.dvd_iff_emod_eq_zero.mp (divides p c m k d t hc
                  (Int.dvd_of_emod_eq_zero hx)))

set_option maxRecDepth 16000
set_option maxHeartbeats 4000000

theorem table13 : survivors 13 2 = [0,3,10] ∧ survivors 13 3 = [0] := by decide
theorem table19 : survivors 19 3 = [0,1,7,8,11,12,18] := by decide
theorem table31 : survivors 31 7 = [0,6,25] ∧ survivors 31 8 = [0] := by decide
theorem table37 : survivors 37 8 = [0,10,27] ∧ survivors 37 9 = [0] := by decide

theorem force13 (d t : Int) (h : clear 13 3 d t = true) : 13 ∣ d ∧ 13 ∣ t := by
  have u := projection 13 2 d t 3 (by decide) (by decide) h
  have v := projection 13 (-2) d t 3 (by decide) (by decide) h
  rw [table13.2,List.mem_singleton] at u v
  omega

theorem force31 (d t : Int) (h : clear 31 8 d t = true) : 31 ∣ d ∧ 31 ∣ t := by
  have u := projection 31 14 d t 8 (by decide) (by decide) h
  have v := projection 31 (-14) d t 8 (by decide) (by decide) h
  rw [table31.2,List.mem_singleton] at u v
  omega

theorem force37 (d t : Int) (h : clear 37 9 d t = true) : 37 ∣ d ∧ 37 ∣ t := by
  have u := projection 37 7 d t 9 (by decide) (by decide) h
  have v := projection 37 (-7) d t 9 (by decide) (by decide) h
  rw [table37.2,List.mem_singleton] at u v
  omega

theorem exceptional : clear 19 3 1 0 = true ∧ clear 13 2 3 0 = true ∧
    clear 31 7 6 0 = true ∧ clear 37 8 10 0 = true := by decide


/-- The centered positions k = ±1 are the parents with parameters
(m*d,m*t). A second expansion scales those parameters once more. -/
theorem compose (m n k d t : Int) :
    form n k (m*d) (m*t) = form (n*m) k d t := by
  unfold form
  rw [Int.mul_assoc n m d,Int.mul_assoc n m t]

theorem middle_gap (m d t : Int) :
    form m 1 d t - form m (-1) d t = 24*(m*d) := by
  unfold form
  simp only [sq, Int.mul_add, Int.add_mul, Int.mul_one, Int.mul_neg, Int.neg_mul,
    Int.mul_comm (m*d) 2]
  omega

private theorem square5 (x : Int) (h : 5 ∣ x) : 25 ∣ x^2 := by
  obtain ⟨y,rfl⟩ := h
  rw [sq, Int.mul_assoc, Int.mul_left_comm y 5, ← Int.mul_assoc]
  exact Int.dvd_mul_right 25 _

/-- If an earlier centered expansion used 5, positions k = ±5 in
a sevenfold expansion have numerators divisible by 25. -/
theorem after5 (d t : Int) (hd : 5 ∣ d) (ht : 5 ∣ t) :
    25 ∣ form 7 (-5) d t ∧ 25 ∣ form 7 5 d t := by
  have aux (z : Int) (hz : 5 ∣ z) : 25 ∣ (7*t)^2 + 3*(7*d+z)^2 :=
    Int.dvd_add (square5 _ (by omega))
      (Int.dvd_trans (square5 (7*d+z) (by omega)) (Int.dvd_mul_left _ _))
  exact ⟨aux _ (by omega),aux _ (by omega)⟩

theorem after5_norms (d t x y : Int) (hd : 5 ∣ d) (ht : 5 ∣ t)
    (hx : form 7 (-5) d t = 4*x) (hy : form 7 5 d t = 4*y) :
    25 ∣ x ∧ 25 ∣ y := by
  obtain ⟨a,b⟩ := after5 d t hd ht
  omega

private theorem square_mul (p x : Int) (h : p ∣ x) : p^2 ∣ x^2 := by
  obtain ⟨y,rfl⟩ := h
  rw [sq, sq, Int.mul_assoc p y (p*y), Int.mul_left_comm y p y, ← Int.mul_assoc]
  exact Int.dvd_mul_right _ _

/-- If both parameters vanish modulo p, mirrored numerators sum to
24*k² modulo p². Individually they need not be constant modulo p². -/
theorem mirrored (m k d t p : Int) (hd : p ∣ d) (ht : p ∣ t) :
    p^2 ∣ form m k d t + form m (-k) d t - 24*k^2 := by
  have aux (x y : Int) : (x+y)^2 + (x+ -y)^2 = 2*(x^2+y^2) := by
    simp only [sq,Int.mul_add, Int.add_mul, Int.neg_mul, Int.mul_neg]
    omega
  have h := aux (m*d) (2*k)
  have hk : (2*k)^2 = 4*k^2 := by
    rw [sq, sq, Int.mul_assoc 2 k (2*k), Int.mul_left_comm k 2 k, ← Int.mul_assoc]
    rfl
  rw [hk] at h
  have heq : form m k d t + form m (-k) d t - 24*k^2 =
      2*(m*t)^2 + 6*(m*d)^2 := by
    unfold form
    rw [Int.mul_neg]
    omega
  rw [heq]
  have hm (x : Int) (hx : p ∣ x) (n : Int) : p^2 ∣ n*(m*x)^2 :=
    Int.dvd_trans (square_mul p _ (Int.dvd_trans hx (Int.dvd_mul_left m x)))
      (Int.dvd_mul_left _ _)
  exact Int.dvd_add (hm t ht 2) (hm d hd 6)

theorem mirrored13 (d t m k x y : Int) (h : clear 13 3 d t = true)
    (hx : form m k d t = 4*x) (hy : form m (-k) d t = 4*y) :
    169 ∣ x+y-6*k^2 := by
  obtain ⟨hd,ht⟩ := force13 d t h
  have hc := mirrored m k d t 13 hd ht
  rw [show (13:Int)^2 = 169 by decide,hx,hy] at hc
  omega

private theorem sqMod {x y p : Int} (h : x%p = y%p) : x^2%p = y^2%p := by
  rw [sq, sq, Int.mul_emod x, Int.mul_emod y,h]

/-- A return m = b mod p makes every corresponding position congruent
to the one obtained with factor b. -/
theorem return_mod (p m b k d t : Int) (hm : m%p = b%p) :
    form m k d t % p = form b k d t % p := by
  have ht : (m*t)%p = (b*t)%p := by
    rw [Int.mul_emod m,Int.mul_emod b,hm]
  have hd : (m*d+2*k)%p = (b*d+2*k)%p := by
    rw [Int.add_emod,Int.add_emod (b*d),Int.mul_emod m,Int.mul_emod b,hm]
  unfold form
  rw [Int.add_emod,Int.add_emod ((b*t)^2),Int.mul_emod 3,Int.mul_emod 3 ((b*d+2*k)^2),
    sqMod ht,sqMod hd]

theorem stop (p m k d t : Int) (hm : m%p = 1%p) (hp : p ∣ form 1 k d t) :
    p ∣ form m k d t := by
  rw [Int.dvd_iff_emod_eq_zero,return_mod p m 1 k d t hm]
  exact Int.dvd_iff_emod_eq_zero.mp hp

#print axioms projection
#print axioms force13
#print axioms force31
#print axioms force37
#print axioms exceptional
#print axioms compose
#print axioms middle_gap
#print axioms after5
#print axioms after5_norms
#print axioms mirrored13
#print axioms stop

end PrimeLight.Center
