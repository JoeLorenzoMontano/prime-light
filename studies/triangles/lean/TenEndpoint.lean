import Endpoint
import AllTen

/-!
Connect the ordered-list theorem to the project's original ten readings.
Labels are three times the rational center, in the two integer coordinates.
This imports the same value and primality definitions as the witness proofs.
-/

namespace PrimeLight.TenEndpoint
open PrimeLight.Eighteen PrimeLight.AllTen PrimeLight.Endpoint

abbrev Point := Int × Int
def seed (H z : Point) : Seed := ⟨z.1,z.2,H.1,H.2⟩

def scale (n : Int) (z : Point) : Point := (n*z.1,n*z.2)

/-- Coefficients 3m/r, in the order of AllTen.readings. -/
def centers (z : Point) : List Point :=
  ([-3,3,-5,-15,15,5,-25,-75,75,25] : List Int).map (fun n => scale n z)

/-- For a>0 and 3 not dividing a the first coordinate recovers both
the sign of r and whether |r| is 1 or 3. -/
def decode (v : Point) : Point × Int :=
  if v.1 % 3 = 0 then
    if 0 < v.1 then ((v.1/3,v.2/3),1) else ((-v.1/3,-v.2/3),-1)
  else
    if 0 < v.1 then (v,3) else ((-v.1,-v.2),-3)

def readAt (H v : Point) : Nat :=
  value (seed H (decode v).1) 1 (decode v).2

def valid (z : Point) : Prop := 0 < z.1 ∧ z.1 % 3 ≠ 0

private theorem decode_ten (z : Point) (hz : valid z) :
    (centers z).map decode =
      [(scale 1 z,-1),(scale 1 z,1),
       (scale 5 z,-3),(scale 5 z,-1),(scale 5 z,1),(scale 5 z,3),
       (scale 25 z,-3),(scale 25 z,-1),(scale 25 z,1),(scale 25 z,3)] := by
  obtain ⟨hp,hn⟩ := hz
  simp only [centers, List.map_cons, List.map_nil, List.cons.injEq, and_true]
  repeat' apply And.intro
  all_goals
    simp only [decode, scale]
    split
    · split <;> first | (apply Prod.ext <;> simp only [Prod.mk.injEq] <;> omega) | omega
    · split <;> first | (apply Prod.ext <;> simp only [Prod.mk.injEq] <;> omega) | omega

theorem recover_readings (H z : Point) (hz : valid z) :
    (centers z).map (readAt H) = readings (seed H z) 2 := by
  let run (t : Point × Int) := value (seed H t.1) 1 t.2
  change (centers z).map (run ∘ decode) = _
  rw [← List.map_map, decode_ten z hz]
  simp [readings, run, value, seed, scale]


/-- A finite specification of primality by trial division. -/
def rejected (n : Nat) : Bool :=
  decide (n < 2) || (List.range n).any (fun d => decide (2 ≤ d ∧ d ∣ n))

theorem rejected_iff (n : Nat) : rejected n = false ↔ Prime n := by
  simp only [rejected, Bool.or_eq_false_iff, decide_eq_false_iff_not,
    List.any_eq_false, List.mem_range, decide_eq_true_eq, Prime]
  constructor
  · rintro ⟨hn,hd⟩
    refine ⟨by omega, ?_⟩
    intro d hdv
    have hl := Nat.le_of_dvd (by omega : 0 < n) hdv
    by_cases hz : d = 0
    · subst d
      simp at hdv
      omega
    by_cases h : d < n
    · have h2 := hd d h
      by_cases h3 : 2 ≤ d
      · exact False.elim (h2 ⟨h3,hdv⟩)
      · exact Or.inl (by omega)
    · exact Or.inr (by omega)
  · rintro ⟨hn,hp⟩
    refine ⟨by omega, ?_⟩
    rintro d hd ⟨hd2,hdv⟩
    have := hp d hdv
    omega

def bad (H v : Point) : Bool := rejected (readAt H v)
def passes (H z : Point) : Bool := (firstBad centers (bad H) z).isNone

theorem passes_iff (H z : Point) (hz : valid z) :
    passes H z = true ↔ ∀ n ∈ readings (seed H z) 2, Prime n := by
  rw [passes, Option.isNone_iff_eq_none, firstBad, List.find?_eq_none,
      ← recover_readings H z hz, List.forall_mem_map]
  simp only [bad, Bool.not_eq_true, rejected_iff]

/-- The search input may already impose a radius cap, distinctness, the
lower bound seven and exclusion of the step. Only proper divisors are
rejected by the extra screen. Its cutoff may depend on the reading. -/
def screen (cut : Nat → Nat) (H z : Point) : Bool :=
  (readings (seed H z) 2).all fun n =>
    !((List.range (cut n + 1)).any fun d => decide (2 ≤ d ∧ d < n ∧ d ∣ n))

theorem screen_safe (cut : Nat → Nat) (H z : Point) (hz : valid z)
    (hp : firstBad centers (bad H) z = none) :
    screen cut H z = true := by
  have hg := (passes_iff H z hz).mp (by simp [passes, hp])
  apply List.all_eq_true.mpr
  intro n hn
  simp only [Bool.not_eq_true', List.any_eq_false, decide_eq_true_eq]
  rintro d _ ⟨hd,hs,hdv⟩
  have := (hg n hn).2 d hdv
  omega

def radius (z : Point) : Nat := max z.1.natAbs z.2.natAbs
def actual (H : Point) (xs : List Point) : Option Nat :=
  (xs.find? (passes H)).map radius
def approximate (cut : Nat → Nat) (H : Point) (xs : List Point) (n : Nat) : Option Nat :=
  (inspect centers (bad H) n (xs.filter (screen cut H))).map radius
def countBad (cut : Nat → Nat) (H : Point) (xs : List Point) : Nat :=
  (failures centers (bad H) (xs.filter (screen cut H))).length

/-- For radius-ordered lists this bounds the first-radius error indicator.
The input list is the same for both sides before applying the extra screen. -/
theorem radius_error (cut : Nat → Nat) (H : Point) (xs : List Point)
    (hv : ∀ z ∈ xs, valid z) (n : Nat) :
    (n+1)*n * (if approximate cut H xs n ≠ actual H xs then 1 else 0)
      ≤ countBad cut H xs * (countBad cut H xs - 1) := by
  have h := score_pair_bound centers (bad H) (Option.map radius) n (xs.filter (screen cut H))
  rw [screen_preserves centers (bad H) (screen cut H) xs
    (fun z hz => screen_safe cut H z (hv z hz))] at h
  exact h

theorem one_check (cut : Nat → Nat) (H : Point) (xs : List Point)
    (hv : ∀ z ∈ xs, valid z) (wrong : approximate cut H xs 1 ≠ actual H xs) :
    2 ≤ countBad cut H xs := by
  have h := radius_error cut H xs hv 1
  rw [if_pos wrong] at h
  by_cases hc : 2 ≤ countBad cut H xs
  · exact hc
  · rw [show countBad cut H xs - 1 = 0 by omega, Nat.mul_zero] at h
    omega

#print axioms recover_readings
#print axioms passes_iff
#print axioms screen_safe
#print axioms radius_error
#print axioms one_check

end PrimeLight.TenEndpoint
