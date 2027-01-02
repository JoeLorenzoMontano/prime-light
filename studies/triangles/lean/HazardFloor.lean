import Std

/-!
Finite lower bounds for survivor counts. The same units must be used for
the counts, flag totals and loss cap. The proposed flag rate is a/d and
the one-stage allowance on the flag total is e/d. All divisions below
are cleared, including the case of zero surviving tuples.
-/
namespace PrimeLight.HazardFloor

structure Stage where
  next : Nat
  flags : Nat
  a : Nat
  d : Nat
  e : Nat
  positive : 0 < d

/-- Every lost tuple has a flag. The total drop is at most B, which
follows in particular if the number of flags is at most B. -/
def Valid (B m : Nat) : List Stage → Prop
  | [] => True
  | s :: ss => m ≤ s.next + s.flags ∧ m ≤ s.next + B ∧
      s.d * s.flags ≤ s.a * m + s.e ∧ Valid B s.next ss

def actual (m : Nat) : List Stage → Nat
  | [] => m
  | s :: ss => actual s.next ss

def num : List Stage → Nat
  | [] => 1
  | s :: ss => s.d * num ss

def den : List Stage → Nat
  | [] => 1
  | s :: ss => (s.d + s.a) * den ss

/-- After division by den each e/(d+a) is multiplied by all later
factors d/(d+a). -/
def cost : List Stage → Nat
  | [] => 0
  | s :: ss => s.e * num ss + (s.d + s.a) * cost ss

theorem factors (ss : List Stage) : 0 < num ss ∧ num ss ≤ den ss := by
  induction ss with
  | nil => simp [num, den]
  | cons s ss ih =>
    exact ⟨Nat.mul_pos s.positive ih.1, Nat.mul_le_mul (Nat.le_add_right _ _) ih.2⟩

theorem step (s : Stage) (B m : Nat)
    (loss : m ≤ s.next + s.flags) (cap : m ≤ s.next + B)
    (rate : s.d * s.flags ≤ s.a * m + s.e) :
    s.d * (m + B) ≤ (s.d + s.a) * (s.next + B) + s.e := by
  have h := Nat.mul_le_mul_left s.d loss
  have k := Nat.mul_le_mul_left s.a cap
  rw [Nat.mul_add] at h
  rw [Nat.add_mul, Nat.mul_add s.d, Nat.mul_add s.d]
  omega

/-- The survivor count plus B dominates the initial count plus B
times the rational product, less the discounted allowance. -/
theorem floor_bound (ss : List Stage) (B m : Nat) (h : Valid B m ss) :
    (m + B) * num ss ≤ (actual m ss + B) * den ss + cost ss := by
  induction ss generalizing m with
  | nil => simp [num, den, actual, cost]
  | cons s ss ih =>
    obtain ⟨loss, cap, rate, rest⟩ := h
    have first := Nat.mul_le_mul_right (num ss) (step s B m loss cap rate)
    have tail := Nat.mul_le_mul_left (s.d + s.a) (ih s.next rest)
    rw [Nat.add_mul] at first
    rw [Nat.mul_add] at tail
    simp only [actual, num, den, cost, Nat.mul_assoc, Nat.mul_comm,
      Nat.mul_left_comm] at first tail ⊢
    omega

/-- With zero stage allowances the discounted cost vanishes. -/
theorem zero_cost (ss : List Stage) (h : ∀ s ∈ ss, s.e = 0) : cost ss = 0 := by
  induction ss with
  | nil => rfl
  | cons s ss ih =>
    have head := h s (by simp)
    have tail := ih (fun t ht => h t (by simp [ht]))
    simp [cost, head, tail]

theorem exact_floor (ss : List Stage) (B m : Nat) (h : Valid B m ss)
    (hz : ∀ s ∈ ss, s.e = 0) :
    (m + B) * num ss ≤ (actual m ss + B) * den ss := by
  simpa [zero_cost ss hz] using floor_bound ss B m h

/-- Each entry of bs counts flags on one entering tuple. A tuple
survives exactly when its entry is zero. An empty stage has rate 0/1. -/
def measured (bs : List Nat) : Stage where
  next := (bs.filter (· == 0)).length
  flags := bs.sum
  a := bs.sum
  d := max 1 bs.length
  e := 0
  positive := by omega

def Linked (B m : Nat) : List (List Nat) → Prop
  | [] => True
  | bs :: rest => m = bs.length ∧ m ≤ (measured bs).next + B ∧
      Linked B (measured bs).next rest

private theorem count_loss (bs : List Nat) :
    bs.length ≤ (bs.filter (· == 0)).length + bs.sum := by
  induction bs with
  | nil => simp
  | cons b bs ih =>
    by_cases h : b = 0
    · subst b
      simp at ih ⊢
      omega
    · simp [h] at ih ⊢
      omega

theorem measured_floor (rows : List (List Nat)) (B m : Nat)
    (h : Linked B m rows) :
    (m + B) * num (rows.map measured) ≤
      (actual m (rows.map measured) + B) * den (rows.map measured) := by
  apply exact_floor
  · induction rows generalizing m with
    | nil => trivial
    | cons bs rest ih =>
      obtain ⟨rfl, cap, link⟩ := h
      refine ⟨count_loss bs, cap, ?_, ih _ link⟩
      cases bs with
      | nil => simp [measured]
      | cons b bs =>
        have hpos : 1 ≤ (b :: bs).length := by simp
        simp only [measured, Nat.max_eq_right hpos, Nat.add_zero]
        exact Nat.le_of_eq (Nat.mul_comm _ _)
  · intro s hs
    obtain ⟨bs, _, rfl⟩ := List.mem_map.mp hs
    rfl

#print axioms factors
#print axioms step
#print axioms floor_bound
#print axioms exact_floor
#print axioms measured_floor
end PrimeLight.HazardFloor
