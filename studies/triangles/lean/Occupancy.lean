import Std

/-!
Divisibility tests for the triangular grid.
For a shortest step of gap 6g continued on the same line, the three
successive norms satisfy
  4p = s² + 3(g−2)²,   4q = s² + 3(g+2)²,   4r = s² + 3(g+6)².
This file takes the norm identities as hypotheses. The tests concern
divisibility. Passing them is insufficient to certify primality.
-/

namespace PrimeLight.Occupancy

def form (s t : Int) : Int := s^2 + 3*t^2

private theorem sq_mod (s m : Int) :
    s^2 % m = (s % m)^2 % m := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul]
  exact (Int.mul_emod s s m).trans
    (by rw [Int.mul_emod (s%m) (s%m) m, Int.emod_emod])

private theorem reduce (s t m : Int) :
    form s t % m = form (s % m) (t % m) % m := by
  unfold form
  rw [Int.add_emod, Int.add_emod ((s%m)^2), Int.mul_emod 3,
    Int.mul_emod 3 ((t%m)^2), sq_mod s m, sq_mod t m]

private theorem residue (s : Int) (n : Nat) (hn : 0 < n) :
    ∃ i : Fin n, (i.val : Int) = s % (n : Int) := by
  have hpos : 0 < (n : Int) := by omega
  have h₁ := Int.emod_nonneg s (show (n : Int) ≠ 0 by omega)
  have h₂ := Int.emod_lt s (show (n : Int) ≠ 0 by omega)
  exact ⟨⟨(s % (n : Int)).toNat, by omega⟩, Int.toNat_of_nonneg h₁⟩

set_option maxRecDepth 8000 in
private theorem five : ∀ i j : Fin 5,
    form i.val j.val % 5 = 0 ↔ (i.val : Int) = 0 ∧ (j.val : Int) = 0 := by decide

set_option maxRecDepth 8000 in
private theorem eleven : ∀ i j : Fin 11,
    form i.val j.val % 11 = 0 ↔ (i.val : Int) = 0 ∧ (j.val : Int) = 0 := by decide

set_option maxRecDepth 8000 in
private theorem seven : ∀ i j : Fin 7,
    form i.val j.val % 7 = 0 ↔
    ((i.val : Int) - 2*j.val) % 7 = 0 ∨ ((i.val : Int) + 2*j.val) % 7 = 0 := by decide

theorem five_divides {s t r : Int} (h : 4*r = form s t) :
    5 ∣ r ↔ 5 ∣ s ∧ 5 ∣ t := by
  obtain ⟨i, hi⟩ := residue s 5 (by decide)
  obtain ⟨j, hj⟩ := residue t 5 (by decide)
  have hh := five i j
  have hv := reduce s t 5
  change (i.val : Int) = s%5 at hi
  change (j.val : Int) = t%5 at hj
  rw [hi,hj,←hv,←h] at hh
  omega

theorem eleven_divides {s t r : Int} (h : 4*r = form s t) :
    11 ∣ r ↔ 11 ∣ s ∧ 11 ∣ t := by
  obtain ⟨i, hi⟩ := residue s 11 (by decide)
  obtain ⟨j, hj⟩ := residue t 11 (by decide)
  have hh := eleven i j
  have hv := reduce s t 11
  change (i.val : Int) = s%11 at hi
  change (j.val : Int) = t%11 at hj
  rw [hi,hj,←hv,←h] at hh
  omega

theorem seven_divides {s t r : Int} (h : 4*r = form s t) :
    7 ∣ r ↔ 7 ∣ (s - 2*t) ∨ 7 ∣ (s + 2*t) := by
  obtain ⟨i, hi⟩ := residue s 7 (by decide)
  obtain ⟨j, hj⟩ := residue t 7 (by decide)
  have hh := seven i j
  have hv := reduce s t 7
  change (i.val : Int) = s%7 at hi
  change (j.val : Int) = t%7 at hj
  rw [hi,hj,←hv,←h] at hh
  omega

#print axioms five_divides
#print axioms seven_divides
#print axioms eleven_divides

/-- Counts among residues s=0,…,6. The first component counts s for which
both p and q survive modulo 7. The second also requires that r survive. -/
def survivors7 (g : Int) : Nat × Nat :=
  let pair := (List.range 7).filter fun (s : Nat) =>
    form s (g-2) % 7 != 0 && form s (g+2) % 7 != 0
  let triple := pair.filter fun (s : Nat) => form s (g+6) % 7 != 0
  (pair.length, triple.length)

/-- Row g modulo 7 gives (pair survivors, triple survivors). -/
theorem table7 :
    (List.range 7).map (fun (g : Nat) => survivors7 g) =
      [(5,3), (3,2), (4,2), (3,3), (3,1), (4,4), (3,1)] := by decide

private theorem form_shift (s g v : Int) :
    form s (g+v) % 7 = form s (g%7+v) % 7 := by
  rw [reduce s (g+v) 7, reduce s (g%7+v) 7, Int.emod_add_emod]

theorem periodic7 (g : Int) : survivors7 g = survivors7 (g%7) := by
  unfold survivors7
  simp only [Int.sub_eq_add_neg, form_shift _ g]

/-- Two gap classes have no additional mod-7 obstruction. -/
theorem free7 {s g p q r : Int}
    (hp : 4*p = form s (g-2)) (hq : 4*q = form s (g+2))
    (hr : 4*r = form s (g+6)) (h : ¬ 7 ∣ p) (k : ¬ 7 ∣ q)
    (hg : g%7 = 3 ∨ g%7 = 5) : ¬ 7 ∣ r := by
  rw [seven_divides hp] at h
  rw [seven_divides hq] at k
  rw [seven_divides hr]
  omega

/-- In these two gap classes, r survives modulo 7 precisely when 7 divides s. -/
theorem narrow7 {s g p q r : Int}
    (hp : 4*p = form s (g-2)) (hq : 4*q = form s (g+2))
    (hr : 4*r = form s (g+6)) (h : ¬ 7 ∣ p) (k : ¬ 7 ∣ q)
    (hg : g%7 = 4 ∨ g%7 = 6) : (¬ 7 ∣ r) ↔ 7 ∣ s := by
  rw [seven_divides hp] at h
  rw [seven_divides hq] at k
  rw [seven_divides hr]
  omega

#print axioms table7
#print axioms periodic7
#print axioms free7
#print axioms narrow7

/-- The three norm identities imply the prescribed gaps. -/
theorem gaps {s g p q r : Int}
    (hp : 4*p = form s (g-2)) (hq : 4*q = form s (g+2))
    (hr : 4*r = form s (g+6)) :
    q-p = 6*g ∧ r-q = 6*(g+4) ∧ r-p = 12*(g+2) := by
  unfold form at *
  simp only [Int.sub_eq_add_neg, Int.pow_succ, Int.pow_zero, Int.one_mul,
    Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.mul_comm 2 g, Int.mul_comm 6 g] at hp hq hr
  omega

/-- For every modulus, g ≡ −2 or −4 preserves a previously surviving
residue. This is a congruence consequence of the two gap identities. -/
theorem repeated_residue {s g p q r m : Int}
    (hp : 4*p = form s (g-2)) (hq : 4*q = form s (g+2))
    (hr : 4*r = form s (g+6)) (h : ¬ m ∣ p) (k : ¬ m ∣ q)
    (hg : m ∣ g+2 ∨ m ∣ g+4) : ¬ m ∣ r := by
  obtain ⟨_, hq', hp'⟩ := gaps hp hq hr
  intro hd
  rcases hg with h₁ | h₂
  · have hz : m ∣ r-p := by
      rw [hp']
      obtain ⟨a,ha⟩ := h₁
      exact ⟨12*a, by rw [ha,←Int.mul_assoc, Int.mul_comm 12 m, Int.mul_assoc]⟩
    have hv := Int.dvd_sub hd hz
    apply h
    rwa [show r - (r-p) = p by omega] at hv
  · have hz : m ∣ r-q := by
      rw [hq']
      obtain ⟨a,ha⟩ := h₂
      exact ⟨6*a, by rw [ha,←Int.mul_assoc, Int.mul_comm 6 m, Int.mul_assoc]⟩
    have hv := Int.dvd_sub hd hz
    apply k
    rwa [show r - (r-q) = q by omega] at hv

#print axioms gaps
#print axioms repeated_residue

/-- A run of k norms at equal shortest steps avoids 7 just when none of
their numerators vanishes modulo 7, since 4 is invertible modulo 7. -/
def survives (k : Nat) (s g : Int) : Bool :=
  (List.range k).all fun (i : Nat) =>
    form s (g + (4*(i:Int)-2)) % 7 != 0

def counts (k : Nat) : List Nat :=
  (List.range 7).map fun (g : Nat) =>
    ((List.range 7).filter fun (s : Nat) => survives k s g).length

theorem survives_periodic (k : Nat) (s g : Int) :
    survives k s g = survives k (s%7) (g%7) := by
  have aux (v : Int) :
      form s (g+v) % 7 = form (s%7) (g%7+v) % 7 := by
    rw [reduce s (g+v) 7, reduce (s%7) (g%7+v) 7, Int.emod_add_emod,
      Int.emod_emod]
  unfold survives
  simp only [aux]

set_option maxRecDepth 8000
set_option maxHeartbeats 1500000

theorem four_counts : counts 4 = [1,2,0,3,0,2,1] := by decide
theorem five_counts : counts 5 = [0,2,0,1,0,0,1] := by decide
theorem six_counts : counts 6 = [0,0,0,0,0,0,1] := by decide
theorem seven_counts : counts 7 = [0,0,0,0,0,0,0] := by decide

private theorem six_fin : ∀ i j : Fin 7,
    survives 6 i.val j.val = true ↔ (i.val : Int) = 0 ∧ (j.val : Int) = 6 := by decide

theorem six_survive (s g : Int) :
    survives 6 s g = true ↔ s%7 = 0 ∧ g%7 = 6 := by
  obtain ⟨i,hi⟩ := residue s 7 (by decide)
  obtain ⟨j,hj⟩ := residue g 7 (by decide)
  change (i.val : Int) = s%7 at hi
  change (j.val : Int) = g%7 at hj
  rw [survives_periodic, ←hi, ←hj]
  exact six_fin i j

#print axioms four_counts
#print axioms five_counts
#print axioms six_counts
#print axioms seven_counts
#print axioms six_survive
end PrimeLight.Occupancy
