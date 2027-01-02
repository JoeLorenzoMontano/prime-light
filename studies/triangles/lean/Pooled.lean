import Std

/-!
A start is represented by its number of late flags, an integer from 0 to 10.
Each list position is a separate start, even when two counts coincide.
The argument is deterministic and makes no assumption on joint frequencies.
-/
namespace PrimeLight.Pooled

abbrev Mark := Fin 11
abbrev Scale := List Mark

def clear (d : Mark) : Int := if d.val = 0 then 1 else 0

def p6 (d : Mark) : Int :=
  let x : Int := d.val
  (1 - x) * (2 - x) * (3 - x)

def q40 (d d' : Mark) : Int :=
  let e : Int := (d.val : Int) + d'.val
  (1 - e) * (2 - e) * (20 - e)

theorem single : ∀ d : Mark, p6 d ≤ 6 * clear d := by decide
theorem double : ∀ d d' : Mark, 40 * clear d * clear d' ≤ q40 d d' := by decide

/-- Counts of unordered subsets of two and three marked positions. -/
def bin2 (d : Nat) : Int := ↑(d * (d-1) / 2)
def bin3 (d : Nat) : Int := ↑(d * (d-1) * (d-2) / 6)

theorem single_expansion : ∀ d : Mark,
    p6 d = 6 * (1 - (d.val : Int) + bin2 d.val - bin3 d.val) := by decide

theorem double_expansion : ∀ d d' : Mark,
    let e := d.val + d'.val
    q40 d d' = 40 * (1 - (e : Int) + bin2 e) - 6 * bin3 e := by decide

def zeros (ds : Scale) : Int := (ds.map clear).sum
def occupied (ds : Scale) : Int := if zeros ds = 0 then 0 else 1

def first (ds : Scale) : Int := (ds.map p6).sum
def cross (d : Mark) (ds : Scale) : Int := (ds.map (q40 d)).sum

/-- Each head-tail pair contributes twice since q40 is symmetric.
The diagonal is excluded. -/
def ordered : Scale → Int
  | [] => 0
  | d :: ds => 2 * cross d ds + ordered ds

theorem first_le (ds : Scale) : first ds ≤ 6 * zeros ds := by
  induction ds with
  | nil => simp [first, zeros]
  | cons d ds ih =>
    have h := single d
    simp only [first, zeros, List.map_cons, List.sum_cons] at ih ⊢
    omega

theorem cross_ge (d : Mark) (ds : Scale) :
    40 * clear d * zeros ds ≤ cross d ds := by
  induction ds with
  | nil => simp [cross, zeros]
  | cons d' ds ih =>
    have h := double d d'
    simp only [cross, zeros, List.map_cons, List.sum_cons] at ih ⊢
    rw [Int.mul_add]
    omega

theorem ordered_ge (ds : Scale) : 40 * (zeros ds * (zeros ds - 1)) ≤ ordered ds := by
  induction ds with
  | nil => simp [zeros, ordered]
  | cons d ds ih =>
    have h := cross_ge d ds
    have eq : zeros (d :: ds) = clear d + zeros ds := by simp [zeros]
    rw [eq, ordered]
    by_cases hd : d.val = 0
    · simp only [clear, if_pos hd, Int.mul_one, Int.mul_sub, Int.add_mul, Int.one_mul,
        Int.mul_add] at ih h ⊢
      omega
    · simp only [clear, if_neg hd, Int.mul_zero, Int.zero_mul, Int.zero_add] at h ⊢
      omega

/-- Even a signed integer score works if it is nonpositive on empty scales. -/
theorem signed (ds : Scale) (j x : Int) (hj : 0 ≤ j) (hx : zeros ds = 0 → x ≤ 0) :
    2 * (j * x) - x * (x - 1) ≤ j * (j+1) * occupied ds := by
  unfold occupied
  by_cases hz : zeros ds = 0
  · rw [if_pos hz, Int.mul_zero]
    have hx' := hx hz
    have a := Int.mul_nonpos_of_nonneg_of_nonpos hj hx'
    have b : 0 ≤ x * (x - 1) := Int.mul_nonneg_of_nonpos_of_nonpos hx' (by omega)
    omega
  rw [if_neg hz, Int.mul_one]
  have h : 0 ≤ (x-j)*(x-j-1) := by
    by_cases hj : x ≤ j
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact Int.mul_nonneg (by omega) (by omega)
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.mul_one, Int.mul_comm x j] at h ⊢
  omega

/-- Multiply the two cubic sums by 120 to avoid division.
The proof applies to any nonnegative integer j, including j = 2. -/
theorem point (ds : Scale) (j : Int) (hj : 0 ≤ j) :
    40 * (j * first ds) - 3 * ordered ds ≤ 120 * (j * (j+1) * occupied ds) := by
  have lo := Int.mul_le_mul_of_nonneg_left (first_le ds) hj
  rw [Int.mul_left_comm j 6] at lo
  have hi := ordered_ge ds
  have h := signed ds j (zeros ds) hj (by omega)
  omega

def total (f : Scale → Int) (ss : List Scale) : Int := (ss.map f).sum

/-- Divide by 120 j(j+1) and the number of scales when both are positive. -/
theorem coverage (ss : List Scale) (j : Int) (hj : 0 ≤ j) :
    40 * (j * total first ss) - 3 * total ordered ss ≤
      120 * (j * (j+1) * total occupied ss) := by
  induction ss with
  | nil => simp [total]
  | cons ds ss ih =>
    have h := point ds j hj
    simp only [total, List.map_cons, List.sum_cons] at ih ⊢
    rw [Int.mul_add j (first ds), Int.mul_add (j * (j+1)) (occupied ds)]
    omega

def linear (ds : Scale) : Int := (ds.map (fun d => 1 - (d.val : Int))).sum

theorem linear_le (ds : Scale) : linear ds ≤ zeros ds := by
  induction ds with
  | nil => simp [linear, zeros]
  | cons d ds ih =>
    have h : 1 - (d.val : Int) ≤ clear d := by unfold clear; split <;> omega
    simp only [linear, zeros, List.map_cons, List.sum_cons] at ih ⊢
    omega

theorem signed_coverage (ss : List Scale) (j : Int) (hj : 0 ≤ j)
    (u : Scale → Int) (hu : ∀ ds, zeros ds = 0 → u ds ≤ 0) :
    2 * (j * total u ss) - total (fun ds => u ds * (u ds - 1)) ss ≤
      j * (j+1) * total occupied ss := by
  induction ss with
  | nil => simp [total]
  | cons ds ss ih =>
    have h := signed ds j (u ds) hj (hu ds)
    simp only [total, List.map_cons, List.sum_cons] at ih ⊢
    rw [Int.mul_add j (u ds), Int.mul_add (j * (j+1)) (occupied ds)]
    omega

/-- A second certificate uses the signed linear score and its square. -/
theorem linear_coverage (ss : List Scale) (j : Int) (hj : 0 ≤ j) :
    2 * (j * total linear ss) - total (fun ds => linear ds * (linear ds - 1)) ss ≤
      j * (j+1) * total occupied ss := by
  apply signed_coverage ss j hj linear
  intro ds hz
  have h := linear_le ds
  omega

#print axioms single_expansion
#print axioms double_expansion
#print axioms first_le
#print axioms ordered_ge
#print axioms coverage
#print axioms signed_coverage
#print axioms linear_coverage
end PrimeLight.Pooled
