import Std

/-!
Arithmetic separation for a signal whose integer readings are divisor sums.
The identification of a wave coefficient with that sum is a separate input.
-/

namespace PrimeLight.DivisorSignal

/-- Sum all positive divisors of n up through k. -/
def partialSum (n : Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => partialSum n k + if k + 1 ∣ n then k + 1 else 0

def sigma (n : Nat) : Nat := partialSum n n

def gap (n : Nat) : Nat := sigma n - (n+1)

/-- A prime is at least two and its only positive divisors are 1 and itself. -/
def Prime (n : Nat) : Prop :=
  2 ≤ n ∧ ∀ d : Nat, d ∣ n → d = 1 ∨ d = n

def PrimeSquare (n : Nat) : Prop :=
  ∃ p : Nat, Prime p ∧ p*p = n

theorem monotone (n : Nat) {a b : Nat} (h : a ≤ b) :
    partialSum n a ≤ partialSum n b := by
  induction h with
  | refl => exact Nat.le_refl _
  | step _ ih =>
    rw [partialSum]
    exact Nat.le_trans ih (Nat.le_add_right _ _)

theorem no_terms (n : Nat) {a b : Nat} (h : a ≤ b)
    (none : ∀ d : Nat, a < d → d ≤ b → ¬ d ∣ n) :
    partialSum n b = partialSum n a := by
  induction h with
  | refl => rfl
  | @step k hk ih =>
    rw [partialSum, if_neg (none (k+1) (Nat.lt_succ_of_le hk) (by omega)), Nat.add_zero]
    exact ih (fun d l u => none d l (by omega))

theorem first_term (n : Nat) : partialSum n 1 = 1 := by
  simp [partialSum]

theorem add_term {n d : Nat} (hd : 0 < d) (div : d ∣ n) :
    partialSum n d = partialSum n (d-1) + d := by
  cases d with
  | zero => omega
  | succ k => simp [partialSum, div]

theorem last_term {n : Nat} (hn : 2 ≤ n) :
    sigma n = partialSum n (n-1) + n := by
  exact add_term (by omega) (Nat.dvd_refl _)

theorem baseline {n : Nat} (hn : 2 ≤ n) : n+1 ≤ sigma n := by
  have h := monotone n (a:=1) (b:=n-1) (by omega)
  rw [first_term] at h
  rw [last_term hn]
  omega

theorem divisor_bound {n d : Nat} (lo : 2 ≤ d) (hi : d < n)
    (div : d ∣ n) : d ≤ gap n := by
  have l := monotone n (a:=1) (b:=d-1) (by omega)
  have u := monotone n (a:=d) (b:=n-1) (by omega)
  rw [first_term] at l
  rw [add_term (by omega) div] at u
  unfold gap
  rw [last_term (by omega)]
  omega

theorem pair_bound {n a b : Nat} (lo : 2 ≤ a) (ord : a < b) (hi : b < n)
    (da : a ∣ n) (db : b ∣ n) : a+b ≤ gap n := by
  have l := monotone n (a:=1) (b:=a-1) (by omega)
  have m := monotone n (a:=a) (b:=b-1) (by omega)
  have u := monotone n (a:=b) (b:=n-1) (by omega)
  rw [first_term] at l
  rw [add_term (by omega) da] at m
  rw [add_term (by omega) db] at u
  unfold gap
  rw [last_term (by omega)]
  omega

theorem sigma_prime_iff {n : Nat} (hn : 2 ≤ n) : sigma n = n+1 ↔ Prime n := by
  constructor
  · intro h
    refine ⟨hn, ?_⟩
    intro d hd
    have p := Nat.pos_of_dvd_of_pos hd (by omega)
    have l := Nat.le_of_dvd (by omega) hd
    by_cases h1 : d = 1
    · exact Or.inl h1
    by_cases he : d = n
    · exact Or.inr he
    have b := divisor_bound (by omega) (by omega) hd
    unfold gap at b
    omega
  · intro hp
    rw [last_term hn, no_terms n (a:=1) (by omega), first_term]
    · omega
    · intro d lo hi hd
      rcases hp.2 d hd with h|h <;> omega

theorem composite_factor {n : Nat} (hn : 2 ≤ n) (h : ¬ Prime n) :
    ∃ a b : Nat, 2 ≤ a ∧ 2 ≤ b ∧ a*b = n := by
  apply Classical.byContradiction
  intro no
  apply h
  refine ⟨hn, ?_⟩
  rintro a ⟨b, he⟩
  by_cases ha : a = 1
  · exact Or.inl ha
  by_cases hb : b = 1
  · simp [hb] at he
    exact Or.inr he.symm
  have a0 : a ≠ 0 := by intro hz; rw [hz, Nat.zero_mul] at he; omega
  have b0 : b ≠ 0 := by intro hz; rw [hz, Nat.mul_zero] at he; omega
  exact False.elim (no ⟨a,b,by omega,by omega,he.symm⟩)

theorem square_gap {p : Nat} (hp : Prime p) :
    gap (p*p) = p := by
  have p2 := hp.1
  have larger : p < p*p := by
    have h := Nat.mul_le_mul_left p p2
    rw [Nat.mul_two] at h
    omega
  have divisors (d : Nat) (hd : d ∣ p*p) : d=1 ∨ d=p ∨ d=p*p := by
    obtain ⟨x,y,hx,hy,rfl⟩ := Nat.dvd_mul.mp hd
    rcases hp.2 x hx with h|h <;> rcases hp.2 y hy with k|k <;> simp [h,k]
  have top := no_terms (p*p) (a:=p) (b:=p*p-1) (by omega) (by
    intro d lo hi hd
    rcases divisors d hd with h|h|h <;> omega)
  have bottom := no_terms (p*p) (a:=1) (b:=p-1) (by omega) (by
    intro d lo hi hd
    rcases divisors d hd with h|h|h <;> omega)
  unfold gap
  rw [last_term (by omega), top, add_term (by omega) (Nat.dvd_mul_right p p),
      bottom, first_term]
  omega

/-- If a factor pair repeats and is composite, split one factor again. -/
theorem different_pair {n : Nat} (hn : 2 ≤ n) (hc : ¬ Prime n) (hs : ¬ PrimeSquare n) :
    ∃ a b : Nat, 2 ≤ a ∧ a < b ∧ a*b = n := by
  obtain ⟨a,b,ha,hb,he⟩ := composite_factor hn hc
  by_cases h : a = b
  · subst b
    have hna : ¬ Prime a := fun hp => hs ⟨a,hp,he⟩
    obtain ⟨c,d,hc',hd,hcd⟩ := composite_factor ha hna
    refine ⟨c,d*a,hc',?_,?_⟩
    · have h1 := Nat.mul_le_mul_left c hd
      have h2 := Nat.mul_le_mul_right a hd
      rw [Nat.mul_two] at h1
      rw [Nat.two_mul] at h2
      omega
    · rw [← Nat.mul_assoc,hcd,he]
  · by_cases o : a < b
    · exact ⟨a,b,ha,o,he⟩
    · exact ⟨b,a,hb,by omega,(Nat.mul_comm b a).trans he⟩

theorem gap_zero_iff {n : Nat} (hn : 2 ≤ n) : gap n = 0 ↔ Prime n := by
  rw [← sigma_prime_iff hn]
  have h := baseline hn
  unfold gap
  omega

/-- The two divisors contribute at least their sum, with a known square. -/
theorem separation {n a b : Nat} (ha : 2 ≤ a) (hab : a < b) (he : a*b = n) :
    4*n + (b-a)^2 ≤ (gap n)^2 := by
  have hbn : b < n := by
    have h := Nat.mul_le_mul_right b ha
    rw [Nat.two_mul] at h
    omega
  have bound := pair_bound ha hab hbn ⟨b,he.symm⟩ ⟨a,he.symm.trans (Nat.mul_comm a b)⟩
  have eq : 4*n + (b-a)^2 = (a+b)*(a+b) := by
    rw [← he]
    obtain ⟨k,hk⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt hab)
    subst b
    rw [Nat.add_sub_cancel_left, Nat.pow_succ, Nat.pow_one]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm k a]
    omega
  rw [eq, Nat.pow_succ, Nat.pow_one]
  exact Nat.mul_le_mul bound bound

theorem other_composites {n : Nat} (hn : 2 ≤ n) (hc : ¬ Prime n) (hs : ¬ PrimeSquare n) :
    4*n < (gap n)^2 := by
  obtain ⟨a,b,ha,hab,he⟩ := different_pair hn hc hs
  have lower := separation ha hab he
  have pos := Nat.pow_pos (show 0 < b-a by omega) (n:=2)
  omega

theorem gap_eq_iff {n : Nat} (hn : 2 ≤ n) : (gap n)^2 = n ↔ PrimeSquare n := by
  constructor
  · intro eq
    by_cases hp : Prime n
    · rw [(gap_zero_iff hn).mpr hp, Nat.pow_succ, Nat.pow_one, Nat.zero_mul] at eq
      omega
    by_cases hs : PrimeSquare n
    · exact hs
    · have h := other_composites hn hp hs
      omega
  · rintro ⟨p, hp, rfl⟩
    rw [square_gap hp, Nat.pow_succ, Nat.pow_one]

theorem gap_bound {n : Nat} (hn : 2 ≤ n) (hc : ¬ Prime n) : n ≤ (gap n)^2 := by
  by_cases hs : PrimeSquare n
  · exact Nat.le_of_eq ((gap_eq_iff hn).mpr hs).symm
  · have h := other_composites hn hc hs
    omega

/-- A product of two distinct primes has exactly those two interior terms. -/
theorem semiprime_gap {a b : Nat} (ha : Prime a) (hb : Prime b) (hab : a < b) :
    gap (a*b) = a+b := by
  have ha2 := ha.1
  have h := Nat.mul_le_mul_right b ha2
  rw [Nat.two_mul] at h
  have divs (d : Nat) (hd : d ∣ a*b) : d=1 ∨ d=a ∨ d=b ∨ d=a*b := by
    obtain ⟨x,y,hx,hy,rfl⟩ := Nat.dvd_mul.mp hd
    rcases ha.2 x hx with i|i <;> rcases hb.2 y hy with j|j <;> simp [i,j]
  have top := no_terms (a*b) (a:=b) (b:=a*b-1) (by omega) (by
    intro d lo hi hd
    rcases divs d hd with i|i|i|i <;> omega)
  have mid := no_terms (a*b) (a:=a) (b:=b-1) (by omega) (by
    intro d lo hi hd
    rcases divs d hd with i|i|i|i <;> omega)
  have bot := no_terms (a*b) (a:=1) (b:=a-1) (by omega) (by
    intro d lo hi hd
    rcases divs d hd with i|i|i|i <;> omega)
  unfold gap
  rw [last_term (by omega), top, add_term (by omega) (Nat.dvd_mul_left b a),
      mid, add_term (by omega) (Nat.dvd_mul_right a b), bot, first_term]
  omega

theorem twin_prime_factor {n a x : Nat} (ha : 3 ≤ a) (he : a*(a+2) = n)
    (eq : (gap n)^2 = 4*n + 4) (hx : 2 ≤ x) (hi : x ≤ a+2) (hxdiv : x ∣ n) :
    Prime x := by
  apply Classical.byContradiction
  intro hcx
  obtain ⟨c,d,hc,hd,hcd⟩ := composite_factor hx hcx
  have dc : c ∣ n := Nat.dvd_trans ⟨d,hcd.symm⟩ hxdiv
  have h := Nat.mul_le_mul_left c hd
  rw [Nat.mul_two] at h
  have h' := Nat.mul_le_mul_right (a+2) ha
  rw [he] at h'
  have l := monotone n (a:=1) (b:=c-1) (by omega)
  have m := monotone n (a:=c) (b:=a-1) (by omega)
  have r := monotone n (a:=a) (b:=a+2-1) (by omega)
  have u := monotone n (a:=a+2) (b:=n-1) (by omega)
  rw [first_term] at l
  rw [add_term (by omega) dc] at m
  rw [add_term (by omega) (show a ∣ n from ⟨a+2,he.symm⟩)] at r
  rw [add_term (by omega) (show a+2 ∣ n from ⟨a,he.symm.trans (Nat.mul_comm a _)⟩)] at u
  have high : a+(a+2) < gap n := by
    unfold gap
    rw [last_term (by omega)]
    omega
  have strict := Nat.mul_lt_mul_of_pos_left high (show 0 < a+(a+2) by omega)
  have weak := Nat.mul_le_mul_right (gap n) (Nat.le_of_lt high)
  have clash := Nat.lt_of_lt_of_le strict weak
  rw [Nat.pow_succ, Nat.pow_one, ← he] at eq
  have ident : (a+(a+2))*(a+(a+2)) = 4*(a*(a+2)) + 4 := by
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm 2 a]
    omega
  rw [ident, ← he] at clash
  exact Nat.ne_of_lt clash eq.symm

def TwinProduct (n : Nat) : Prop :=
  ∃ p : Nat, Prime p ∧ Prime (p+2) ∧ p*(p+2) = n

theorem odd_pair {n : Nat} (hn : 2 ≤ n) (odd : n%2 = 1) (hc : ¬ Prime n)
    (hs : ¬ PrimeSquare n) :
    ∃ a b : Nat, 3 ≤ a ∧ a+2 ≤ b ∧ a*b = n ∧ 4*n + (b-a)^2 ≤ (gap n)^2 := by
  obtain ⟨a,b,ha,hab,he⟩ := different_pair hn hc hs
  rw [← he, Nat.mul_mod] at odd
  have ao : a%2 ≠ 0 := by intro h; simp [h] at odd
  have bo : b%2 ≠ 0 := by intro h; simp [h] at odd
  exact ⟨a,b,by omega,by omega,he,separation ha hab he⟩

theorem odd_bound {n : Nat} (hn : 2 ≤ n) (odd : n%2 = 1) (hc : ¬ Prime n)
    (hs : ¬ PrimeSquare n) : 4*n + 4 ≤ (gap n)^2 := by
  obtain ⟨a,b,ha,hab,he,bound⟩ := odd_pair hn odd hc hs
  have h : 4 ≤ (b-a)^2 := Nat.pow_le_pow_left (show 2 ≤ b-a by omega) 2
  omega

theorem twin_iff {n : Nat} (hn : 2 ≤ n) (odd : n%2 = 1) :
    (gap n)^2 = 4*n + 4 ↔ TwinProduct n := by
  constructor
  · intro eq
    have hc : ¬ Prime n := by
      intro hp
      rw [(gap_zero_iff hn).mpr hp, Nat.pow_succ, Nat.pow_one, Nat.zero_mul] at eq
      omega
    have hs : ¬ PrimeSquare n := by
      intro h
      rw [(gap_eq_iff hn).mpr h] at eq
      omega
    obtain ⟨a,b,ha,hab,he,bound⟩ := odd_pair hn odd hc hs
    have hb : b = a+2 := by
      by_cases hx : 3 ≤ b-a
      · have h : 9 ≤ (b-a)^2 := Nat.pow_le_pow_left hx 2
        omega
      · omega
    subst b
    exact ⟨a,twin_prime_factor ha he eq (by omega) (by omega) ⟨a+2,he.symm⟩,
      twin_prime_factor ha he eq (by omega) (by omega) ⟨a,he.symm.trans (Nat.mul_comm a _)⟩,he⟩
  · rintro ⟨p,hp,hq,rfl⟩
    rw [semiprime_gap hp hq (by omega), Nat.pow_succ, Nat.pow_one]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm 2 p]
    omega

example : sigma 13 = 14 ∧ sigma 25 = 31 ∧ sigma 15 = 24 ∧ sigma 21 = 32 := by decide

#print axioms sigma_prime_iff
#print axioms gap_zero_iff
#print axioms gap_eq_iff
#print axioms other_composites
#print axioms gap_bound
#print axioms odd_bound
#print axioms twin_iff

end PrimeLight.DivisorSignal
