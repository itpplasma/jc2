import JC2Formal.Phase2.PairNormalizationEtaleImageComplement

noncomputable section

open AlgebraicGeometry CategoryTheory JC2Formal.FunctionFieldAdapter

namespace JC2Formal.Phase2

theorem pairNormalization_genericPoint_comap_zero
    {P Q : JC2Challenge.Poly} :
    (⊥ : Ideal (PairNormalizationRing P Q)).comap
        (algebraMap (PairNormalizationBaseRing P Q)
          (PairNormalizationRing P Q)) = ⊥ := by
  ext x
  constructor
  · intro hx
    exact hx
  · intro hx
    exact hx

theorem pairNormalizationSchemeMorphism_genericPoint
    {P Q : JC2Challenge.Poly} :
    pairNormalizationSchemeMorphism P Q
        (⟨(⊥ : Ideal (PairNormalizationRing P Q)), inferInstance⟩ :
          PrimeSpectrum (PairNormalizationRing P Q)) =
      (⟨(⊥ : Ideal (PairNormalizationBaseRing P Q)), inferInstance⟩ :
        PrimeSpectrum (PairNormalizationBaseRing P Q)) := by
  apply PrimeSpectrum.ext
  exact pairNormalization_genericPoint_comap_zero

theorem pairNormalization_genericPoint_mem_etaleImageComplement
    {P Q : JC2Challenge.Poly} (hK : JC2Challenge.IsKeller P Q) :
    pairNormalizationSchemeMorphism P Q
        (⟨(⊥ : Ideal (PairNormalizationRing P Q)), inferInstance⟩ :
          PrimeSpectrum (PairNormalizationRing P Q)) ∈
      pairNormalizationEtaleImageComplement hK := by
  rw [pairNormalizationSchemeMorphism_genericPoint]
  exact baseGenericPrime_mem_pairNormalizationEtaleImageComplement hK

theorem pairNormalization_genericPoint_mem_etaleLocus_of_imageComplement
    {P Q : JC2Challenge.Poly} (hK : JC2Challenge.IsKeller P Q) :
    (⟨(⊥ : Ideal (PairNormalizationRing P Q)), inferInstance⟩ :
        PrimeSpectrum (PairNormalizationRing P Q)) ∈
      Algebra.etaleLocus (PairNormalizationBaseRing P Q)
        (PairNormalizationRing P Q) :=
  pairNormalization_genericPoint_mem_etaleLocus P Q

#print axioms JC2Formal.Phase2.pairNormalization_genericPoint_comap_zero
#print axioms JC2Formal.Phase2.pairNormalizationSchemeMorphism_genericPoint
#print axioms JC2Formal.Phase2.pairNormalization_genericPoint_mem_etaleImageComplement

end JC2Formal.Phase2
