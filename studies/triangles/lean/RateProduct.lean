import Std

/-! Finite comparison of a rate forecast with a measured trajectory.
All rational denominators are cleared. The fields p and d specify the
forecast retention p/d at one stage. The two empty weights below use
the independent-row reference model. No independence claim is proved. -/

namespace PrimeLight.RateProduct

structure Stage where
  p : Int
  d : Int
  count : Int
  valid : 0 ≤ p ∧ p ≤ d ∧ 0 < d

def num : List Stage → Int
  | [] => 1
  | s :: ss => s.p * num ss

def den : List Stage → Int
  | [] => 1
  | s :: ss => s.d * den ss

def actual (n : Int) : List Stage → Int
  | [] => n
  | s :: ss => actual s.count ss

def error (n : Int) (s : Stage) := s.count*s.d - n*s.p

/-- Dividing by den gives the sum of signed one-stage errors,
each multiplied by all subsequent retention rates. -/
def weighted (n : Int) : List Stage → Int
  | [] => 0
  | s :: ss => error n s * num ss + s.d * weighted s.count ss

/-- Dividing by den gives the sum of absolute one-stage errors. -/
def budget (n : Int) : List Stage → Int
  | [] => 0
  | s :: ss => (error n s).natAbs * den ss + s.d * budget s.count ss

theorem rates (ss : List Stage) :
    0 ≤ num ss ∧ num ss ≤ den ss ∧ 0 < den ss := by
  induction ss with
  | nil => simp [num, den]
  | cons s ss ih =>
    obtain ⟨l, h, p⟩ := s.valid
    obtain ⟨a, b, c⟩ := ih
    exact ⟨Int.mul_nonneg l a, Int.mul_le_mul h b a (by omega), Int.mul_pos p c⟩

theorem telescope (n : Int) (ss : List Stage) :
    actual n ss * den ss - n * num ss = weighted n ss := by
  induction ss generalizing n with
  | nil => simp [actual, num, den, weighted]
  | cons s ss ih =>
    simp only [actual, den, num, weighted, ← ih s.count, error, Int.sub_mul,
      Int.mul_sub, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega

private theorem product_abs (x y : Int) (h : 0 ≤ y) :
    ((x*y).natAbs : Int) = (x.natAbs : Int)*y := by
  rw [Int.natAbs_mul, Int.natCast_mul, Int.natAbs_of_nonneg h]

private theorem sum_abs (x y : Int) :
    ((x+y).natAbs : Int) ≤ (x.natAbs : Int) + y.natAbs := by
  have := Int.natAbs_add_le x y
  omega

theorem contraction (n : Int) (ss : List Stage) :
    ((weighted n ss).natAbs : Int) ≤ budget n ss := by
  induction ss generalizing n with
  | nil => simp [weighted, budget]
  | cons s ss ih =>
    obtain ⟨a,b,_⟩ := rates ss
    have d : 0 ≤ s.d := Int.le_of_lt s.valid.2.2
    simp only [weighted, budget]
    apply Int.le_trans (sum_abs _ _)
    rw [product_abs _ _ a, Int.mul_comm s.d (weighted s.count ss), product_abs _ _ d]
    apply Int.add_le_add
    · exact Int.mul_le_mul_of_nonneg_left b (by omega)
    · rw [Int.mul_comm _ s.d]
      exact Int.mul_le_mul_of_nonneg_left (ih s.count) d

private theorem bounded_pow (m : Nat) (x k : Int) (h : 0 ≤ x) (u : x ≤ k) :
    x^m ≤ k^m := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Int.pow_succ, Int.pow_succ]
    exact Int.mul_le_mul ih u h (Int.pow_nonneg (by omega))

private theorem power_error (m : Nat) (x y k : Int)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (ux : x ≤ k) (uy : y ≤ k) :
    k * ((x^m-y^m).natAbs : Int) ≤ (m : Int) * k^m * (x-y).natAbs := by
  have hk : 0 ≤ k := by omega
  induction m with
  | zero => simp
  | succ m ih =>
    have id : x^(m+1)-y^(m+1) = (x^m-y^m)*x + (x-y)*y^m := by
      rw [Int.pow_succ, Int.pow_succ, Int.sub_mul, Int.sub_mul, Int.mul_comm x (y^m),
        Int.mul_comm y (y^m)]
      omega
    rw [id]
    apply Int.le_trans (Int.mul_le_mul_of_nonneg_left (sum_abs _ _) hk)
    rw [product_abs _ _ hx, product_abs _ _ (Int.pow_nonneg hy), Int.mul_add]
    have h₁ := Int.mul_le_mul ih ux hx
      (Int.le_trans (Int.mul_nonneg hk (by omega)) ih)
    have h₂ := Int.mul_le_mul_of_nonneg_left
      (Int.mul_le_mul_of_nonneg_left (bounded_pow m y k hy uy)
        (show 0 ≤ ((x-y).natAbs : Int) by omega)) hk
    simp only [Int.pow_succ, Int.natCast_succ, Int.add_mul, Int.one_mul]
    simp only [Int.mul_assoc,
      Int.mul_comm, Int.mul_left_comm] at h₁ h₂ ⊢
    omega

/-- For n positive divide by K^(m+1). The discrepancy between reference
empty probabilities for m rows is at most m times the absolute signed
error in the trained completion probability. The measured counts are
used only to estimate a rate, not to assume any true sample law. -/
theorem empty (n : Int) (ss : List Stage) (m : Nat)
    (hn : 0 < n) (h : 0 ≤ actual n ss ∧ actual n ss ≤ n) :
    let K := n * den ss
    K * (((K - n*num ss)^m - (K - actual n ss * den ss)^m).natAbs : Int) ≤
      (m : Int) * K^m * (weighted n ss).natAbs := by
  obtain ⟨a,b,p⟩ := rates ss
  have nc := Int.mul_nonneg (Int.le_of_lt hn) a
  have ne := Int.mul_le_mul_of_nonneg_left b (Int.le_of_lt hn)
  have ac := Int.mul_nonneg h.1 (Int.le_of_lt p)
  have ae := Int.mul_le_mul_of_nonneg_right h.2 (Int.le_of_lt p)
  let K := n * den ss
  have id : (K - n*num ss) - (K - actual n ss * den ss) = weighted n ss := by
    rw [← telescope]
    omega
  dsimp only
  rw [← id]
  apply power_error <;> omega

#print axioms rates
#print axioms telescope
#print axioms contraction
#print axioms empty

end PrimeLight.RateProduct
