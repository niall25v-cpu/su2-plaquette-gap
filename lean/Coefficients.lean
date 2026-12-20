import Init

/-!
Integer certificates for the four supporting lines in Section 5.
All vector entries are thousandths. The target is in tenths.
This file checks the rational constants only. It does not formalise
the analysis of the operators, the gap theorem or the continuum limit.
-/
namespace PlaquetteGap
def N : Nat := 1000
def Disk (a b : Nat) : Prop := a*a + b*b ≤ N*N
def Physical (p a b c r e f goal : Nat) : Prop :=
  let k := 5*N + 2*b
  let h := (6 + 6*p)*N*N + 6*a*N + 5*k*c + 9*(p-1)*e*N
  let loss := 5*k*N + 9*(p-1)*N*N
  let slope := k*r + 3*(p-1)*f*N
  Disk a b ∧ Disk c r ∧ Disk e f ∧
  30*h > 30*loss + 16*goal*N*N ∧
  slope*slope > 12*p*p*N*N*N*N

def OddSector (p c r e f goal : Nat) : Prop :=
  let h := 75*c + 9*(p-3)*e
  let loss := (12+3*p)*N
  let slope := 15*r + 3*(p-3)*f
  Disk c r ∧ Disk e f ∧ 30*h > 30*loss + 16*goal*N ∧
  slope*slope > 12*p*p*N*N

theorem threePhysical : Physical 3 714 700 620 784 435 900 11 := by
  unfold Physical Disk N
  decide
theorem fourPhysical : Physical 4 600 800 557 830 361 932 3 := by
  unfold Physical Disk N
  decide
theorem threeOdd : OddSector 3 720 693 0 0 60 := by
  unfold OddSector Disk N
  decide
theorem fourOdd : OddSector 4 638 770 638 770 55 := by
  unfold OddSector Disk N
  decide

end PlaquetteGap
