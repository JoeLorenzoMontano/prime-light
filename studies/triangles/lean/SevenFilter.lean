import Std

/-!
The exact modulus-7 test for centered fives, with arbitrary signed coordinates.
After the first stretch, the six readings already decide the test at every
later depth. Only avoidance of 7 is at issue here. The two 7-by-7 tables use
ordinary kernel reduction.
-/
namespace PrimeLight.SevenFilter

def reading (a b c d m r : Int) : Int :=
  (m*a - 3*r*d)^2 + 3*(m*b + r*c)^2

def Position (depth : Nat) (m r : Int) : Prop :=
  (m = 1 ∧ (r = -1 ∨ r = 1)) ∨
  ((∃ j : Nat, 1 ≤ j ∧ j ≤ depth ∧ m = 5^j) ∧
    (r = -3 ∨ r = -1 ∨ r = 1 ∨ r = 3))

def Clear (depth : Nat) (a b c d : Int) : Prop :=
  ∀ m r : Int, Position depth m r → reading a b c d m r % 7 ≠ 0

def ExactlyOneZero (x y : Int) : Prop :=
  (x%7 = 0 ∧ y%7 ≠ 0) ∨ (x%7 ≠ 0 ∧ y%7 = 0)

private theorem product (x y : Int) :
    x*y%7 ≠ 0 ↔ x%7 ≠ 0 ∧ y%7 ≠ 0 := by
  have table : ∀ i j : Fin 7, (i.val : Int)*j.val%7 ≠ 0 ↔
      (i.val : Int) ≠ 0 ∧ (j.val : Int) ≠ 0 := by decide
  have h := table ⟨(x%7).toNat,by omega⟩ ⟨(y%7).toNat,by omega⟩
  simp only [Int.toNat_of_nonneg (by omega : 0 ≤ x%7),
    Int.toNat_of_nonneg (by omega : 0 ≤ y%7)] at h
  rw [Int.mul_emod]
  exact h

private theorem sq (k : Int) : k^2 = k*k := by
  rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]

theorem split (x y : Int) :
    (x^2 + 3*y^2)%7 ≠ 0 ↔ (x+2*y)%7 ≠ 0 ∧ (x-2*y)%7 ≠ 0 := by
  rw [← product]
  rw [sq, sq, Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm x (2*y),
      Int.mul_assoc 2 y (2*y), Int.mul_left_comm y 2 y]
  omega

/-- Project Z and δH onto the two roots 2 and -2 of T² + 3 modulo 7. -/
theorem projected (a b c d m r : Int) :
    reading a b c d m r % 7 ≠ 0 ↔
      (m*(a+2*b) + r*(2*c-3*d))%7 ≠ 0 ∧
      (m*(a-2*b) + r*(-2*c-3*d))%7 ≠ 0 := by
  unfold reading
  rw [split, Int.mul_add m, Int.mul_sub m, Int.mul_sub r, Int.mul_sub r,
      Int.mul_add 2, Int.mul_left_comm m 2, Int.mul_left_comm r 2,
      Int.mul_left_comm r (-2), Int.mul_left_comm r 3, Int.mul_assoc 3]
  omega

private theorem reduce (x w m r : Int) (h : (m*x + r*w)%7 ≠ 0) :
    (m*(x%7) + r*(w%7))%7 ≠ 0 := by
  rw [Int.add_emod, Int.mul_emod m, Int.emod_emod, ← Int.mul_emod,
      Int.mul_emod r, Int.emod_emod, ← Int.mul_emod, ← Int.add_emod]
  exact h

/-- For one projection, the six excluded slopes exhaust the nonzero residues. -/
private theorem first (n : Nat) (hn : 1 ≤ n) (x w : Int)
    (h : ∀ m r : Int, Position n m r → (m*x+r*w)%7 ≠ 0) :
    ExactlyOneZero x w := by
  have table : ∀ i j : Fin 7,
      let u := (i.val : Int)
      let v := (j.val : Int)
      (1*u+1*v)%7 ≠ 0 → (1*u+(-1)*v)%7 ≠ 0 →
      (5*u+1*v)%7 ≠ 0 → (5*u+(-1)*v)%7 ≠ 0 →
      (5*u+3*v)%7 ≠ 0 → (5*u+(-3)*v)%7 ≠ 0 →
      (u = 0 ∧ v ≠ 0) ∨ (u ≠ 0 ∧ v = 0) := by decide
  have ht := table ⟨(x%7).toNat,by omega⟩ ⟨(w%7).toNat,by omega⟩
  simp only [Int.toNat_of_nonneg (by omega : 0 ≤ x%7),
    Int.toNat_of_nonneg (by omega : 0 ≤ w%7)] at ht
  have init := fun r hr => reduce _ _ _ _ (h 1 r (.inl ⟨rfl,hr⟩))
  have row := fun r hr => reduce _ _ _ _ (h 5 r (.inr ⟨⟨1,by decide,hn,by decide⟩,hr⟩))
  exact ht (init 1 (by decide)) (init (-1) (by decide))
    (row 1 (by decide)) (row (-1) (by decide)) (row 3 (by decide)) (row (-3) (by decide))

private theorem later (x w m r : Int) (h : ExactlyOneZero x w)
    (hm : m%7 ≠ 0) (hr : r%7 ≠ 0) : (m*x+r*w)%7 ≠ 0 := by
  rw [Int.add_emod]
  rcases h with ⟨hx,hw⟩ | ⟨hx,hw⟩
  · have hp := (product r w).mpr ⟨hr,hw⟩
    rw [Int.mul_emod m,hx,Int.mul_zero,Int.zero_emod,Int.zero_add,Int.emod_emod]
    exact hp
  · have hp := (product m x).mpr ⟨hm,hx⟩
    rw [Int.mul_emod r,hw,Int.mul_zero,Int.zero_emod,Int.add_zero,Int.emod_emod]
    exact hp

private theorem units {n : Nat} {m r : Int} (h : Position n m r) :
    m%7 ≠ 0 ∧ r%7 ≠ 0 := by
  rcases h with ⟨rfl,hr⟩ | ⟨⟨j,hj,hjn,rfl⟩,hr⟩
  · omega
  refine ⟨?_,by omega⟩
  clear hj hjn
  induction j with
  | zero => decide
  | succ j ih =>
    rw [Int.pow_succ]
    exact (product _ _).mpr ⟨ih,by decide⟩

private theorem projected_test (n : Nat) (hn : 1 ≤ n) (a b c d : Int) :
    Clear n a b c d ↔
      ExactlyOneZero (a+2*b) (2*c-3*d) ∧ ExactlyOneZero (a-2*b) (-2*c-3*d) := by
  constructor
  · intro h
    exact ⟨first n hn _ _ (fun i j hij => ((projected _ _ _ _ _ _).mp (h i j hij)).1),
      first n hn _ _ (fun i j hij => ((projected _ _ _ _ _ _).mp (h i j hij)).2)⟩
  · rintro ⟨hu,hv⟩ m r hpos
    obtain ⟨hm,hr⟩ := units hpos
    exact (projected _ _ _ _ _ _).mpr ⟨later _ _ _ _ hu hm hr,later _ _ _ _ hv hm hr⟩

/-- The projected test extends to every pair of coefficients prime to 7. -/
theorem all_units {n : Nat} {a b c d : Int} (hn : 1 ≤ n) (h : Clear n a b c d)
    {m r : Int} (hm : m%7 ≠ 0) (hr : r%7 ≠ 0) : reading a b c d m r % 7 ≠ 0 := by
  obtain ⟨hp,hq⟩ := (projected_test n hn _ _ _ _).mp h
  exact (projected _ _ _ _ _ _).mpr ⟨later _ _ _ _ hp hm hr,later _ _ _ _ hq hm hr⟩

theorem stable (n : Nat) (hn : 1 ≤ n) (a b c d : Int) :
    Clear n a b c d ↔ Clear 1 a b c d := by
  constructor
  · intro h m r hpos
    exact all_units hn h (units hpos).1 (units hpos).2
  · intro h m r hpos
    exact all_units (by decide) h (units hpos).1 (units hpos).2

/-- In each factor exactly one of the midpoint and step coordinates vanishes. -/
theorem exact_test (n : Nat) (hn : 1 ≤ n) (a b c d : Int) :
    Clear n a b c d ↔
      ExactlyOneZero (a+2*b) (c+2*d) ∧ ExactlyOneZero (a-2*b) (c-2*d) := by
  have hp : (c+2*d)%7 = 0 ↔ (2*c-3*d)%7 = 0 := by omega
  have hq : (c-2*d)%7 = 0 ↔ (-2*c-3*d)%7 = 0 := by omega
  rw [projected_test n hn]
  simp only [ExactlyOneZero, Ne, hp, hq]

/-- This covers every prime norm other than 7, and composite norms coprime to 7. -/
theorem ordinary (n : Nat) (hn : 1 ≤ n) (a b c d : Int) (hh : ¬ 7 ∣ c^2+3*d^2) :
    Clear n a b c d ↔ 7 ∣ a ∧ 7 ∣ b := by
  have ⟨hp,hq⟩ := (split c d).mp (fun h => hh (Int.dvd_of_emod_eq_zero h))
  rw [exact_test n hn]
  simp only [ExactlyOneZero, hp, hq, Ne, not_false_eq_true, and_true, and_false, or_false]
  omega

private theorem step7 (c d : Int) (hh : c^2+3*d^2 = 7) :
    ExactlyOneZero (c+2*d) (c-2*d) := by
  have h1 : ¬ ((c+2*d)%7 ≠ 0 ∧ (c-2*d)%7 ≠ 0) := by
    rw [← split, hh]
    decide
  have h2 : ¬ ((c+2*d)%7 = 0 ∧ (c-2*d)%7 = 0) := by
    intro he
    have hc : 7 ∣ c := by omega
    have hd : 7 ∣ d := by omega
    obtain ⟨u,rfl⟩ := hc
    obtain ⟨v,rfl⟩ := hd
    have sq7 (k : Int) : (7*k)^2 = 49*k^2 := by
      rw [sq,sq,Int.mul_assoc 7 k,Int.mul_left_comm k 7 k]
      omega
    rw [sq7,sq7] at hh
    omega
  unfold ExactlyOneZero
  omega

/-- For a step of norm 7, any nonzero b modulo 7 determines exactly one a modulo 7. -/
theorem exceptional (n : Nat) (hn : 1 ≤ n) (a b c d : Int) (hh : c^2+3*d^2 = 7) :
    Clear n a b c d ↔
      b%7 ≠ 0 ∧ a%7 = (if (c-2*d)%7 = 0 then (-2*b)%7 else (2*b)%7) := by
  rw [exact_test n hn]
  unfold ExactlyOneZero
  rcases step7 c d hh with ⟨hp,hq⟩ | ⟨hp,hq⟩
  · rw [if_neg hq]
    omega
  · rw [if_pos hq]
    omega

theorem positive_seven (n : Nat) (hn : 1 ≤ n) (a b : Int) :
    Clear n a b 2 1 ↔ b%7 ≠ 0 ∧ a%7 = (-2*b)%7 := by
  rw [exceptional n hn a b 2 1 (by decide), if_pos (by decide)]

def Prime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ j : Nat, j ∣ p → j = 1 ∨ j = p

/-- The complete dichotomy for prime scales, including every representation of 7. -/
theorem prime_scale (n : Nat) (hn : 1 ≤ n) (a b c d : Int) (h : Nat)
    (hp : Prime h) (he : c^2+3*d^2 = (h : Int)) :
    Clear n a b c d ↔
      if h = 7 then
        b%7 ≠ 0 ∧ a%7 = (if (c-2*d)%7 = 0 then (-2*b)%7 else (2*b)%7)
      else 7 ∣ a ∧ 7 ∣ b := by
  split
  · exact exceptional n hn a b c d (by omega)
  · apply ordinary n hn
    rw [he]
    intro hd
    have hz := hp.2 7 (Int.ofNat_dvd.mp hd)
    omega

#print axioms all_units
#print axioms stable
#print axioms exact_test
#print axioms ordinary
#print axioms exceptional
#print axioms positive_seven
#print axioms prime_scale

end PrimeLight.SevenFilter
