import AllTen

/-!
Finite lower bounds from genuine ten-reading witnesses. A row contains a
step c,d and a list of starts a,b in the fixed box. No completeness,
sampling assumption or claim about the first hit is part of this file.
-/
namespace PrimeLight.Genuine

open PrimeLight.Eighteen PrimeLight.AllTen

def S : Nat := 262144
def radius : Nat := 215519

abbrev Start := Int × Int

structure Row where
  c : Int
  d : Int
  starts : List Start

def norm (r : Row) : Nat := (r.c^2 + 3*r.d^2).toNat

def seed (r : Row) (z : Start) : Seed := ⟨z.1, z.2, r.c, r.d⟩

/-- Eligibility of the step, even when it has no listed starts. -/
def Eligible (r : Row) : Prop :=
  0 < r.c ∧ 0 < r.d ∧ S^2 < norm r ∧ norm r ≤ 4*S^2 ∧
  norm r % 6 = 1 ∧ Prime (norm r)

/-- Every reading is prime and greater than seven. They are pairwise
    distinct, and each differs from the step norm. -/
def Hit (r : Row) (z : Start) : Prop :=
  box (seed r z) radius ∧ (readings (seed r z) 2).length = 10 ∧
  (norm r :: readings (seed r z) 2).Nodup ∧
  ∀ n ∈ readings (seed r z) 2, 7 < n ∧ Prime n

def Valid (r : Row) : Prop :=
  Eligible r ∧ r.starts.Nodup ∧ ∀ z ∈ r.starts, Hit r z

-- Newton steps only choose a trial division cap. Even an incorrect cap
-- cannot bypass the size and completeness checks in checkFast.
private def refineCap (n : Nat) : Nat → Nat → Nat
  | 0, v => v + 1
  | k+1, v => refineCap n k ((v + n / v) / 2)

def primeCheck (n : Nat) : Bool :=
  checkFast (refineCap n 6 (2^((n.log2 + 2) / 2))) n

def checkHit (r : Row) (z : Start) : Bool :=
  decide (box (seed r z) radius ∧ (readings (seed r z) 2).length = 10 ∧
    (norm r :: readings (seed r z) 2).Nodup) &&
  (readings (seed r z) 2).all fun n => decide (7 < n) && primeCheck n

def checkRow (r : Row) : Bool :=
  decide (0 < r.c ∧ 0 < r.d ∧ S^2 < norm r ∧ norm r ≤ 4*S^2 ∧
    norm r % 6 = 1 ∧ r.starts.Nodup) &&
  primeCheck (norm r) && r.starts.all (checkHit r)

theorem valid_of_check {r : Row} (ok : checkRow r = true) : Valid r := by
  simp only [checkRow, Bool.and_eq_true, decide_eq_true_eq] at ok
  obtain ⟨⟨⟨hc,hd,lo,hi,res,nd⟩,h⟩,checks⟩ := ok
  refine ⟨⟨hc,hd,lo,hi,res,prime_of_fast h⟩,nd,?_⟩
  intro z hz
  have hit := List.all_eq_true.mp checks z hz
  simp only [checkHit, Bool.and_eq_true, decide_eq_true_eq] at hit
  obtain ⟨⟨hb,hl,hn⟩,ps⟩ := hit
  refine ⟨hb,hl,hn,?_⟩
  intro n hn
  have ok := List.all_eq_true.mp ps n hn
  simp only [Bool.and_eq_true, decide_eq_true_eq] at ok
  exact ⟨ok.1, prime_of_fast ok.2⟩

private def parseStarts : List Int → Option (List Start)
  | [] => some []
  | a::b::xs => (parseStarts xs).map ((a,b) :: ·)
  | [_] => none

private def parseRow (s : String) : Option Row := do
  let c :: d :: rest ← (s.splitOn " ").mapM String.toInt? | none
  return ⟨c,d,← parseStarts rest⟩

/-- One row per line, optionally followed by a final newline.
    Invalid lines become a failing row, so no line is silently omitted. -/
def decode (s : String) : List Row :=
  let t := if s.endsWith "\n" then s.dropRight 1 else s
  (t.splitOn "\n").map fun line => (parseRow line).getD ⟨0,0,[]⟩

/-- Distinct witnesses may be listed in any order in the comparison list. -/
private theorem size_le {xs ys : List Start} (nd : xs.Nodup) (sub : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hne, nd'⟩ := List.nodup_cons.mp nd
    have hx : x ∈ ys := sub (by simp)
    obtain ⟨u, v, rfl⟩ := List.append_of_mem hx
    have hrest : xs ⊆ u ++ v := by
      intro z hz
      have hz' : z ≠ x := by intro e; exact hne (e ▸ hz)
      have mem := sub (List.mem_cons_of_mem x hz)
      simpa only [List.mem_append, List.mem_cons, hz', false_or] using mem
    have h := ih nd' hrest
    simp only [List.length_append, List.length_cons] at h ⊢
    omega

def listed (r : Row) : Nat := r.starts.length

def hits (rs : List Row) (f : Row → Nat) : Nat := (rs.map f).sum

def pairs (rs : List Row) (f : Row → Nat) : Nat :=
  (rs.map fun r => f r * (f r - 1)).sum

def covered (rs : List Row) (f : Row → Nat) : Nat :=
  (rs.map fun r => min (f r) 1).sum

theorem monotone (rs : List Row) (f g : Row → Nat)
    (h : ∀ r ∈ rs, f r ≤ g r) :
    hits rs f ≤ hits rs g ∧ pairs rs f ≤ pairs rs g ∧ covered rs f ≤ covered rs g := by
  induction rs with
  | nil => simp [hits, pairs, covered]
  | cons r rs ih =>
    have first := h r (by simp)
    obtain ⟨x,y,z⟩ := ih (fun t ht => h t (List.mem_cons_of_mem _ ht))
    simp only [hits, pairs, covered, List.map_cons, List.sum_cons] at x y z ⊢
    exact ⟨Nat.add_le_add first x,
      Nat.add_le_add (Nat.mul_le_mul first (Nat.sub_le_sub_right first 1)) y,
      Nat.add_le_add (by omega) z⟩

/-- Counts for any family containing every genuine start on these steps.
    In particular this includes an exact enumeration of all genuine starts. -/
def Lower (rs : List Row) (H P C : Nat) : Prop :=
  ∀ full : Int → Int → List Start,
    (∀ r ∈ rs, ∀ z, Hit r z → z ∈ full r.c r.d) →
    let f := fun r : Row => (full r.c r.d).length
    H ≤ hits rs f ∧ P ≤ pairs rs f ∧ C ≤ covered rs f

def shape (rs : List Row) (N H P C : Nat) : Bool :=
  decide ((rs.map norm).Nodup ∧ rs.length = N ∧ hits rs listed = H ∧
    pairs rs listed = P ∧ covered rs listed = C)

def Report (rs : List Row) (N H P C : Nat) : Prop :=
  (rs.map norm).Nodup ∧ rs.length = N ∧ (∀ r ∈ rs, Valid r) ∧
  hits rs listed = H ∧ pairs rs listed = P ∧ covered rs listed = C ∧
  Lower rs H P C

theorem of_checks {rs : List Row} {N H P C : Nat}
    (checks : rs.all checkRow = true) (totals : shape rs N H P C = true) :
    Report rs N H P C := by
  have valid (r : Row) (hr : r ∈ rs) : Valid r :=
    valid_of_check (List.all_eq_true.mp checks r hr)
  simp only [shape, decide_eq_true_eq] at totals
  obtain ⟨nd,len,h,p,c⟩ := totals
  refine ⟨nd,len,valid,h,p,c,?_⟩
  intro full complete
  rw [← h, ← p, ← c]
  apply monotone
  intro r hr
  obtain ⟨_,distinct,witness⟩ := valid r hr
  exact size_le distinct (fun z hz => complete r hr z (witness z hz))

#print axioms valid_of_check
#print axioms monotone
#print axioms of_checks

end PrimeLight.Genuine
