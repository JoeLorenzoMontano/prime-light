import Std

/-!
A failed center can remove several entering rows. Use one group
size for each failed center, counting overlaps between centers.
No assumptions about the distribution of flags or primes are made.
-/
namespace PrimeLight.SharedLoss

/-- A drop by d from n crosses threshold k. -/
def cross (n d k : Nat) : Nat := if n - d < k ∧ k ≤ n then 1 else 0

/-- The predicted crossings use only entering counts and individual groups. -/
def charge (n k : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => cross n x k + charge n k xs

/-- d is the number of distinct rows removed. Each group is contained
in their union and the union has size at most the sum of group sizes. -/
def Valid (n d : Nat) (xs : List Nat) : Prop :=
  d ≤ n ∧ d ≤ xs.sum ∧ ∀ x ∈ xs, x ≤ d

def pairs (b : Nat) := b * (b - 1) / 2

theorem pair_bound (b : Nat) : b - 1 ≤ pairs b := by
  unfold pairs
  by_cases h : 2 ≤ b
  · have := Nat.mul_le_mul_right (b - 1) h
    omega
  · omega

private theorem contained {n k d : Nat} {xs : List Nat} (h : ∀ x ∈ xs, x ≤ d) :
    charge n k xs ≤ xs.length ∧ (cross n d k = 0 → charge n k xs = 0) := by
  induction xs with
  | nil => simp [charge]
  | cons x xs ih =>
    obtain ⟨hx, hs⟩ := List.forall_mem_cons.mp h
    have hmore := ih hs
    have hm : cross n x k ≤ cross n d k := by
      unfold cross
      repeat' split
      all_goals omega
    have hc : cross n d k ≤ 1 := by unfold cross; split <;> omega
    simp only [charge, List.length_cons]
    omega

/-- The number of disagreements at one threshold, with multiplicity,
is bounded by the number of groups minus one, truncated at zero. -/
theorem threshold {n d : Nat} {xs : List Nat} (h : Valid n d xs) (k : Nat) :
    ((cross n d k : Int) - charge n k xs).natAbs ≤ xs.length - 1 := by
  obtain ⟨hd, hsum, hsub⟩ := h
  cases xs with
  | nil =>
    simp only [List.sum_nil] at hsum
    have : d = 0 := by omega
    simp [this, charge, cross]
  | cons x xs =>
    cases xs with
    | nil =>
      have hx := hsub x (by simp)
      simp only [List.sum_cons, List.sum_nil] at hsum
      have : x = d := by omega
      simp [this, charge]
    | cons y ys =>
      have := contained (n := n) (k := k) hsub
      have hc : cross n d k ≤ 1 := by unfold cross; split <;> omega
      simp only [List.length_cons] at this ⊢
      omega

theorem stage_error {n d : Nat} {xs : List Nat} (h : Valid n d xs) (k : Nat) :
    ((cross n d k : Int) - charge n k xs).natAbs ≤ pairs xs.length :=
  Nat.le_trans (threshold h k) (pair_bound xs.length)

/-- Sum a statistic over the levels 1 through r. -/
def levels (g : Nat → Nat) : Nat → Nat
  | 0 => 0
  | r + 1 => levels g r + g (r + 1)

private theorem crossings (n d r : Nat) :
    levels (cross n d) r = min r n - min r (n - d) := by
  induction r with
  | zero => simp [levels]
  | succ r ih =>
    rw [levels, ih]
    unfold cross
    split <;> omega

private theorem charges (n r : Nat) (xs : List Nat) :
    levels (fun k => charge n k xs) r ≤ xs.sum := by
  induction xs with
  | nil =>
    induction r with
    | zero => simp [levels]
    | succ r ih => simp [levels, charge] at ih ⊢; exact ih
  | cons x xs ih =>
    have eq : levels (fun k => charge n k (x :: xs)) r =
        levels (cross n x) r + levels (fun k => charge n k xs) r := by
      clear ih
      induction r with
      | zero => rfl
      | succ r ih =>
        simp only [levels, charge]
        simp only [charge] at ih
        omega
    rw [eq, crossings, List.sum_cons]
    omega

/-- Retain the first group's contribution exactly. The two residual
counts, real and predicted, each sum to at most the remaining mass. -/
theorem residual {n d x : Nat} {xs : List Nat} (h : Valid n d (x :: xs)) (r : Nat) :
    levels (fun k => ((cross n d k : Int) - charge n k (x :: xs)).natAbs) r
      ≤ 2 * xs.sum := by
  obtain ⟨hd, hsum, hsub⟩ := h
  have hx := hsub x (by simp)
  have aux :
      levels (fun k => ((cross n d k : Int) - charge n k (x :: xs)).natAbs) r +
        levels (cross n x) r ≤
      levels (cross n d) r + levels (fun k => charge n k xs) r := by
    induction r with
    | zero => simp [levels]
    | succ r ih =>
      simp only [levels, charge]
      simp only [charge] at ih
      have hm : cross n x (r+1) ≤ cross n d (r+1) := by
        unfold cross
        repeat' split
        all_goals omega
      omega
  rw [crossings, crossings] at aux
  rw [List.sum_cons] at hsum
  have := charges n r xs
  omega

private theorem sum_cap {xs : List Nat} (h : ∀ x ∈ xs, x ≤ 10) :
    xs.sum ≤ 10 * xs.length := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hx, hs⟩ := List.forall_mem_cons.mp h
    have := ih hs
    rw [List.sum_cons, List.length_cons]
    omega

/-- The sum of absolute crossing errors up to any threshold is at
most twenty times the number of unordered pairs of failed centers. -/
theorem all_levels {n d : Nat} {xs : List Nat} (h : Valid n d xs)
    (cap : ∀ x ∈ xs, x ≤ 10) (r : Nat) :
    levels (fun k => ((cross n d k : Int) - charge n k xs).natAbs) r
      ≤ 20 * pairs xs.length := by
  cases xs with
  | nil =>
    induction r with
    | zero => simp [levels]
    | succ r ih =>
      have zero := threshold h (r + 1)
      rw [levels]
      simp only [List.length_nil] at zero
      omega
  | cons x xs =>
    have first := residual h r
    have rest := sum_cap (List.forall_mem_cons.mp cap).2
    have q := pair_bound (x :: xs).length
    simp only [List.length_cons] at q ⊢
    omega

#print axioms threshold
#print axioms stage_error
#print axioms residual
#print axioms all_levels
end PrimeLight.SharedLoss
