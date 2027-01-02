import Std

/-!
A scale is a list of late flag counts (0 through 10). A missing scale
has no zero count, including when the list is empty. The upper bound
on misses only requires a cubic sum and the first two moments of a
linear sum. This file proves no distributional input.
-/
namespace PrimeLight.CubicGate

abbrev Mark := Fin 11
abbrev Scale := List Mark

def y (d : Mark) : Int := 2 - (d.val : Int)

def r (d : Mark) : Int :=
  let x : Int := d.val
  x * (x-2) * (x-3) / 2

theorem expansion : ∀ d : Mark,
    let x := d.val
    r d = (x : Int) - 2 * (↑(x * (x-1) / 2) : Int) +
      3 * (↑(x * (x-1) * (x-2) / 6) : Int) := by decide

theorem row : ∀ d : Mark, 0 ≤ r d ∧ (d ≠ 0 → y d ≤ r d) := by decide

def Y (ds : Scale) : Int := (ds.map y).sum
def R (ds : Scale) : Int := (ds.map r).sum
def missing (ds : Scale) : Int := if 0 ∈ ds then 0 else 1

theorem gate (ds : Scale) : 0 ≤ R ds ∧ (0 ∉ ds → Y ds ≤ R ds) := by
  induction ds with
  | nil => simp [R, Y]
  | cons d ds ih =>
    have h := row d
    constructor
    · simp only [R, List.map_cons, List.sum_cons]
      exact Int.add_nonneg h.1 ih.1
    · intro hn
      have hd : d ≠ 0 := fun e => hn (List.mem_cons.mpr (.inl e.symm))
      have hs : 0 ∉ ds := fun e => hn (List.mem_cons.mpr (.inr e))
      simp only [R, Y, List.map_cons, List.sum_cons]
      exact Int.add_le_add (h.2 hd) (ih.2 hs)

def sq (x : Int) := x * x

theorem sq_nonneg (x : Int) : 0 ≤ sq x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

/-- The slack is 2D(B-A) + (A-C+D)² for A ≤ B. -/
theorem square_bound (A B C D : Int) (h : A ≤ B) (hd : 0 ≤ D) :
    D * (C+C-D) ≤ (D+D) * B + sq (A-C) := by
  have hh := Int.mul_le_mul_of_nonneg_left h (Int.add_nonneg hd hd)
  have hs := sq_nonneg (A-C+D)
  simp only [sq, Int.mul_sub, Int.sub_mul, Int.add_mul, Int.mul_add,
    Int.mul_comm A D, Int.mul_comm C D] at hh hs ⊢
  omega

/-- Divide by W² for center c=C/W and offset δ=D/W. -/
theorem point (ds : Scale) (C D W : Int) (hd : 0 ≤ D) (hw : 0 < W) :
    D * (C+C-D) * missing ds ≤ (D+D) * (W * R ds) + sq (W * Y ds - C) := by
  have h := gate ds
  unfold missing
  by_cases hz : 0 ∈ ds
  · rw [if_pos hz, Int.mul_zero]
    exact Int.add_nonneg
      (Int.mul_nonneg (Int.add_nonneg hd hd) (Int.mul_nonneg (by omega) h.1)) (sq_nonneg _)
  · rw [if_neg hz, Int.mul_one]
    exact square_bound _ _ _ _ (Int.mul_le_mul_of_nonneg_left (h.2 hz) (by omega)) hd

def total (f : Scale → Int) (ss : List Scale) : Int := (ss.map f).sum

/-- For a positive coefficient D(2C-D), this bounds the number of misses
from above for any finite collection of scales. Repetitions are allowed. -/
theorem miss_bound (ss : List Scale) (C D W : Int) (hd : 0 ≤ D) (hw : 0 < W) :
    D * (C+C-D) * total missing ss ≤
      (D+D) * (W * total R ss) + total (fun ds => sq (W * Y ds - C)) ss := by
  induction ss with
  | nil => simp [total]
  | cons ds ss ih =>
    have h := point ds C D W hd hw
    simp only [total, List.map_cons, List.sum_cons] at ih ⊢
    rw [Int.mul_add (D * (C+C-D)) (missing ds), Int.mul_add W (R ds),
      Int.mul_add (D+D) (W * R ds)]
    omega

#print axioms expansion
#print axioms gate
#print axioms square_bound
#print axioms miss_bound
end PrimeLight.CubicGate
