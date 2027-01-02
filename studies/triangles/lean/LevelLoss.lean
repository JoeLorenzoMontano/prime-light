import Std

/-!
Follow a level k through a finite sequence of screens on each scale.
At k = 1 this counts occupied scales. A flag is a failing position
of an entering row. Multiple flags can occur on the same row.
No primality or probabilistic assumption is used.
-/
namespace PrimeLight.LevelLoss

def tail (k n : Nat) : Nat := if k ≤ n then 1 else 0
def charge (k n f : Nat) : Nat := if k = n then f else 0
def pairs (n : Nat) : Nat := n * (n - 1) / 2

/-- The row count drops by at most the flag total. No drop implies no flags.
The proof thus works with any finite number of positions per row. -/
def Valid (n m f : Nat) : Prop := m ≤ n ∧ n - m ≤ f ∧ (m = n → f = 0)

theorem ten {n m f : Nat} (hm : m ≤ n) (lo : n - m ≤ f)
    (hi : f ≤ 10 * (n - m)) : Valid n m f := by
  unfold Valid
  omega

/-- Each entering row supplies its flag count. It remains iff this count is zero. -/
theorem of_rows (xs : List Nat) :
    Valid xs.length (xs.filter (· == 0)).length xs.sum := by
  induction xs with
  | nil => simp [Valid]
  | cons x xs ih =>
    by_cases h : x = 0
    · subst x
      simp [Valid] at ih ⊢
      exact ih
    · simp [Valid, h] at ih ⊢
      omega

theorem pair_bound (n : Nat) : n - 1 ≤ pairs n := by
  unfold pairs
  by_cases h : 2 ≤ n
  · have := Nat.mul_le_mul_right (n - 1) h
    omega
  · omega

/-- When more than k rows enter, falling below k requires two or more
different lost rows. This correction never charges two flags on one row. -/
def skip (k n m : Nat) : Nat := if k < n then pairs (n - m) else 0

/-- Only an entry count equal to k can overcharge the loss of level k. -/
def excess (k n f : Nat) : Nat := if k = n then f - 1 else 0

theorem stage {k n m f : Nat} (h : Valid n m f) :
    tail k n ≤ tail k m + charge k n f + skip k n m ∧
    tail k m + charge k n f ≤ tail k n + excess k n f := by
  obtain ⟨hm, hlo, hzero⟩ := h
  have := pair_bound (n - m)
  unfold tail charge skip excess
  repeat' split
  all_goals omega

theorem stage_error {k n m f : Nat} (h : Valid n m f) :
    ((tail k n : Int) - tail k m - charge k n f).natAbs ≤ pairs f := by
  obtain ⟨hm, hlo, hzero⟩ := h
  have := pair_bound f
  unfold tail charge
  repeat' split
  all_goals omega

/-- Sum a statistic over levels 1 through r. -/
def levels (g : Nat → Nat) : Nat → Nat
  | 0 => 0
  | r + 1 => levels g r + g (r + 1)

/-- The total error over all levels up to any cutoff is at most twice
the number of unordered flag pairs. -/
theorem all_levels {n m f : Nat} (h : Valid n m f) (r : Nat) :
    levels (fun k => ((tail k n : Int) - tail k m - charge k n f).natAbs) r
      ≤ 2 * pairs f := by
  obtain ⟨hm, hlo, hzero⟩ := h
  have eq :
      levels (fun k => ((tail k n : Int) - tail k m - charge k n f).natAbs) r =
        if n ≤ r then (n - m - 1) + (f - 1) else r - m := by
    induction r with
    | zero =>
      simp only [levels]
      split <;> omega
    | succ r ih =>
      rw [levels, ih]
      unfold tail charge
      repeat' split
      all_goals omega
  rw [eq]
  have := pair_bound f
  split <;> omega

/-- A scale is observed from an initial row count through a sequence
of screens. Different scales may use different sequence lengths. -/
structure Screen where
  remaining : Nat
  flags : Nat

def linked : Nat → List Screen → Prop
  | _, [] => True
  | n, s :: ss => Valid n s.remaining s.flags ∧ linked s.remaining ss

def finalCount : Nat → List Screen → Nat
  | n, [] => n
  | _, s :: ss => finalCount s.remaining ss

def total (g : Nat → Nat → Nat → Nat) : Nat → List Screen → Nat
  | _, [] => 0
  | n, s :: ss => g n s.remaining s.flags + total g s.remaining ss

def predicted (k : Nat) := total (fun n _ f => charge k n f)
def skipped (k : Nat) := total (fun n m _ => skip k n m)
def extra (k : Nat) := total (fun n _ f => excess k n f)

/-- Stage charges telescope. The terminal count need not be positive. -/
theorem sequence_bounds (k : Nat) {n : Nat} {ss : List Screen} (h : linked n ss) :
    tail k n ≤ tail k (finalCount n ss) + predicted k n ss + skipped k n ss ∧
    tail k (finalCount n ss) + predicted k n ss ≤ tail k n + extra k n ss := by
  induction ss generalizing n with
  | nil => simp [finalCount, predicted, skipped, extra, total]
  | cons s ss ih =>
    obtain ⟨h₁, h₂⟩ := h
    have first := stage (k := k) h₁
    have rest := ih h₂
    simp only [finalCount, predicted, skipped, extra, total] at rest ⊢
    omega

structure Path where
  initial : Nat
  screens : List Screen
  valid : linked initial screens

def starting (k : Nat) (p : Path) := tail k p.initial
def terminal (k : Nat) (p : Path) := tail k (finalCount p.initial p.screens)
def sumOver (g : Path → Nat) (ps : List Path) := (ps.map g).sum

/-- For k = 1 the terminal sum counts occupied scales. The lower
bound for this sum charges flags when a single row enters, plus
pairs of lost rows on scales entering with more than one row. -/
theorem pooled (k : Nat) (ps : List Path) :
    let P := sumOver (fun p => predicted k p.initial p.screens) ps
    let B := sumOver (fun p => skipped k p.initial p.screens) ps
    let E := sumOver (fun p => extra k p.initial p.screens) ps
    sumOver (starting k) ps ≤ sumOver (terminal k) ps + P + B ∧
    sumOver (terminal k) ps + P ≤ sumOver (starting k) ps + E := by
  induction ps with
  | nil => simp [sumOver]
  | cons p ps ih =>
    have a := sequence_bounds k p.valid
    simp only [sumOver, List.map_cons, List.sum_cons, starting, terminal] at ih ⊢
    omega

#print axioms ten
#print axioms of_rows
#print axioms stage
#print axioms stage_error
#print axioms all_levels
#print axioms sequence_bounds
#print axioms pooled
end PrimeLight.LevelLoss
