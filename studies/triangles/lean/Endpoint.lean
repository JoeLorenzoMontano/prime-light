import Std

/-!
The deterministic part of the late-screen comparison. The input is an ordered
list after screening. A label is a center shared by all the rows containing it.
The algorithm inspects at most the given number of rows. No probability law
or independence is assumed. This file does not prove a sieve estimate.
-/

namespace PrimeLight.Endpoint

variable {α β : Type} [DecidableEq α]

/-- A list with the same elements, each occurring once. -/
def distinct : List α → List α
  | [] => []
  | x :: xs =>
      let t := distinct xs
      if x ∈ t then t else x :: t

theorem mem_distinct (a : α) (xs : List α) :
    a ∈ distinct xs ↔ a ∈ xs := by
  induction xs with
  | nil => simp [distinct]
  | cons x xs ih =>
    simp only [distinct]
    split
    · rename_i hx
      rw [List.mem_cons, ← ih]
      constructor
      · exact Or.inr
      · rintro (rfl | h)
        · exact hx
        · exact h
    · simp [ih]

theorem nodup_distinct (xs : List α) : (distinct xs).Nodup := by
  induction xs with
  | nil => exact List.nodup_nil
  | cons x xs ih =>
    simp only [distinct]
    split
    · exact ih
    · exact List.nodup_cons.mpr ⟨by assumption, ih⟩

variable (labels : β → List α) (bad : α → Bool)

def firstBad (z : β) : Option α := (labels z).find? bad

def keep (a : α) (z : β) : Bool := decide (a ∉ labels z)

def exactFirst (xs : List β) : Option β :=
  xs.find? (fun z => (firstBad labels bad z).isNone)

/-- Zero checks means returning the first remaining row, including none.
After a failed check remove all rows sharing that bad label. -/
def inspect : Nat → List β → Option β
  | 0, xs => xs.head?
  | _ + 1, [] => none
  | n + 1, z :: zs =>
    match firstBad labels bad z with
    | none => some z
    | some a => inspect n (zs.filter (keep labels a))

def failures (xs : List β) : List α := distinct ((xs.flatMap labels).filter bad)

theorem mem_failures (a : α) (xs : List β) :
    a ∈ failures labels bad xs ↔ (∃ z ∈ xs, a ∈ labels z) ∧ bad a = true := by
  rw [failures, mem_distinct, List.mem_filter, List.mem_flatMap]

theorem delete_preserves {a : α} (ha : bad a = true) (xs : List β) :
    exactFirst labels bad (xs.filter (keep labels a)) = exactFirst labels bad xs := by
  unfold exactFirst
  rw [List.find?_filter]
  congr 1
  funext z
  by_cases h : a ∈ labels z
  · have hf : firstBad labels bad z ≠ none := by
      intro hn
      exact (List.find?_eq_none.mp hn) a h ha
    cases hx : firstBad labels bad z with
    | none => contradiction
    | some b => simp
  · cases hx : firstBad labels bad z <;> simp [keep, h]

/-- A cover can have extra labels or repeats. We delete the failed one
from the cover also, so each failed inspection spends at least one unit. -/
theorem exact_of_cover (n : Nat) (xs : List β) (cover : List α)
    (small : cover.length ≤ n)
    (covers : ∀ z ∈ xs, ∀ a ∈ labels z, bad a = true → a ∈ cover) :
    inspect labels bad n xs = exactFirst labels bad xs := by
  induction n generalizing xs cover with
  | zero =>
    cases xs with
    | nil => rfl
    | cons z zs =>
      have hc : cover = [] := List.eq_nil_of_length_eq_zero (by omega)
      have ht : firstBad labels bad z = none := by
        apply List.find?_eq_none.mpr
        intro a ha hb
        have := covers z (by simp) a ha hb
        simp [hc] at this
      simp [inspect, exactFirst, List.find?_cons, ht]
  | succ n ih =>
    cases xs with
    | nil => rfl
    | cons z zs =>
      cases ht : firstBad labels bad z with
      | none => simp [inspect, exactFirst, List.find?_cons, ht]
      | some a =>
        have hb : bad a = true := List.find?_some ht
        have hm : a ∈ labels z := List.mem_of_find?_eq_some ht
        have ha := covers z (by simp) a hm hb
        let rest := cover.filter (fun c => decide (c ≠ a))
        have lt : rest.length < cover.length := by
          apply List.length_filter_lt_length_iff_exists.mpr
          exact ⟨a, ha, by simp⟩
        have step := ih (zs.filter (keep labels a)) rest (by omega) (by
          intro y hy b hyb hbb
          obtain ⟨hy', hk⟩ := List.mem_filter.mp hy
          have hn : a ∉ labels y := of_decide_eq_true hk
          have hne : b ≠ a := by
            intro he
            exact hn (he ▸ hyb)
          exact List.mem_filter.mpr
            ⟨covers y (List.mem_cons_of_mem _ hy') b hyb hbb, decide_eq_true hne⟩)
        rw [delete_preserves labels bad hb] at step
        simp only [inspect, ht, exactFirst, List.find?_cons, Option.isNone_some]
        exact step

theorem exact_of_budget (n : Nat) (xs : List β)
    (h : (failures labels bad xs).length ≤ n) :
    inspect labels bad n xs = exactFirst labels bad xs := by
  apply exact_of_cover labels bad n xs _ h
  intro z hz a ha hb
  exact (mem_failures labels bad a xs).mpr ⟨⟨z,hz,ha⟩,hb⟩

theorem error_requires_more (n : Nat) (xs : List β)
    (h : inspect labels bad n xs ≠ exactFirst labels bad xs) :
    n < (failures labels bad xs).length := by
  exact Nat.lt_of_not_ge (fun he => h (exact_of_budget labels bad n xs he))

/-- A row error is necessary for an error in any observable,
for example the radius or the event of coverage at any chosen cutoff. -/
theorem score_pair_bound {γ : Type} [DecidableEq γ]
    (score : Option β → γ) (n : Nat) (xs : List β) :
    (n+1)*n * (if score (inspect labels bad n xs) ≠ score (exactFirst labels bad xs)
               then 1 else 0) ≤
      (failures labels bad xs).length * ((failures labels bad xs).length - 1) := by
  split
  · rename_i h
    have ht := error_requires_more labels bad n xs
      (fun he => h (congrArg score he))
    rw [Nat.mul_one]
    exact Nat.mul_le_mul ht (by omega)
  · simp

/-- Summation over an arbitrary finite collection of searches, each
with its own list, failure function and score. Repetition gives weights. -/
theorem sample_pair_bound {ι γ : Type} [DecidableEq γ]
    (rows : ι → List β) (fails : ι → α → Bool)
    (score : ι → Option β → γ) (n : Nat) (sample : List ι) :
    (n+1)*n *
      (sample.map (fun i =>
        if score i (inspect labels (fails i) n (rows i)) ≠
           score i (exactFirst labels (fails i) (rows i))
        then 1 else 0)).sum ≤
    (sample.map (fun i =>
      let b := (failures labels (fails i) (rows i)).length
      b*(b-1))).sum := by
  induction sample with
  | nil => simp
  | cons i is ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact Nat.add_le_add (score_pair_bound labels (fails i) (score i) n (rows i)) ih

/-- Filtering out rows that cannot pass the full test never changes the answer. -/
theorem screen_preserves (screen : β → Bool) (xs : List β)
    (safe : ∀ z ∈ xs, firstBad labels bad z = none → screen z = true) :
    exactFirst labels bad (xs.filter screen) = exactFirst labels bad xs := by
  induction xs with
  | nil => rfl
  | cons z zs ih =>
    have tail := ih (fun y hy => safe y (List.mem_cons_of_mem _ hy))
    cases hf : firstBad labels bad z with
    | none =>
      rw [List.filter_cons_of_pos (safe z (by simp) hf)]
      simp [exactFirst, List.find?_cons, hf]
    | some a =>
      cases hs : screen z <;> simp [List.filter_cons, hs, exactFirst, List.find?_cons, hf] at tail ⊢
      all_goals exact tail

/-- Two failed centers suffice for one check to be wrong. Removing just
the first row would also leave the row sharing center 1. -/
example : inspect id (fun a : Nat => decide (a ≤ 2)) 1 [[1],[1,3],[2],[3]] = some [2] := by
  decide
example : inspect id (fun a : Nat => decide (a ≤ 2)) 2 [[1],[1,3],[2],[3]] = some [3] := by
  decide

#print axioms nodup_distinct
#print axioms exact_of_budget
#print axioms error_requires_more
#print axioms sample_pair_bound
#print axioms screen_preserves

end PrimeLight.Endpoint
