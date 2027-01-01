import Std

/-!
The 34-slot obstruction and a propagation lemma for the 13-weight filter.

This file proves the *lower* bound for the number of readings, by exhibiting
a real prime pattern with an indistinguishable binary competitor. A signed
combination of the 23 readings proves uniqueness for this particular start.
The exhaustive upper bound for arbitrary starts is separate, in ../unique.py.
-/

namespace PrimeLight

set_option maxRecDepth 16384
set_option maxHeartbeats 8000000

/-- A number at least two with no factorization into two integers at least two. -/
def IsPrime (n : Nat) : Prop :=
  2 ≤ n ∧ ∀ a b : Nat, 2 ≤ a → 2 ≤ b → a * b ≠ n

/-- Try all potential factors from 2 through k + 1, inclusive. -/
def trial (n : Nat) : Nat → Bool
  | 0 => true
  | k + 1 => decide (n % (k + 2) ≠ 0) && trial n k

theorem trial_spec (n k : Nat) :
    trial n k = true ↔ ∀ d : Nat, 2 ≤ d → d ≤ k + 1 → n % d ≠ 0 := by
  induction k with
  | zero =>
    constructor
    · intro _ d hlo hhi
      omega
    · intro _
      rfl
  | succ k ih =>
    rw [trial, Bool.and_eq_true, decide_eq_true_eq, ih]
    constructor
    · intro h d hlo hhi
      by_cases heq : d = k + 2
      · exact heq.symm ▸ h.1
      · exact h.2 d hlo (by omega)
    · intro h
      exact ⟨h (k + 2) (by omega) (by omega), fun d hd hu => h d hd (by omega)⟩

/-- In this interval a composite must have a factor between 2 and 161. -/
theorem trial_correct {n : Nat} (lo : 161 < n) (hi : n < 162 * 162) :
    trial n 160 = true ↔ IsPrime n := by
  rw [trial_spec]
  constructor
  · intro ht
    have large : ∀ d : Nat, 2 ≤ d → d ∣ n → 162 ≤ d := by
      intro d hd hdvd
      by_cases hu : d ≤ 161
      · exact False.elim (ht d hd hu (Nat.mod_eq_zero_of_dvd hdvd))
      · omega
    refine ⟨by omega, ?_⟩
    intro a b ha hb he
    have la := large a ha ⟨b, he.symm⟩
    have lb := large b hb ⟨a, he.symm.trans (Nat.mul_comm a b)⟩
    have hmul : 162 * 162 ≤ a * b := Nat.mul_le_mul la lb
    exact (Nat.not_le_of_lt hi) (he ▸ hmul)
  · intro hp d hd hu hm
    obtain ⟨k, hk⟩ := Nat.dvd_of_mod_eq_zero hm
    have hk2 : 2 ≤ k := by
      by_cases hk0 : k = 0
      · rw [hk0, Nat.mul_zero] at hk
        omega
      by_cases hk1 : k = 1
      · rw [hk1, Nat.mul_one] at hk
        omega
      omega
    exact hp.2 d k hd hk2 hk.symm

def primeBit (i : Nat) : Nat :=
  if trial (24007 + 60 * i) 160 then 1 else 0

theorem bit_correct (i : Nat) (hi : i < 35) :
    primeBit i = 1 ↔ IsPrime (24007 + 60 * i) := by
  rw [← trial_correct (n := 24007 + 60 * i) (by omega) (by omega)]
  unfold primeBit
  cases trial (24007 + 60 * i) 160 <;> decide

/-- Zero extension. All reported measurements use complete windows. -/
def slot : List Nat → Nat → Nat
  | [], _ => 0
  | x :: _, 0 => x
  | _ :: xs, j + 1 => slot xs j

/-- The weighted subtotal of the first twelve positions. -/
def subtotal (x : List Nat) (i : Nat) : Nat :=
  slot x i + 4 * slot x (i+1) + 10 * slot x (i+2) + 19 * slot x (i+3) +
  29 * slot x (i+4) + 37 * slot x (i+5) + 40 * slot x (i+6) +
  37 * slot x (i+7) + 29 * slot x (i+8) + 19 * slot x (i+9) +
  10 * slot x (i+10) + 4 * slot x (i+11)

def reading (x : List Nat) (i : Nat) : Nat := subtotal x i + slot x (i+12)

def readings (x : List Nat) (count : Nat) : List Nat :=
  (List.range count).map (reading x)

/-- The last coefficient is one, so matching subtotals and totals force the next slot. -/
theorem forced_next {x y : List Nat} {i : Nat}
    (hs : subtotal x i = subtotal y i) (ht : reading x i = reading y i) :
    slot x (i+12) = slot y (i+12) := by
  unfold reading at ht
  rw [hs] at ht
  exact Nat.add_left_cancel ht

/-- Any number of matching readings propagates equality of an initial 12-slot prefix. -/
theorem propagate {x y : List Nat}
    (initial : ∀ j : Nat, j < 12 → slot x j = slot y j) :
    ∀ n : Nat, (∀ i : Nat, i < n → reading x i = reading y i) →
      ∀ j : Nat, j < n + 12 → slot x j = slot y j := by
  intro n
  induction n with
  | zero =>
    intro _
    exact initial
  | succ n ih =>
    intro totals j hj
    have prev := ih (fun i hi => totals i (by omega))
    by_cases earlier : j < n + 12
    · exact prev j earlier
    · have last : j = n + 12 := by omega
      rw [last]
      refine forced_next ?_ (totals n (by omega))
      unfold subtotal
      rw [prev n (by omega), prev (n+1) (by omega), prev (n+2) (by omega),
          prev (n+3) (by omega), prev (n+4) (by omega), prev (n+5) (by omega),
          prev (n+6) (by omega), prev (n+7) (by omega), prev (n+8) (by omega),
          prev (n+9) (by omega), prev (n+10) (by omega), prev (n+11) (by omega)]

def actual : List Nat :=
  [1,0,0,0,1,0,0,0,0,1,0,0,0,0,1,1,1,0,1,1,0,0,0,0,1,0,0,0,0,1,0,1,0,0]

def alternative : List Nat :=
  [1,0,1,0,0,0,0,1,0,0,0,0,1,0,0,1,1,1,1,0,0,0,1,0,0,0,0,1,0,0,0,1,1,0]

/-- Trial division and bit_correct certify the concrete prime pattern including slot 35. -/
theorem actual_is_computed :
    (List.range 35).map primeBit = actual ++ [0] := by decide

theorem ambiguous :
    actual.length = 34 ∧ alternative.length = 34 ∧
    actual.all (fun b => decide (b ≤ 1)) = true ∧
    alternative.all (fun b => decide (b ≤ 1)) = true ∧
    actual ≠ alternative ∧ readings actual 22 = readings alternative 22 := by decide

theorem last_readings :
    reading (actual ++ [0]) 22 = 66 ∧
    reading (alternative ++ [0]) 22 = 67 ∧
    reading (alternative ++ [1]) 22 = 68 := by decide

/-- No binary choice for slot 35 can extend this competing word. -/
theorem obstruction (b : Nat) (hb : b ≤ 1) :
    reading (actual ++ [0]) 22 ≠ reading (alternative ++ [b]) 22 := by
  have h : b = 0 ∨ b = 1 := by omega
  rcases h with rfl | rfl <;> decide


/-- Dot these integers with the 23 readings. The resulting slot coefficients
are strictly positive at the true ones and strictly negative at the zeros.
Their positive parts sum to 353. Equality forces every bit to its optimum.
The coefficients were found numerically. Only integer arithmetic is used here. -/
def certificate (f : Nat → Nat) : Int :=
  8 * (f 0 : Int) - 42 * (f 1 : Int) + 76 * (f 2 : Int) - 50 * (f 3 : Int)
  + 8 * (f 4 : Int) - 114 * (f 5 : Int) + 112 * (f 6 : Int) + 552 * (f 7 : Int)
  - 1305 * (f 8 : Int) + 837 * (f 9 : Int) + 207 * (f 10 : Int) + 79 * (f 11 : Int)
  - 1035 * (f 12 : Int) + 578 * (f 13 : Int) + 305 * (f 14 : Int) + 546 * (f 15 : Int)
  - 1624 * (f 16 : Int) + 607 * (f 17 : Int) + 760 * (f 18 : Int) - 123 * (f 19 : Int)
  - 1130 * (f 20 : Int) + 1050 * (f 21 : Int) - 308 * (f 22 : Int)

theorem certificate_value : certificate (reading (actual ++ [0])) = 353 := by decide

def first35 (x : List Nat) : List Nat :=
  [slot x 0, slot x 1, slot x 2, slot x 3, slot x 4, slot x 5, slot x 6,
   slot x 7, slot x 8, slot x 9, slot x 10, slot x 11, slot x 12, slot x 13,
   slot x 14, slot x 15, slot x 16, slot x 17, slot x 18, slot x 19, slot x 20,
   slot x 21, slot x 22, slot x 23, slot x 24, slot x 25, slot x 26, slot x 27,
   slot x 28, slot x 29, slot x 30, slot x 31, slot x 32, slot x 33, slot x 34]

/-- All binary assignments matching these 23 readings agree on the 35 slots.
No initial prefix is assumed. -/
theorem unique35 (x : List Nat)
    (bound : ∀ j : Nat, j < 35 → slot x j ≤ 1)
    (eqs : ∀ i : Nat, i < 23 → reading x i = reading (actual ++ [0]) i) :
    first35 x = actual ++ [0] := by
  have hs : certificate (reading x) = certificate (reading (actual ++ [0])) := by
    unfold certificate
    rw [eqs 0 (by decide), eqs 1 (by decide), eqs 2 (by decide), eqs 3 (by decide),
        eqs 4 (by decide), eqs 5 (by decide), eqs 6 (by decide), eqs 7 (by decide),
        eqs 8 (by decide), eqs 9 (by decide), eqs 10 (by decide), eqs 11 (by decide),
        eqs 12 (by decide), eqs 13 (by decide), eqs 14 (by decide), eqs 15 (by decide),
        eqs 16 (by decide), eqs 17 (by decide), eqs 18 (by decide), eqs 19 (by decide),
        eqs 20 (by decide), eqs 21 (by decide), eqs 22 (by decide)]
  rw [certificate_value] at hs
  unfold certificate reading subtotal at hs
  simp only [Nat.reduceAdd] at hs
  have hu :
      8 * (slot x 0 : Int) - 10 * (slot x 1 : Int) - 12 * (slot x 2 : Int) - 14 * (slot x 3 : Int)
      + 2 * (slot x 4 : Int) - 60 * (slot x 5 : Int) - 244 * (slot x 6 : Int) - 10 * (slot x 7 : Int)
      - 43 * (slot x 8 : Int) + 1 * (slot x 9 : Int) - 21 * (slot x 10 : Int) - 24 * (slot x 11 : Int)
      - 23 * (slot x 12 : Int) - 19 * (slot x 13 : Int) + 2 * (slot x 14 : Int) + 4 * (slot x 15 : Int)
      + 64 * (slot x 16 : Int) - 16 * (slot x 17 : Int) + 252 * (slot x 18 : Int) + 1 * (slot x 19 : Int)
      - 198 * (slot x 20 : Int) - 68 * (slot x 21 : Int) - 4 * (slot x 22 : Int) - 109 * (slot x 23 : Int)
      + 13 * (slot x 24 : Int) - 7 * (slot x 25 : Int) - 11 * (slot x 26 : Int) - 213 * (slot x 27 : Int)
      - 173 * (slot x 28 : Int) + 1 * (slot x 29 : Int) - 14 * (slot x 30 : Int) + 5 * (slot x 31 : Int)
      - 10 * (slot x 32 : Int) - 182 * (slot x 33 : Int) - 308 * (slot x 34 : Int) = 353 := by omega
  clear hs
  have b0 := bound 0 (by decide)
  have b4 := bound 4 (by decide)
  have b9 := bound 9 (by decide)
  have b14 := bound 14 (by decide)
  have b15 := bound 15 (by decide)
  have b16 := bound 16 (by decide)
  have b18 := bound 18 (by decide)
  have b19 := bound 19 (by decide)
  have b24 := bound 24 (by decide)
  have b29 := bound 29 (by decide)
  have b31 := bound 31 (by decide)
  have facts :
      slot x 0 = 1 ∧ slot x 1 = 0 ∧ slot x 2 = 0 ∧ slot x 3 = 0 ∧
      slot x 4 = 1 ∧ slot x 5 = 0 ∧ slot x 6 = 0 ∧ slot x 7 = 0 ∧
      slot x 8 = 0 ∧ slot x 9 = 1 ∧ slot x 10 = 0 ∧ slot x 11 = 0 ∧
      slot x 12 = 0 ∧ slot x 13 = 0 ∧ slot x 14 = 1 ∧ slot x 15 = 1 ∧
      slot x 16 = 1 ∧ slot x 17 = 0 ∧ slot x 18 = 1 ∧ slot x 19 = 1 ∧
      slot x 20 = 0 ∧ slot x 21 = 0 ∧ slot x 22 = 0 ∧ slot x 23 = 0 ∧
      slot x 24 = 1 ∧ slot x 25 = 0 ∧ slot x 26 = 0 ∧ slot x 27 = 0 ∧
      slot x 28 = 0 ∧ slot x 29 = 1 ∧ slot x 30 = 0 ∧ slot x 31 = 1 ∧
      slot x 32 = 0 ∧ slot x 33 = 0 ∧ slot x 34 = 0 := by
    omega
  rcases facts with ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11,
                     h12, h13, h14, h15, h16, h17, h18, h19, h20, h21, h22, h23,
                     h24, h25, h26, h27, h28, h29, h30, h31, h32, h33, h34⟩
  unfold first35
  rw [h0, h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11,
      h12, h13, h14, h15, h16, h17, h18, h19, h20, h21, h22, h23,
      h24, h25, h26, h27, h28, h29, h30, h31, h32, h33, h34]
  rfl

#print axioms unique35
end PrimeLight
