import Lib.DiscreteSeries.Bruhat.BigCell

/-! Part of: Poincaré series along a Bessel subgroup, unfolding; unipotent strong approximation
(known result; see Lib.Adelic.Poincare.BesselSubgroup).

Set-up used by: Poincaré series along a Bessel subgroup, unfolding; unipotent strong approximation.

This file: Block embedding of U(k) onto the reductive part H of the Bessel subgroup. -/

attribute [local simp] Matrix.mul_apply splitPairingMatrix

attribute [local simp←] Matrix.ext_iff

/-- The embedding of the unitary group of the identity form on A^κ into the unitary group of the
whole space with middle form `Shape.middlePairingMatrix` N,
acting on X₀ and fixing the other basis vectors. -/
@[local simp, simps! -isSimp apply_coe_val] noncomputable def toFrameStabilizer {A} [CommRing A] [StarRing
  A] (𝔰 : Shape) (N : A) := ((Units.map
  ⟨⟨(Matrix.fromBlocks 1 0 0 <| ·.fromBlocks 0 0 1 |>.fromBlocks 0 0 1), by simp⟩, by simp⟩).comp
  (U 1).subtype).codRestrict (𝔰.middlePairingMatrix N).G (by
                                                    simp [↓mem_U, middlePairingMatrix])

variable {A : Type} [CommRing A] [StarRing A] {𝔰} {N : A}

@[simp] lemma toFrameStabilizer_mem u : toFrameStabilizer 𝔰 N u ∈ frameStabilizer := by
                                                                aesop_cat

lemma exists_toFrameStabilizer_eq {h} (hh : h ∈ frameStabilizer) (hN : IsUnit N := by
                                                                      simp) : ∃ u, h =
  toFrameStabilizer 𝔰 N u := by
  cases by simpa [floorGroup_apply hh, mem_U, middlePairingMatrix, hN.mul_right_eq_zero] using h.2
  use U.of (by simp)
    (h.1.1.submatrix 𝔰.indexX₀ 𝔰.indexX₀) ?_ <;> ext : 2 <;> simp [floorGroup_apply hh] <;> aesop

lemma exists_levelUnipotent_mul_toFrameStabilizer [TraceOne A] [IsHermUnit (𝔰.middlePairingMatrix N).splitPairingMatrix] {s} (h :
  s ∈ equivarianceGroup) (hN : IsUnit N := by
                                    simp) :
  ∃ u ∈ levelUnipotent, ∃ g, s = u * toFrameStabilizer 𝔰 N g := by
                                                    grind [mem_equivarianceGroup, exists_toFrameStabilizer_eq]
