import Std

/-!
The centered 5-fold path. For each (m,k), m = 5^r, the numerator tested
is (m*t)^2 + 3*(m*d + 2*k)^2. The general projection argument adapts Center.lean. We
prove an exact criterion at 19 and the corresponding gap classes.
The predicates here test avoidance of one divisor at a time. They
are not primality predicates.
-/
namespace PrimeLight.Five

/-- Initial pair and four further points at each round. -/
def positions (depth : Nat) : List (Int × Int) :=
  [(1,-1),(1,1)] ++ (List.range depth).flatMap fun j =>
    ([-3,-1,1,3] : List Int).map fun k => ((5:Int)^(j+1), k)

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

theorem force7 (d t : Int) (h : clear 7 1 d t = true) : 7 ∣ d ∧ 7 ∣ t := by
  have u := projection 7 3 d t 1 (by decide) (by decide) h
  have v := projection 7 (-3) d t 1 (by decide) (by decide) h
  have hs : survivors 7 1 = [0] := by decide
  rw [hs,List.mem_singleton] at u v
  omega

/-- Both factors of a product must be nonzero to avoid 19. -/
private theorem product19 (x y : Int) (hx : x%19 ≠ 0) (hy : y%19 ≠ 0) :
    (x*y)%19 ≠ 0 := by
  have table : ∀ a b : Fin 19, (a.val : Int) ≠ 0 → (b.val : Int) ≠ 0 →
      ((a.val : Int)*b.val)%19 ≠ 0 := by decide
  rw [Int.mul_emod]
  have h := table ⟨(x%19).toNat,by omega⟩ ⟨(y%19).toNat,by omega⟩
  simp only [Int.toNat_of_nonneg (by omega : 0 ≤ x%19),
    Int.toNat_of_nonneg (by omega : 0 ≤ y%19)] at h
  exact h hx hy

private theorem avoid19 (z : Int) (depth : Nat) (h : z%19 ∈ survivors 19 depth)
    (m k : Int) (hmem : (m,k) ∈ positions depth) : (m*z+2*k)%19 ≠ 0 := by
  have hu := List.all_eq_true.mp (List.mem_filter.mp h).2 (m,k) hmem
  change ((m*(z%19)+2*k)%19 != 0) = true at hu
  rw [bne_iff_ne,Int.add_emod,Int.mul_emod,Int.emod_emod,← Int.mul_emod,
    ← Int.add_emod] at hu
  exact hu

theorem exact19 (d t : Int) (depth : Nat) :
    clear 19 depth d t = true ↔
    (d+5*t)%19 ∈ survivors 19 depth ∧ (d-5*t)%19 ∈ survivors 19 depth := by
  constructor
  · intro h
    have v := projection 19 (-5) d t depth (by decide) (by decide) h
    rw [Int.neg_mul,← Int.sub_eq_add_neg] at v
    exact ⟨projection 19 5 d t depth (by decide) (by decide) h, v⟩
  rintro ⟨hu,hv⟩
  refine List.all_eq_true.mpr ?_
  rintro ⟨m,k⟩ hmem
  have a := avoid19 _ depth hu m k hmem
  have b := avoid19 _ depth hv m k hmem
  rw [Int.mul_add,Int.mul_left_comm m 5] at a
  rw [Int.mul_sub,Int.mul_left_comm m 5] at b
  have hab := product19 _ _ a b
  have h1 := product19 3 _ (by decide) hab
  change (form m k d t % 19 != 0) = true
  rw [bne_iff_ne]
  unfold form
  rw [factor _ _ 5, Int.mul_left_comm _ 3]
  rw [show m*d+2*k+5*(m*t) = m*d+5*(m*t)+2*k by omega,
      show m*d+2*k-5*(m*t) = m*d-5*(m*t)+2*k by omega]
  rw [show 1+3*(5:Int)^2 = 76 by decide]
  omega

theorem table19 :
    survivors 19 3 = [0,3,7,9,10,12,16] ∧
    survivors 19 4 = [0,7,9,10,12] ∧
    survivors 19 5 = [0,9,10] ∧
    survivors 19 6 = [0] := by decide

/-- The d classes at which some t works modulo 19. -/
def gaps19 (depth : Nat) : List Int :=
  let s := survivors 19 depth
  ((List.range 19).map Int.ofNat).filter fun d =>
    s.any fun a => s.any fun b => (a+b)%19 == (2*d)%19

theorem possible19 (d : Int) (depth : Nat) :
    (∃ t, clear 19 depth d t = true) ↔ d%19 ∈ gaps19 depth := by
  constructor
  · rintro ⟨t,h⟩
    obtain ⟨u,v⟩ := (exact19 d t depth).mp h
    refine List.mem_filter.mpr ⟨?_,List.any_eq_true.mpr ⟨_,u,
      List.any_eq_true.mpr ⟨_,v,?_⟩⟩⟩
    · exact List.mem_map.mpr ⟨(d%19).toNat,List.mem_range.mpr (by omega),
        Int.toNat_of_nonneg (by omega)⟩
    · exact beq_iff_eq.mpr (by omega)
  intro h
  obtain ⟨a,ha,bh⟩ := List.any_eq_true.mp (List.mem_filter.mp h).2
  obtain ⟨b,hb,eq⟩ := List.any_eq_true.mp bh
  change ((a+b)%19 == (2*(d%19))%19) = true at eq
  rw [beq_iff_eq] at eq
  refine ⟨2*(a-b),(exact19 _ _ _).mpr ?_⟩
  have hax := List.mem_map.mp (List.mem_filter.mp ha).1
  have hbx := List.mem_map.mp (List.mem_filter.mp hb).1
  obtain ⟨i,hi,hia⟩ := hax
  obtain ⟨j,hj,hjb⟩ := hbx
  rw [List.mem_range] at hi hj
  change (i : Int) = a at hia
  change (j : Int) = b at hjb
  rw [show (d+5*(2*(a-b)))%19 = a by omega,
      show (d-5*(2*(a-b)))%19 = b by omega]
  exact ⟨ha,hb⟩

theorem gaps4 (d : Int) :
    (∃ t, clear 19 4 d t = true) ↔
    d%19 ∈ ([0,1,5,6,7,8,9,10,11,12,13,14,18] : List Int) := by
  rw [possible19,show gaps19 4 = [0,1,5,6,7,8,9,10,11,12,13,14,18] by decide]

theorem gaps5 (d : Int) :
    (∃ t, clear 19 5 d t = true) ↔ d%19 ∈ ([0,5,9,10,14] : List Int) := by
  rw [possible19,show gaps19 5 = [0,5,9,10,14] by decide]

theorem force19 (d t : Int) (h : clear 19 6 d t = true) : 19 ∣ d ∧ 19 ∣ t := by
  obtain ⟨u,v⟩ := (exact19 _ _ _).mp h
  rw [table19.2.2.2,List.mem_singleton] at u v
  omega

theorem force133 (d t : Int) (h7 : clear 7 1 d t = true) (h19 : clear 19 6 d t = true) :
    133 ∣ d ∧ 133 ∣ t ∧ 798 ∣ 6*d := by
  obtain ⟨a,b⟩ := force7 d t h7
  obtain ⟨c,e⟩ := force19 d t h19
  omega

theorem blockedExample (d t x : Int) (hd : (d+5*t)%19 = 16)
    (hx : form 625 (-3) d t = 4*x) : 19 ∣ x := by
  have h := divides 19 5 625 (-3) d t (by decide) (by omega)
  omega

#print axioms force7
#print axioms exact19
#print axioms table19
#print axioms possible19
#print axioms gaps4
#print axioms gaps5
#print axioms force133
#print axioms blockedExample

end PrimeLight.Five
