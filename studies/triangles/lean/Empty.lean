import Recurrence

/-!
A finite bound on the number of searches with no hits. For b > 0, V b n
is b^n n! and E a b n / V b n is the degree n exponential sum at a/b.
Everything here uses natural numbers and cleared denominators.
-/

namespace PrimeLight.Empty

open PrimeLight.Recurrence

def V (b : Nat) : Nat → Nat
  | 0 => 1
  | n+1 => b * (n+1) * V b n

def E (a b : Nat) : Nat → Nat
  | 0 => 1
  | n+1 => b * (n+1) * E a b n + a^(n+1)

def p (a b : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => V b n + a * p a b n

def Z (a b : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => b * (n+1) * Z a b n + p a b (n+1)

def upto (c : Nat → Nat) : Nat → Nat
  | 0 => c 0
  | n+1 => upto c n + c (n+1)

/-- Absolute error at most t, without truncated subtraction. -/
def Near (x y t : Nat) : Prop := x ≤ y + t ∧ y ≤ x + t

private theorem Near.scale {x y t : Nat} (h : Near x y t) (k : Nat) :
    Near (k*x) (k*y) (k*t) := by
  unfold Near
  rw [← Nat.mul_add, ← Nat.mul_add]
  exact ⟨Nat.mul_le_mul_left k h.1, Nat.mul_le_mul_left k h.2⟩

private theorem Near.chain {x y z t u : Nat} (h : Near x y t) (g : Near y z u) :
    Near x z (t+u) := by
  unfold Near at *
  constructor <;> omega

private theorem Near.add {x y z w t u : Nat} (h : Near x y t) (g : Near z w u) :
    Near (x+z) (y+w) (t+u) := by
  unfold Near at *
  constructor <;> omega

/-- Propagate any uniform recurrence error B to one mass and the partial sum. -/
theorem propagate (c : Nat → Nat) (a b d B n : Nat)
    (h : ∀ j, j < n → Near (d * (b * ((j+1) * c (j+1)))) (d * (a * c j)) B) :
    Near (d * (V b n * c n)) (d * (a^n * c 0)) (B * p a b n) ∧
    Near (d * (V b n * upto c n)) (d * (E a b n * c 0)) (B * Z a b n) := by
  induction n with
  | zero => simp [V, E, p, Z, upto, Near]
  | succ n ih =>
    obtain ⟨single, total⟩ := ih (fun j hj => h j (by omega))
    have step := (h n (by omega)).scale (V b n)
    have prev := single.scale a
    have next : Near (d * (V b (n+1) * c (n+1)))
        (d * (a^(n+1) * c 0)) (B * p a b (n+1)) := by
      have bridge : V b n * (d * (a * c n)) = a * (d * (V b n * c n)) := by
        ac_rfl
      rw [bridge] at step
      rw [V, p, Nat.pow_succ, Nat.mul_add B]
      simpa only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using step.chain prev
    refine ⟨next, ?_⟩
    have together := (total.scale (b*(n+1))).add next
    rw [upto, E, Z, Nat.mul_add (V b (n+1)), Nat.mul_add d, Nat.add_mul, Nat.mul_add d,
        Nat.mul_add B, V]
    rw [V] at together
    simpa only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using together

theorem partition (xs : List Nat) (n : Nat) :
    tail xs 0 = upto (mass xs) n + tail xs (n+1) := by
  induction n with
  | zero => exact (adjacent xs 0).1
  | succ n ih =>
    rw [ih, (adjacent xs (n+1)).1, upto, Nat.add_assoc (upto _ _)]

/-- Error in the void fraction after clearing d E(n) times the sample size.
    The remainder from X > n occurs only on the upper side of V(n) W. -/
theorem void (xs : List Nat) (a b n e q : Nat)
    (hn : a ≤ b*(n+1))
    (hp : b * (b * pairs xs) ≤ a * (a * tail xs 0) + q)
    (hs : ∀ j, j ≤ n → a * tail xs j ≤ b * marked xs j + e) :
    let d := min a b
    let A := budget xs a b n e q * Z a b n
    d * (V b n * tail xs 0) ≤ d * (E a b n * mass xs 0) + A +
      d * (V b n * tail xs (n+1)) ∧
    d * (E a b n * mass xs 0) ≤ d * (V b n * tail xs 0) + A := by
  have h := (propagate (mass xs) a b (min a b) (budget xs a b n e q) n
    (recurrence xs a b n e q hn hp hs)).2
  unfold Near at h
  dsimp only
  rw [partition xs n, Nat.mul_add (V b n), Nat.mul_add (min a b)]
  constructor <;> omega

#print axioms propagate
#print axioms partition
#print axioms void

end PrimeLight.Empty
