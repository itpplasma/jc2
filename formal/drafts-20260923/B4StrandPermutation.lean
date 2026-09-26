/- SPDX-License-Identifier: Apache-2.0 -/

import JC2Formal.CurrentC.ArtinBraidActionHom

/-!
# The standard permutation action of `B₄`

This presentation-theoretic map records the action of the three Artin
generators on four strand labels.
-/

namespace JC2Formal.CurrentC

/-- The adjacent transpositions of the four strand labels. -/
def b4StrandSwap : Fin 3 → Equiv.Perm (Fin 4)
  | 0 => Equiv.swap 0 1
  | 1 => Equiv.swap 1 2
  | 2 => Equiv.swap 2 3

private theorem b4StrandSwap_adjacent_forward (i j : Fin 3)
    (hij : i.val + 1 = j.val) :
    b4StrandSwap i * b4StrandSwap j * b4StrandSwap i =
      b4StrandSwap j * b4StrandSwap i * b4StrandSwap j := by
  fin_cases i <;> fin_cases j <;> norm_num at hij ⊢ <;> decide

private theorem b4StrandSwap_adjacent_backward (i j : Fin 3)
    (hij : j.val + 1 = i.val) :
    b4StrandSwap i * b4StrandSwap j * b4StrandSwap i =
      b4StrandSwap j * b4StrandSwap i * b4StrandSwap j := by
  fin_cases i <;> fin_cases j <;> norm_num at hij ⊢ <;> decide

private theorem b4StrandSwap_distant_forward (i j : Fin 3)
    (hij : i.val + 1 < j.val) :
    b4StrandSwap i * b4StrandSwap j = b4StrandSwap j * b4StrandSwap i := by
  fin_cases i <;> fin_cases j <;> norm_num at hij ⊢ <;> decide

private theorem b4StrandSwap_distant_backward (i j : Fin 3)
    (hij : j.val + 1 < i.val) :
    b4StrandSwap i * b4StrandSwap j = b4StrandSwap j * b4StrandSwap i := by
  fin_cases i <;> fin_cases j <;> norm_num at hij ⊢ <;> decide

/-- The standard strand-permutation homomorphism from `B₄` to `S₄`. -/
def b4StrandPermutation : ArtinBraidGroup 4 →* Equiv.Perm (Fin 4) :=
  ArtinBraidActionData.hom
    { generator := b4StrandSwap
      adjacent_forward := b4StrandSwap_adjacent_forward
      adjacent_backward := b4StrandSwap_adjacent_backward
      distant_forward := b4StrandSwap_distant_forward
      distant_backward := b4StrandSwap_distant_backward }

@[simp] theorem b4StrandPermutation_sigma0 :
    b4StrandPermutation (ArtinBraidGroup.sigma (n := 4) 0) = Equiv.swap 0 1 :=
  ArtinBraidActionData.hom_sigma _ 0

@[simp] theorem b4StrandPermutation_sigma1 :
    b4StrandPermutation (ArtinBraidGroup.sigma (n := 4) 1) = Equiv.swap 1 2 :=
  ArtinBraidActionData.hom_sigma _ 1

@[simp] theorem b4StrandPermutation_sigma2 :
    b4StrandPermutation (ArtinBraidGroup.sigma (n := 4) 2) = Equiv.swap 2 3 :=
  ArtinBraidActionData.hom_sigma _ 2

end JC2Formal.CurrentC
