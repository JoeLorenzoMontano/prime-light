import Std

/-!
Two positive witnesses for four centered stretches by five on longer edges.
Second also has a prime scale norm, 145995121.
The arithmetic implication from the divisor check to ordinary primality is
proved for every natural number. The concrete finite checks use native_decide,
so they trust Lean's native evaluator. No claim about the shortest edges.
-/

namespace PrimeLight.Eighteen

def Prime (n : Nat) : Prop :=
  2 ≤ n ∧ ∀ d : Nat, d ∣ n → d = 1 ∨ d = n

/-- Test the integers from lo through lo + fuel - 1. -/
def scan (n lo : Nat) : Nat → Bool
  | 0 => true
  | r+1 => if n % lo == 0 then false else scan n (lo+1) r

theorem noFactor {n lo fuel : Nat} (h : scan n lo fuel = true)
    {d : Nat} (hd : lo ≤ d) (he : d < lo + fuel) : ¬ d ∣ n := by
  induction fuel generalizing lo with
  | zero => omega
  | succ f ih =>
    simp only [scan, beq_iff_eq] at h
    split at h
    · contradiction
    · rename_i hne
      by_cases e : d = lo
      · exact fun hdiv => hne (Nat.mod_eq_zero_of_dvd (e ▸ hdiv))
      · exact ih h (by omega) (by omega)

def check (cap n : Nat) : Bool :=
  decide (2 ≤ n ∧ n < cap * cap) && scan n 2 cap

theorem prime_of_check {cap n : Nat} (h : check cap n = true) : Prime n := by
  simp only [check, Bool.and_eq_true, decide_eq_true_eq] at h
  obtain ⟨⟨hn,hb⟩,hs⟩ := h
  refine ⟨hn, ?_⟩
  intro d hd
  obtain ⟨k,hk⟩ := hd
  by_cases h₁ : d = 1
  · exact Or.inl h₁
  by_cases h₂ : k = 1
  · exact Or.inr (by simpa only [h₂, Nat.mul_one] using hk.symm)
  have dpos : 2 ≤ d := by
    by_cases hlt : d = 0
    case neg => omega
    have : d = 0 := hlt
    rw [this, Nat.zero_mul] at hk
    omega
  have kpos : 2 ≤ k := by
    by_cases hlt : k = 0
    case neg => omega
    have : k = 0 := hlt
    rw [this, Nat.mul_zero] at hk
    omega
  by_cases dc : d < cap
  · exact False.elim (noFactor hs dpos (by omega) ⟨k,hk⟩)
  by_cases kc : k < cap
  · exact False.elim (noFactor hs kpos (by omega) ⟨d,hk.trans (Nat.mul_comm _ _)⟩)
  have := Nat.mul_le_mul (Nat.le_of_not_lt dc) (Nat.le_of_not_lt kc)
  omega

/-- Midpoint (a,b) and half-step (-3d,c). -/
structure Seed where
  a : Int
  b : Int
  c : Int
  d : Int

def value (s : Seed) (m k : Int) : Nat :=
  ((m*s.a - 3*k*s.d)^2 + 3*(m*s.b + k*s.c)^2).toNat

def dots (s : Seed) : List Nat :=
  [value s 1 (-1), value s 1 1] ++
    ([5,25,125,625] : List Int).flatMap (fun m =>
       ([-3,-1,1,3] : List Int).map (value s m))

def First : Seed := ⟨133, 21, 40832, 4639⟩
def Second : Seed := ⟨343, 679, 7111, 5640⟩

def certified (s : Seed) : Prop :=
  (dots s).length = 18 ∧ (dots s).Nodup ∧ ∀ n ∈ dots s, Prime n

private theorem certify (s : Seed) (cap : Nat)
    (h : (dots s).length = 18 ∧ (dots s).Nodup ∧
           (dots s).all (check cap) = true) : certified s :=
  ⟨h.1, h.2.1, fun n hn => prime_of_check ((List.all_eq_true.mp h.2.2) n hn)⟩

theorem first_witness : certified First := by
  apply certify First 240000
  native_decide

theorem second_witness : certified Second := by
  apply certify Second 790000
  native_decide

def scaleNorm (s : Seed) : Nat := (s.c^2 + 3*s.d^2).toNat

theorem second_scale : scaleNorm Second = 145995121 ∧ Prime (scaleNorm Second) := by
  constructor
  · decide
  · exact prime_of_check (cap := 12100) (by native_decide)

#print axioms prime_of_check
#print axioms first_witness
#print axioms second_witness
#print axioms second_scale

end PrimeLight.Eighteen
