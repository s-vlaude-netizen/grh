# Functional names in the readable edition

Mathematics names its objects after the people who found them, which says who, and not what.  In this edition the declarations of the proof that carry such a name are renamed after what they do (rules: `maps/functional_glossary.tsv` of the tools repository; the rename is exact, made with the compiler's own reference files, see `notes/NAMING.md`).  The proof is the same: only names changed.  Names that echo a Mathlib term (`IsHaarMeasure`, `HaarChar`, ...) keep it, so that a lemma about Mathlib's notion still says so.

560 renamed declarations in 10 families.  Each row: the new name, the old name, where it is declared, the first sentence of its doc comment (the authors' own).

| eponym | functional word | what it means | declarations |
|---|---|---|---|
| Hecke character | idele class character | a continuous circle-valued character of the ideles that is trivial on the principal ideles | 14 |
| Hecke algebra | double coset algebra | the algebra of double coset operators | 9 |
| Tate twist and lattice | cyclotomic twist, cyclotomic lattice | the twist by powers of the cyclotomic character; the lattice O(1) on which the Galois group acts through it | 5 |
| Weyl element (swap) | swap element | exchanges the isotropic vectors with their duals on the first hyperbolic pairs | 23 |
| Weyl representation | highest-weight representation | the representation of GL_n on the Schur module of a weight, and what is built from it | 66 |
| Kummer chart | root tower chart | a chart adapted to the tower of p-power roots of an element | 262 |
| Kummer sequence | n-th power sequence | the exact sequence of the n-th power map on the multiplicative group | 2 |
| Gram matrix | pairing matrix | the matrix of the values of a pairing (inner product, hermitian form) on a basis | 113 |
| Artin map | reciprocity map | the map of class field theory from ideles (or ideals) to the Galois group | 43 |
| Haar measure | invariant measure | the translation-invariant measure on a locally compact group | 23 |


## Hecke character (14)

| functional name | old name | kind | declared in | doc comment |
|---|---|---|---|---|
| `AlgIdeleClassChar` | `AlgHeckeChar` | abbrev | `Lib/General/Groups/ArtinDefs.lean:91` | The type of algebraic Hecke characters of K: |
| `AlgIdeleClassChar.avatar` | `AlgHeckeChar.avatar` | def | `Lib/ClassField/Global/Avatars.lean:257` | The p-adic avatar: |
| `AlgIdeleClassChar.avatar_frob` | `AlgHeckeChar.avatar_frob` | lemma | `Lib/PadicHodge/Characters/LocalCharacters.lean:51` | If w ∤ ℓ and θ is unramified at w, the ℓ-adic avatar of θ at a geometric Frobenius at A over w equals ι of the value of θ at the local idele of the chosen uniformiser at  |
| `AlgIdeleClassChar.avatar_localReciprocity` | `AlgHeckeChar.avatar_localArtin` | lemma | `Lib/ClassField/Global/Avatars.lean:264` | Let A lie over v, with v ∤ p or n_σ = 0 whenever ιℓ∘σ induces v. |
| `AlgIdeleClassChar.baseChange` | `AlgHeckeChar.baseChange` | def | `Lib/GaloisRep/Division/MultiplicityFreeSum.lean:130` | Base change ω ∘ N to E of an algebraic Hecke character ω of K₀; |
| `AlgIdeleClassChar.continuous_avatar` | `AlgHeckeChar.continuous_avatar` | lemma | `Lib/ClassField/Global/Avatars.lean:258` |  |
| `AlgIdeleClassChar.eventually_avatar_frob` | `AlgHeckeChar.eventually_avatar_frob` | lemma | `Lib/PadicHodge/Characters/LocalCharacters.lean:57` |  |
| `IdeleClassChar` | `HeckeChar` | abbrev | `Lib/ClassField/HeckeCharacter/CharacterDefs.lean:23` | The group of unitary Hecke characters of E: |
| `IdeleClassChar.atUnif` | `HeckeChar.atUnif` | def | `Lib/ClassField/HeckeCharacter/CharacterDefs.lean:39` | The value of the Hecke character χ at the local idele given by the chosen uniformiser at the finite place w. |
| `IdeleClassChar.finPart` | `HeckeChar.finPart` | def | `Lib/ClassField/HeckeCharacter/CharacterDefs.lean:34` | The homomorphism sending a unitary Hecke character of E to its restriction to the finite ideles, with values in ℂ^×. |
| `IdeleClassChar.isHeckeOfType_finPart` | `HeckeChar.isHeckeOfType_finPart` | lemma | `Lib/ClassField/HeckeL/AutCharLFunction.lean:40` | If the unitary Hecke character χ is z ↦ ∏_w (z_w/\|z_w\|)^{n_w} at infinity, its finite part has type n: |
| `IdeleClassChar.norm_atUnif` | `HeckeChar.norm_atUnif` | lemma | `Lib/Weil/Unramified/HeckeTransfer.lean:39` |  |
| `algIdeleClassChars` | `algHeckeChars` | def | `Lib/General/Groups/ArtinDefs.lean:84` | The group of pairs (θ, n): |
| `exists_twist_algIdeleClassChar` | `exists_twist_algHeckeChar` | lemma | `Lib/GaloisRep/Division/MultiplicityFreeSum.lean:145` | Twisting by an algebraic Hecke character ω of E of type n: |

## Hecke algebra (9)

| functional name | old name | kind | declared in | doc comment |
|---|---|---|---|---|
| `BaseLevel.charpoly_mem_doubleCosetAlgebra` | `BaseLevel.charpoly_mem_heckeAlgebra` | lemma | `New/Patching/OnePrimeTie.lean:66` | Let N_x(g) be a(g) times the Galois representation of x, for a character a with values in O. |
| `BaseLevel.doubleCosetAlgebra` | `BaseLevel.heckeAlgebra` | def | `Lib/LocalGL/TaylorWiles/HeckeAlgebra.lean:67` | The Hecke algebra: |
| `BaseLevel.isClosed_doubleCosetAlgebra` | `BaseLevel.isClosed_heckeAlgebra` | lemma | `Lib/LocalGL/TaylorWiles/HeckeAlgebra.lean:74` | The Hecke algebra is closed in the space of Q̄_ℓ-valued functions on systems. |
| `Data.commute_doubleCosetAlgebra_principalRep` | `Data.commute_heckeAlgebra_principalRep` | lemma | `New/Selmer/FitTwists.lean:163` |  |
| `Data.doubleCosetAlgebra` | `Data.heckeAlgebra` | def | `New/Selmer/FitTwists.lean:119` | The Hecke algebra away from g: |
| `doubleCosetAlgebra` | `heckeAlgebra` | def | `Lib/Shimura/IntegralModel/NeatLevel.lean:147` | The Hecke algebra: |
| `doubleCosetAlgebra.heckeCosetFn_conj` | `heckeAlgebra.heckeCosetFn_conj` | lemma | `Lib/Shimura/Transfer/MarkedPairs.lean:47` |  |
| `doubleCosetAlgebra.mem_GUPlus_of_ne_zero` | `heckeAlgebra.mem_GUPlus_of_ne_zero` | lemma | `Lib/Shimura/Transfer/MarkedPairs.lean:50` |  |
| `mem_doubleCosetAlgebra` | `mem_heckeAlgebra` | lemma | `Lib/Shimura/HeckeTower/WildType.lean:83` |  |

## Tate twist and lattice (5)

| functional name | old name | kind | declared in | doc comment |
|---|---|---|---|---|
| `Lift.CyclotomicTwist.smallPart_spec` | `Lift.TateTwist.smallPart_spec` | lemma | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:98` | Let S be the image of W(𝔪^♭) in M=W(C^♭)⊗ℤ/p^m(1). |
| `Lift.RootTowerChart.cyclotomicLattice` | `Lift.KummerChart.tateLattice` | abbrev | `New/Lift/LongGap.lean:23` | The lattice datum O(1), on which Γ acts through the cyclotomic character, with jump set {−1} at every letter (`Lift.RootTowerChart.Letter`, a unit of the field with p^f e |
| `cyclotomicTwist` | `tateTwist` | def | `Lib/ClassField/Places/SelmerDefs.lean:86` | The rank-one representation Λ(−e): |
| `cyclotomicTwist_smul` | `tateTwist_smul` | lemma | `New/Selmer/DeterminantBound.lean:87` |  |
| `hasTriangleCost_cyclotomicTwist` | `hasTriangleCost_tateTwist` | lemma | `New/Selmer/TateTwistSteps.lean:28` | Assume `IsPrimeTriangle`. |

## Weyl element (swap) (23)

| functional name | old name | kind | declared in | doc comment |
|---|---|---|---|---|
| `Filling.coe_swapElem_mul` | `Filling.coe_weylElem_mul` | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:540` |  |
| `Filling.frameDisc_swapElem_mul` | `Filling.frameDisc_weylElem_mul` | lemma | `New/Filling/StableCells.lean:88` | For σ in the unitary group of the middle space, t = h(z, σz) and d the product of the first ϱ units of p, `frameDisc` N of Z(w_p σ) is d d̄ (t t̄ − N²); |
| `Filling.framePairingMatrix_swapElem_mul` | `Filling.frameGram_weylElem_mul` | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:544` |  |
| `Filling.ratToInf_swapElem_mul` | `Filling.ratToInf_weylElem_mul` | lemma | `New/Filling/GlobalToLocal.lean:68` |  |
| `Level.lintegral_swapRatio_mul` | `Level.lintegral_weylRatio_mul` | lemma | `New/RealPlace/LevelGauge.lean:144` | For j ≤ ϱ and measurable Φ ≥ 0, ∫ Φ(w_q⁻¹w_p x) dθ(x) = ∏_{a=1}^{j} md(p_a/q_a)^{\|κ\|+2(ϱ−a+1)} ∫ Φ dθ, where θ = θ_{ϱ+1} ∗ ⋯ ∗ θ₀ and w_p, w_q have length j. |
| `Place.swapLaw` | `Place.weylLaw` | abbrev | `Lib/DiscreteSeries/Bruhat/BigCell.lean:249` | The law of w_l(c)⁻¹, w_l(c) the Weyl element of floor l, when c in A has the measure md(c)^{d_l} dc, d_l = \|κ\| + 1 + 2(ϱ − l − 1). |
| `coe_swapRatio` | `coe_weylRatio` | lemma | `New/RealPlace/Size.lean:31` |  |
| `commute_swapElem` | `commute_weylElem` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:209` |  |
| `commute_swapOn` | `commute_weylOn` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:196` |  |
| `continuous_swapElem` | `continuous_weylElem` | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:330` |  |
| `floorSwap` | `floorWeyl` | def | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:59` | The Weyl element w_l(c): |
| `floorSwap_mem_floorGroup` | `floorWeyl_mem_floorGroup` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:194` |  |
| `framePairingMatrix_floorSwap` | `frameGram_floorWeyl` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:224` |  |
| `measurable_floorSwap` | `measurable_floorWeyl` | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:337` | For a place A and any l, the map from A to the unitary group sending c to the Weyl element w_l(c) (`floorSwap`) is measurable. |
| `swapElem` | `weylElem` | def | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:55` | The Weyl element w_p of length l: |
| `swapElem_mul_left_comm` | `weylElem_mul_left_comm` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:213` |  |
| `swapElem_star` | `weylElem_star` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:211` |  |
| `swapElem_succ` | `weylElem_succ` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:203` |  |
| `swapElem_update` | `weylElem_update` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:206` |  |
| `swapElem_zero` | `weylElem_zero` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:201` |  |
| `swapOn` | `weylOn` | def | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:46` | The isometry e ↦ ce*, e* ↦ e/c̄, c = p(a), on the hyperbolic pair of each floor a < ϱ satisfying P with p(a) a unit; |
| `swapRatio` | `weylRatio` | def | `New/RealPlace/Size.lean:29` | The element w_q⁻¹w_p of the unitary group of V over A, for the Weyl elements w_p, w_q of length j. |
| `swapRatio_inv` | `weylRatio_inv` | lemma | `New/RealPlace/Size.lean:36` |  |

## Weyl representation (66)

| functional name | old name | kind | declared in | doc comment |
|---|---|---|---|---|
| `Data.Pair.highestWeightRepGauge_pointKernel_le_one` | `Data.Pair.weylGauge_pointKernel_le_one` | lemma | `New/Exchange/TriangleLevelExponent.lean:77` | If the prime l is coprime to the norm of every place in Q(ϑ), then `Data.Pair.denomBound` times the jet `Data.Pair.pointKernel` at (g, h) is integral at h: |
| `Data.highestWeightRepNormSq_Bmu_le` | `Data.weylNormSq_Bmu_le` | lemma | `New/Columns/LocalStatement.lean:201` | Size bound. |
| `Data.highestWeightRepNormSq_linePolyCoords_le` | `Data.weylNormSq_linePolyCoords_le` | lemma | `New/Rows/LineCoordinates.lean:199` | For 1 ≤ j ≤ m, specialising the coordinates `Data.linePolyCoords` by z and φ: |
| `Data.highestWeightRepNormSq_restrictToY_le` | `Data.weylNormSq_restrictToY_le` | lemma | `New/Seesaw/LiftCharacters.lean:41` |  |
| `DividedSplitting.highestWeightRepGauge_cartanProduct_le` | `DividedSplitting.weylGauge_cartanProduct_le` | lemma | `New/Rows/CartanIntegrality.lean:56` | Let L be glued for s and M ≠ 0 an integer in the ideal of the chosen places. |
| `DividedSplitting.norm_schur_inv_cols_le_highestWeightRepGauge` | `DividedSplitting.norm_schur_inv_cols_le_weylGauge` | lemma | `New/Rows/CartanIntegrality.lean:29` | Let 0 ≠ M ∈ 𝔐, the modulus at the places `O.chosenPlace`, `HasColumnsBelow` n l κ, g⁻¹·inc f = inc f·h⁻¹, and ϖ·(f-columns of `L.reducedInverse`)·K vanish off columns S f |
| `IsHCParam.pairingMatrixForm_conjWeylRep_eq_dsCoeff` | `IsHCParam.gramForm_conjWeylRep_eq_dsCoeff` | lemma | `Lib/Adelic/CuspForms/WeightParameter.lean:61` | If l is twice the Harish-Chandra parameter of (κ, e), the matrix coefficient ⟨v⁺, ρ(x)v⁺⟩ of ρ = `conjWeylRep` on the product of compact groups U(n), at v⁺ = `highestVect |
| `PolyRep.cm_mulVec_highestWeightRepEval` | `PolyRep.cm_mulVec_weylEval` | lemma | `Lib/GLn/Branching/BranchingVector.lean:87` | Over any commutative ring, the matrix of coordinates of the products of basis minor products for κ and κ' sends the evaluation vector ev_y for κ + κ' to the tensor produc |
| `PolyRep.coe_highestWeightRepNormSq` | `PolyRep.coe_weylNormSq` | lemma | `Lib/GLn/Branching/BranchingVector.lean:53` |  |
| `PolyRep.eval_highestWeightRepKernel_permArray` | `PolyRep.eval_weylKernel_permArray` | lemma | `Lib/GLn/SchurModule/Hook.lean:59` |  |
| `PolyRep.exists_int_branching_of_highestWeightRepKernel` | `PolyRep.exists_int_branching_of_weylKernel` | lemma | `Lib/GLn/Branching/Branching.lean:175` | If c·K_{γ(·+1)}·K_{κ'} = `toPoly` η, η integral of type κ₀ (kernels `highestWeightRepKernel` at the cyclic shift and at 1), some integer matrix B has BᵀG·ev₁ = coordinate |
| `PolyRep.exists_smul_highestWeightRepKernel_mul_eq_toPoly` | `PolyRep.exists_smul_weylKernel_mul_eq_toPoly` | lemma | `Lib/GLn/Branching/BranchingVector.lean:165` | Let κ₀(h) = κ'(h)+γ(h) for 0<h<\|n_τ\|, κ'(i) = 0 for i<q, and f number the rows with `rowPos` ≤ f+1. |
| `PolyRep.ext_highestWeightRepEval` | `PolyRep.ext_weylEval` | lemma | `Lib/GLn/SchurModule/Gram.lean:33` | Over an infinite domain R, two linear maps L, L' from coordinate vectors of weight κ to a free module are equal if D(y)L(ev_y) = D(y)L'(ev_y) for all arrays y, where D =  |
| `PolyRep.ext_schur_highestWeightRepEval` | `PolyRep.ext_schur_weylEval` | lemma | `Lib/GLn/Branching/Branching.lean:30` | Over a field K of characteristic zero, two linear maps on coordinate vectors of weight κ that agree on all S_κ(g)ev, g in ∏_τ GL(n_τ,K), with ev the evaluation vector at  |
| `PolyRep.highestWeightRepKernel_borelMul` | `PolyRep.weylKernel_borelMul` | lemma | `Lib/GLn/SchurModule/Gram.lean:55` |  |
| `PolyRep.highestWeightRepKernel_symm` | `PolyRep.weylKernel_symm` | lemma | `Lib/GLn/SchurModule/Gram.lean:52` | The kernel K(x, y) = f(yᵀx) of `highestWeightRepKernel` is symmetric: |
| `PolyRep.highestWeightRepNormSq_highestWeightRepEval_permArray` | `PolyRep.weylNormSq_weylEval_permArray` | lemma | `Lib/GLn/Branching/BranchingVector.lean:61` | For bijections e_τ from the rows n_τ onto {0, …, \|n_τ\| − 1}, the evaluation vector at the permutation array `permArray` of e has squared norm 1 for the Gram form `highest |
| `PolyRep.highestWeightRepPairingMatrix_eq_submatrix` | `PolyRep.weylGram_eq_submatrix` | lemma | `Lib/GLn/SchurModule/Gram.lean:105` | The Gram matrix `highestWeightRepPairingMatrix` does not depend on the labelling of the places: |
| `PolyRep.map_highestWeightRepKernel` | `PolyRep.map_weylKernel` | lemma | `Lib/GLn/SchurModule/Gram.lean:42` |  |
| `PolyRep.nablaCombination_highestWeightRepPairingMatrixOver_mulVec` | `PolyRep.nablaCombination_weylGramOver_mulVec` | lemma | `Lib/GLn/SchurModule/Gram.lean:66` |  |
| `PolyRep.rowSubst_highestWeightRepKernel_permArray` | `PolyRep.rowSubst_weylKernel_permArray` | lemma | `Lib/GLn/SchurModule/Gram.lean:77` |  |
| `PolyRep.schur_conjTranspose_highestWeightRepPairingMatrix_schur` | `PolyRep.schur_conjTranspose_weylGram_schur` | lemma | `Lib/Adelic/CuspForms/DeltaForms.lean:35` | If the sizes fit κ (`FitsRanks`), then for complex n'_τ×n_τ matrices w_τ, z_τ: |
| `PolyRep.star_highestWeightRepEval` | `PolyRep.star_weylEval` | lemma | `Lib/GLn/Branching/BranchingVector.lean:55` |  |
| `conjHighestWeightMatrix` | `conjWeylMatrix` | abbrev | `Lib/GLn/SchurModule/WeightRepBasic.lean:20` | The matrix representation of the product over places of the unitary groups of the diagonal form of signs s: |
| `highestWeightRep` | `weylRep` | def | `Lib/GLn/SchurModule/RationalRep.lean:11` | The monoid homomorphism from ∏_τ GL(n_τ,R) to square matrices sending g to ∏_τ det(g_τ)^{e_τ} times the Schur matrix of g, for integers e_τ. |
| `highestWeightRepDimensionPoly` | `weylDimensionPoly` | def | `Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean:48` | For l = 2λ, the product of λ_i − λ_j over all pairs of indices with λ_j < λ_i, divided by ∏_{i<n} i!. |
| `highestWeightRepEval` | `weylEval` | def | `Lib/General/Algebra/ZerosCostDegree.lean:203` | For an array y over R, the vector whose i-th entry is the value b_i(y) of the basis minor product at y. |
| `highestWeightRepGauge` | `weylGauge` | def | `Lib/GLn/SchurModule/WeightRepBasic.lean:81` | The gauge of ξ at g: |
| `highestWeightRepGauge_classSum_le_one` | `weylGauge_classSum_le_one` | lemma | `Lib/Adelic/Hecke/ClassSumBounds.lean:12` |  |
| `highestWeightRepGauge_deltaForm_le` | `weylGauge_deltaForm_le` | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:104` | For K inside the stabiliser of the standard lattice and χ with values of finite order, the delta form attached to χ, x, v has, at every point g, gauge at ι at most the ga |
| `highestWeightRepGauge_embFin` | `weylGauge_embFin` | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:28` |  |
| `highestWeightRepGauge_le_one_iff` | `weylGauge_le_one_iff` | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:44` |  |
| `highestWeightRepGauge_le_one_of_integralAbove` | `weylGauge_le_one_of_integralAbove` | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:66` |  |
| `highestWeightRepGauge_mul` | `weylGauge_mul` | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:34` | The gauge of ξ at g is unchanged when g is multiplied on the right by an element k integral above p. |
| `highestWeightRepGauge_smul` | `weylGauge_smul` | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:41` |  |
| `highestWeightRepGauge_sum_le` | `weylGauge_sum_le` | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:48` |  |
| `highestWeightRepKernel` | `weylKernel` | def | `Lib/General/Algebra/ZerosCostDegree.lean:190` | For an array y over R, the polynomial x ↦ f(yᵀx), taken blockwise with the first \|n_τ\| columns of y, f the product of leading minors `highestPoly`. |
| `highestWeightRepKernel_mem_nablaFam` | `weylKernel_mem_nablaFam` | lemma | `Lib/GLn/SchurModule/Hook.lean:56` |  |
| `highestWeightRepNormSq` | `weylNormSq` | def | `Lib/GLn/Branching/BranchingVector.lean:21` | For a complex coordinate vector ξ, the real part of ξ* G ξ, where G is the integer Gram matrix. |
| `highestWeightRepNormSq_cartanProduct` | `weylNormSq_cartanProduct` | lemma | `Lib/GLn/Dual/ClassSum.lean:77` |  |
| `highestWeightRepNormSq_comp_smul` | `weylNormSq_comp_smul` | lemma | `Lib/GLn/Branching/BranchingVector.lean:29` |  |
| `highestWeightRepNormSq_deltaForm_le` | `weylNormSq_deltaForm_le` | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:116` | For a level K with a character χ whose values have finite order and σ ∈ Aut ℂ, the value at any g of the delta form δ_x(v) on U(I_n) satisfies ‖σ δ_x(v)(g)‖² ≤ \|Aut(x)\|²· |
| `highestWeightRepNormSq_le_mul_of_toPoly_eq` | `weylNormSq_le_mul_of_toPoly_eq` | lemma | `Lib/GLn/Branching/BranchingVector.lean:126` | If the polynomial attached by the Gram matrix to the complex vector ζ of weight κ+κ' is the product of those attached to ξ (weight κ) and η (weight κ'), then ‖ζ‖² ≤ ‖ξ‖²‖ |
| `highestWeightRepNormSq_nonneg` | `weylNormSq_nonneg` | lemma | `Lib/GLn/Branching/BranchingVector.lean:22` |  |
| `highestWeightRepNormSq_schur_le` | `weylNormSq_schur_le` | lemma | `Lib/Adelic/CuspForms/DeltaForms.lean:45` | If the sizes fit κ (`FitsRanks`), there are reals ρ_{τ,i} ≥ 0 with ∑_{i<\|n_τ\|} ρ_{τ,i} ≤ ∑_{a,b}\|z_τ(a,b)\|² and ‖S_κ(z)ξ‖² ≤ ∏_τ∏_{i<\|n_τ\|} ρ_{τ,i}^{λ(τ,i)}·‖ξ‖² for all  |
| `highestWeightRepNormSq_smul` | `weylNormSq_smul` | lemma | `Lib/GLn/Branching/BranchingVector.lean:25` |  |
| `highestWeightRepPairingMatrix` | `weylGram` | def | `Lib/General/Algebra/ZerosCostDegree.lean:194` | The Gram matrix: |
| `highestWeightRepPairingMatrixOver` | `weylGramOver` | abbrev | `Lib/General/Algebra/ZerosCostDegree.lean:218` | The integer Gram matrix `highestWeightRepPairingMatrix` of Weyl's lattice for the ranks n and column counts κ, with its entries mapped to the ring R. |
| `highestWeightRepPairingMatrix_isSymm` | `weylGram_isSymm` | lemma | `Lib/GLn/SchurModule/Gram.lean:159` | The integer Gram matrix of the kernel f(yᵀx) in the basis of minor products is symmetric. |
| `highestWeightRepPairingMatrix_mul_fockPairing` | `weylGram_mul_fockPairing` | lemma | `Lib/GLn/SchurModule/Gram.lean:167` | The integer Gram matrix times the matrix of Fock pairings ⟨b_i,b_j⟩ of the basis minor products equals the hook number times the identity matrix. |
| `highestWeightRepPairingMatrix_mul_schur` | `weylGram_mul_schur` | lemma | `Lib/GLn/SchurModule/Gram.lean:174` | Over a domain of characteristic zero, for square matrices g_τ, G·S_κ(g) = S_κ(gᵀ)ᵀ·G with G the Gram matrix: |
| `highestWeightRepPairingMatrix_posDef` | `weylGram_posDef` | lemma | `Lib/GLn/SchurModule/Gram.lean:182` | The integer Gram matrix, viewed as a complex matrix, is positive definite. |
| `highestWeightRep_cartanProduct` | `weylRep_cartanProduct` | lemma | `Lib/GLn/Dual/ClassSum.lean:72` |  |
| `highestWeightRep_coeff_eq_prod_weightMinors` | `weylRep_coeff_eq_prod_weightMinors` | lemma | `Lib/GLn/SchurModule/SchurOrthogonality.lean:76` | Let v be the evaluation vector of weight κ at the permutation matrices of orderings p_τ. |
| `highestWeightRep_entry_mem` | `weylRep_entry_mem` | lemma | `Lib/GLn/SchurModule/WeightRepBasic.lean:98` |  |
| `highestWeightRep_map` | `weylRep_map` | lemma | `Lib/GLn/SchurModule/WeightRepBasic.lean:95` |  |
| `map_nablaBasis_eq_mul_highestWeightRepEval` | `map_nablaBasis_eq_mul_weylEval` | lemma | `Lib/GLn/SchurModule/Hook.lean:65` | Let w be the permutation matrix of the row numbering e, φ a linear form, b_i a basis product. |
| `mem_uniformClosure_highestWeightRep_coeff` | `mem_uniformClosure_weylRep_coeff` | lemma | `Lib/GaloisRep/WeightCongruence/WeightCongruence.lean:80` | Let k ⊃ ℚ_l be algebraically closed and ultrametric, X compact, z: |
| `pairingMatrixForm_conjWeylRep` | `gramForm_conjWeylRep` | lemma | `Lib/GLn/SchurModule/WeightRepBasic.lean:112` | The Gram pairing on coordinate vectors of weight κ is invariant under the product of the compact groups U(n), acting in weight (κ, e). |
| `schur_mulVec_highestWeightRepEval` | `schur_mulVec_weylEval` | lemma | `Lib/GLn/SchurModule/Hook.lean:47` | If the sizes fit κ (`FitsRanks`), then ∏_τ det(y_τ)^{d_τ} · S_κ(z) ev_y = ev_{zy}, where ev is the evaluation vector, y_τ the first \|n_τ\| columns of block τ, and d_τ is g |
| `schur_mulVec_highestWeightRepEval_of_detExp_zero` | `schur_mulVec_weylEval_of_detExp_zero` | lemma | `Lib/GLn/SchurModule/Hook.lean:52` |  |
| `sqrt_highestWeightRepNormSq_classSum_le` | `sqrt_weylNormSq_classSum_le` | lemma | `Lib/Adelic/Hecke/ClassSumBounds.lean:19` |  |
| `sqrt_highestWeightRepNormSq_le_of_dual` | `sqrt_weylNormSq_le_of_dual` | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:75` | Duality for the Gram norm, σ an automorphism of ℂ: |
| `sqrt_highestWeightRepNormSq_sum_le` | `sqrt_weylNormSq_sum_le` | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:82` |  |
| `toPoly_highestWeightRepEval` | `toPoly_weylEval` | lemma | `Lib/GLn/SchurModule/Gram.lean:95` | The polynomial attached by the Gram matrix to the evaluation vector ev_y is the kernel x ↦ f(yᵀx), f the highest weight product of leading minors. |
| `trace_highestWeightRep` | `trace_weylRep` | lemma | `Lib/DiscreteSeries/Character/WeylTrace.lean:23` | Weyl's character formula: |

## Kummer chart (262)

| functional name | old name | kind | declared in | doc comment |
|---|---|---|---|---|
| `Lift.RootTowerChart` | `Lift.KummerChart` | class | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:149` | A Kummer chart: |
| `Lift.RootTowerChart.Coeffs` | `Lift.KummerChart.Coeffs` | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:174` | A coefficient ring for the Kummer chart k: |
| `Lift.RootTowerChart.Coeffs.O` | `Lift.KummerChart.Coeffs.O` | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:174` | A coefficient ring for the Kummer chart k: |
| `Lift.RootTowerChart.Coeffs.algebraZp` | `Lift.KummerChart.Coeffs.algebraZp` | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:174` | A coefficient ring for the Kummer chart k: |
| `Lift.RootTowerChart.Coeffs.commRing` | `Lift.KummerChart.Coeffs.commRing` | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:174` | A coefficient ring for the Kummer chart k: |
| `Lift.RootTowerChart.Coeffs.ζ` | `Lift.KummerChart.Coeffs.ζ` |  | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:175` |  |
| `Lift.RootTowerChart.IsUnramified` | `Lift.KummerChart.IsUnramified` | def | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:165` | The Kummer chart is unramified: |
| `Lift.RootTowerChart.JumpLattice` | `Lift.KummerChart.JumpLattice` | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:183` | A lattice Y, crystalline over Γ', with finite sets U_i of integers containing its jumps at every embedding γ of O with γ(ζ) = θ(ω(i)), for each letter i. |
| `Lift.RootTowerChart.JumpLattice.Ambient` | `Lift.KummerChart.JumpLattice.Ambient` | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:202` | The module W(C^♭)⊗L for the lattice underlying L. |
| `Lift.RootTowerChart.JumpLattice.Functional` | `Lift.KummerChart.JumpLattice.Functional` | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:213` | The type of A_inf-linear maps from W(C^♭) ⊗ L to B_dR. |
| `Lift.RootTowerChart.JumpLattice.Hom` | `Lift.KummerChart.JumpLattice.Hom` | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:259` | A Γ-equivariant O-linear map L → L' between lattices with the same element ζ. |
| `Lift.RootTowerChart.JumpLattice.Hom.comp_wittMap_mem_forms` | `Lift.KummerChart.JumpLattice.Hom.comp_wittMap_mem_forms` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:35` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.map_coordRetract` | `Lift.KummerChart.JumpLattice.Hom.map_coordRetract` | lemma | `New/Lift/ExponentLattices.lean:234` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.map_mem_kisinAinf` | `Lift.KummerChart.JumpLattice.Hom.map_mem_kisinAinf` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:38` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.map_mem_withExponents` | `Lift.KummerChart.JumpLattice.Hom.map_mem_withExponents` | lemma | `New/Lift/ExponentLattices.lean:139` | Let F: |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap` | `Lift.KummerChart.JumpLattice.Hom.wittMap` | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:263` | For an equivariant map F : |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap_letterProj` | `Lift.KummerChart.JumpLattice.Hom.wittMap_letterProj` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:54` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap_mem_frobKisinAinf` | `Lift.KummerChart.JumpLattice.Hom.wittMap_mem_frobKisinAinf` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:42` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap_mem_kisinLoc` | `Lift.KummerChart.JumpLattice.Hom.wittMap_mem_kisinLoc` | lemma | `New/Lift/ExponentLattices.lean:113` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap_mem_kisinLocAinf` | `Lift.KummerChart.JumpLattice.Hom.wittMap_mem_kisinLocAinf` | lemma | `New/Lift/ExponentLattices.lean:110` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap_smul` | `Lift.KummerChart.JumpLattice.Hom.wittMap_smul` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:29` |  |
| `Lift.RootTowerChart.JumpLattice.S_smul` | `Lift.KummerChart.JumpLattice.S_smul` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:52` |  |
| `Lift.RootTowerChart.JumpLattice.U` | `Lift.KummerChart.JumpLattice.U` |  | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:184` |  |
| `Lift.RootTowerChart.JumpLattice.ainfLattice` | `Lift.KummerChart.JumpLattice.ainfLattice` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:210` | The A_inf-submodule of W(C^♭) ⊗ L spanned by the elements 1 ⊗ y, y in L. |
| `Lift.RootTowerChart.JumpLattice.ainfLattice_eq_span_basis` | `Lift.KummerChart.JumpLattice.ainfLattice_eq_span_basis` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:98` |  |
| `Lift.RootTowerChart.JumpLattice.apply_eq_of_mem_fracSpan` | `Lift.KummerChart.JumpLattice.apply_eq_of_mem_fracSpan` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:101` |  |
| `Lift.RootTowerChart.JumpLattice.basisValues` | `Lift.KummerChart.JumpLattice.basisValues` | def | `Lib/PadicHodge/WachGamma/Letters.lean:95` | The B_dR-linear map sending μ: |
| `Lift.RootTowerChart.JumpLattice.coeff_mem_constantsModE` | `Lift.KummerChart.JumpLattice.coeff_mem_constantsModE` | lemma | `New/Lift/LongGap.lean:424` | Let l > 0, s = w(s) + E·t(s) on S, w(s) ∈ Λ. |
| `Lift.RootTowerChart.JumpLattice.comp_letterProj_mem_forms` | `Lift.KummerChart.JumpLattice.comp_letterProj_mem_forms` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:132` |  |
| `Lift.RootTowerChart.JumpLattice.conjForm` | `Lift.KummerChart.JumpLattice.conjForm` | def | `Lib/PadicHodge/WachGamma/Letters.lean:109` | The conjugate of an A_inf-linear map μ: |
| `Lift.RootTowerChart.JumpLattice.conjForm_apply` | `Lift.KummerChart.JumpLattice.conjForm_apply` | def | `Lib/PadicHodge/WachGamma/Letters.lean:109` | The conjugate of an A_inf-linear map μ: |
| `Lift.RootTowerChart.JumpLattice.conjForm_mem_forms` | `Lift.KummerChart.JumpLattice.conjForm_mem_forms` | lemma | `Lib/PadicHodge/WachGamma/GaloisOnFrames.lean:26` |  |
| `Lift.RootTowerChart.JumpLattice.constantsModE` | `Lift.KummerChart.JumpLattice.constantsModE` | def | `New/Lift/LongGap.lean:415` | The Z_p-module of x in `Lift.RootTowerChart.JumpLattice.locLetterPart` l i such that every gx − x, g in Γ', has at i the standard exponents of level l raised by A at E. |
| `Lift.RootTowerChart.JumpLattice.coordRetract` | `Lift.KummerChart.JumpLattice.coordRetract` | def | `New/Lift/ExponentLattices.lean:225` | A chosen S-linear map A_inf·𝒩 → 𝒩 sending a·x to λ₀(a)·x for a in A_inf and x in 𝒩, where λ₀: |
| `Lift.RootTowerChart.JumpLattice.coordRetract_mem_withExponents` | `Lift.KummerChart.JumpLattice.coordRetract_mem_withExponents` | lemma | `New/Lift/HodgeExpansion.lean:127` |  |
| `Lift.RootTowerChart.JumpLattice.coordRetract_of_mem_kisinLoc` | `Lift.KummerChart.JumpLattice.coordRetract_of_mem_kisinLoc` | lemma | `New/Lift/ExponentLattices.lean:231` |  |
| `Lift.RootTowerChart.JumpLattice.coordRetract_sum` | `Lift.KummerChart.JumpLattice.coordRetract_sum` | lemma | `New/Lift/ExponentLattices.lean:227` |  |
| `Lift.RootTowerChart.JumpLattice.cost_le_of_isUnramified` | `Lift.KummerChart.JumpLattice.cost_le_of_isUnramified` | lemma | `New/Lift/HodgeExpansion.lean:30` |  |
| `Lift.RootTowerChart.JumpLattice.crysForms` | `Lift.KummerChart.JumpLattice.crysForms` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:234` | The invariant functionals μ (`Lift.RootTowerChart.JumpLattice.forms`) whose restriction to 1 ⊗ L comes from a Z_p-linear map of L into the crystalline period ring B. |
| `Lift.RootTowerChart.JumpLattice.embJumps` | `Lift.KummerChart.JumpLattice.embJumps` |  | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:184` |  |
| `Lift.RootTowerChart.JumpLattice.embJumps_subset` | `Lift.KummerChart.JumpLattice.embJumps_subset` |  | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:188` |  |
| `Lift.RootTowerChart.JumpLattice.equivariant_iff_basisValues` | `Lift.KummerChart.JumpLattice.equivariant_iff_basisValues` | lemma | `Lib/PadicHodge/WachKisin/FrameTheorem.lean:31` |  |
| `Lift.RootTowerChart.JumpLattice.exists_comb_of_jumpMultiplicity_le` | `Lift.KummerChart.JumpLattice.exists_comb_of_jumpMultiplicity_le` | lemma | `New/Lift/LongGap.lean:361` | Unramified chart: |
| `Lift.RootTowerChart.JumpLattice.exists_coordRetract` | `Lift.KummerChart.JumpLattice.exists_coordRetract` | lemma | `New/Lift/ExponentLattices.lean:216` |  |
| `Lift.RootTowerChart.JumpLattice.exists_functional_extend` | `Lift.KummerChart.JumpLattice.exists_functional_extend` | lemma | `Lib/PadicHodge/WachKisin/FrameTheorem.lean:18` |  |
| `Lift.RootTowerChart.JumpLattice.exists_reaches_depth_succ` | `Lift.KummerChart.JumpLattice.exists_reaches_depth_succ` | lemma | `New/Lift/HodgeExpansion.lean:54` | For all a, n there are t_1, …, t_m in Γ' and υ in A_inf such that, for x in 𝒩 and forms μ, if μ(φ^{−a}x) is in K' modulo t^n, then μφ^{−a} of p^c x + υΣ(t_l − 1)x/(zτ) is |
| `Lift.RootTowerChart.JumpLattice.exists_span_formsOfType_mod_pred` | `Lift.KummerChart.JumpLattice.exists_span_formsOfType_mod_pred` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:152` | Let O be a domain and L potentially crystalline. |
| `Lift.RootTowerChart.JumpLattice.finrank_wittFq` | `Lift.KummerChart.JumpLattice.finrank_wittFq` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:86` |  |
| `Lift.RootTowerChart.JumpLattice.form_gal_smul` | `Lift.KummerChart.JumpLattice.form_gal_smul` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:112` |  |
| `Lift.RootTowerChart.JumpLattice.forms` | `Lift.KummerChart.JumpLattice.forms` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:217` | The set of A_inf-linear maps μ: |
| `Lift.RootTowerChart.JumpLattice.formsOfType` | `Lift.KummerChart.JumpLattice.formsOfType` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:283` | The A_inf-linear μ: |
| `Lift.RootTowerChart.JumpLattice.formsOfType_subset_pred_of_notMem` | `Lift.KummerChart.JumpLattice.formsOfType_subset_pred_of_notMem` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:180` | If n is not in the set U_i of allowed jumps, every invariant form with pole order at most n on the part of L at the letter i has pole order at most n − 1 there. |
| `Lift.RootTowerChart.JumpLattice.fracSpan` | `Lift.KummerChart.JumpLattice.fracSpan` | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:291` | The x in W(C^♭) ⊗ L that some non-zero element of A_inf multiplies into the A_inf-span of 1 ⊗ L. |
| `Lift.RootTowerChart.JumpLattice.frame_theorem` | `Lift.KummerChart.JumpLattice.frame_theorem` | lemma | `Lib/PadicHodge/WachKisin/FrameTheorem.lean:52` | Frame theorem, h the least bound of \|jumps\|: |
| `Lift.RootTowerChart.JumpLattice.frobEUnit_pow_smul` | `Lift.KummerChart.JumpLattice.frobEUnit_pow_smul` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:83` |  |
| `Lift.RootTowerChart.JumpLattice.frobEUnit_smul` | `Lift.KummerChart.JumpLattice.frobEUnit_smul` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:92` |  |
| `Lift.RootTowerChart.JumpLattice.frobEUnit_zpow_mem_withExponents` | `Lift.KummerChart.JumpLattice.frobEUnit_zpow_mem_withExponents` | lemma | `New/Lift/ExponentLattices.lean:155` | If x has exponents c at the letter i (`Lift.RootTowerChart.JumpLattice.withExponents`), then (φ^b E)^m·x, m an integer, has any exponents c' with c'(a,u) ≤ c(a,u) + m for |
| `Lift.RootTowerChart.JumpLattice.frobEUnit_zpow_smul_mem_kisinLoc` | `Lift.KummerChart.JumpLattice.frobEUnit_zpow_smul_mem_kisinLoc` | lemma | `New/Lift/ExponentLattices.lean:104` |  |
| `Lift.RootTowerChart.JumpLattice.frobE_smul_mem_kisinLocAinf_iff` | `Lift.KummerChart.JumpLattice.frobE_smul_mem_kisinLocAinf_iff` | lemma | `New/Lift/ExponentLattices.lean:101` |  |
| `Lift.RootTowerChart.JumpLattice.frobExponent` | `Lift.KummerChart.JumpLattice.frobExponent` | abbrev | `New/Lift/HodgeExpansion.lean:96` | The family of exponents c shifted by l levels: |
| `Lift.RootTowerChart.JumpLattice.frobGroup_smul_smul` | `Lift.KummerChart.JumpLattice.frobGroup_smul_smul` | lemma | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:219` |  |
| `Lift.RootTowerChart.JumpLattice.frobKisinAinf` | `Lift.KummerChart.JumpLattice.frobKisinAinf` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:248` | The A_inf-submodule φ^l(M) of W(C^♭) ⊗ L: |
| `Lift.RootTowerChart.JumpLattice.frobKisinAinf_zero` | `Lift.KummerChart.JumpLattice.frobKisinAinf_zero` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:82` |  |
| `Lift.RootTowerChart.JumpLattice.galMonoid_smul_localFieldOf` | `Lift.KummerChart.JumpLattice.galMonoid_smul_localFieldOf` | lemma | `New/Lift/HodgeExpansion.lean:48` |  |
| `Lift.RootTowerChart.JumpLattice.gal_smul_letterProj` | `Lift.KummerChart.JumpLattice.gal_smul_letterProj` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:61` |  |
| `Lift.RootTowerChart.JumpLattice.gal_smul_mem_kisinLocAinf` | `Lift.KummerChart.JumpLattice.gal_smul_mem_kisinLocAinf` | lemma | `New/Lift/ExponentLattices.lean:116` |  |
| `Lift.RootTowerChart.JumpLattice.gal_smul_mem_letterPart` | `Lift.KummerChart.JumpLattice.gal_smul_mem_letterPart` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:75` |  |
| `Lift.RootTowerChart.JumpLattice.improvedExponent` | `Lift.KummerChart.JumpLattice.improvedExponent` | abbrev | `New/Lift/HodgeExpansion.lean:35` | The exponents hi(a, u) where lo(a, u) > 0 and min(hi(a, u), 0) elsewhere; |
| `Lift.RootTowerChart.JumpLattice.inClass` | `Lift.KummerChart.JumpLattice.inClass` |  | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:186` |  |
| `Lift.RootTowerChart.JumpLattice.inr_smul` | `Lift.KummerChart.JumpLattice.inr_smul` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:106` |  |
| `Lift.RootTowerChart.JumpLattice.instIsTorsionFreeAinfAmbient` | `Lift.KummerChart.JumpLattice.instIsTorsionFreeAinfAmbient` | instance | `Lib/PadicHodge/WachKisin/FrameTheorem.lean:44` |  |
| `Lift.RootTowerChart.JumpLattice.instModulePadicIntSubmoduleElemSubtypeAinfMemSubalgebraWittFqFSAmbientKisinLoc_new` | `Lift.KummerChart.JumpLattice.instModulePadicIntSubmoduleElemSubtypeAinfMemSubalgebraWittFqFSAmbientKisinLoc_new` | instance | `New/Lift/HodgeExpansion.lean:19` |  |
| `Lift.RootTowerChart.JumpLattice.invariantsMod` | `Lift.KummerChart.JumpLattice.invariantsMod` | def | `New/Lift/HodgeExpansion.lean:27` | The Z_p-module of the x in W(C^♭) ⊗ L that are invariant modulo Q: |
| `Lift.RootTowerChart.JumpLattice.jumpBound` | `Lift.KummerChart.JumpLattice.jumpBound` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:295` | The least natural number a such that all Hodge–Tate jumps of L, as a Z_p-representation of Γ', lie in [−a, a]; |
| `Lift.RootTowerChart.JumpLattice.jumpMultiplicity` | `Lift.KummerChart.JumpLattice.jumpMultiplicity` | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:287` | The total multiplicity of the Hodge–Tate jump u of L over all embeddings γ of O in ℂ_p above the letter i, that is, with γ(ζ) = θ(ω(i)). |
| `Lift.RootTowerChart.JumpLattice.kisinAinf` | `Lift.KummerChart.JumpLattice.kisinAinf` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:229` | The A_inf-module of the x in A_inf[1/τ] ⊗ L with μ(φ^n x) in B_dR^+ for all n ≥ 1 and all μ in `Lift.RootTowerChart.JumpLattice.forms`. |
| `Lift.RootTowerChart.JumpLattice.kisinAinf_le_fracSpan` | `Lift.KummerChart.JumpLattice.kisinAinf_le_fracSpan` | lemma | `Lib/PadicHodge/WachKisin/FrameTheorem.lean:41` |  |
| `Lift.RootTowerChart.JumpLattice.kisinLoc` | `Lift.KummerChart.JumpLattice.kisinLoc` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:256` | The Kisin module N with all φ^a E inverted: |
| `Lift.RootTowerChart.JumpLattice.kisinLocAinf` | `Lift.KummerChart.JumpLattice.kisinLocAinf` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:252` | The module M = `Lift.RootTowerChart.JumpLattice.kisinAinf` with all φ^a E inverted: |
| `Lift.RootTowerChart.JumpLattice.kisinLocAinf_le_fracSpan` | `Lift.KummerChart.JumpLattice.kisinLocAinf_le_fracSpan` | lemma | `New/Lift/ExponentLattices.lean:163` |  |
| `Lift.RootTowerChart.JumpLattice.kisinModule` | `Lift.KummerChart.JumpLattice.kisinModule` | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:244` | The Kisin module of L: |
| `Lift.RootTowerChart.JumpLattice.letterOp` | `Lift.KummerChart.JumpLattice.letterOp` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:271` | The endomorphism ω(i)⁻¹ζ of W(C^♭) ⊗ L, with ζ acting through L and ω(i), the Teichmüller lift of the letter i, as a scalar. |
| `Lift.RootTowerChart.JumpLattice.letterOp_pow_mk` | `Lift.KummerChart.JumpLattice.letterOp_pow_mk` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:45` |  |
| `Lift.RootTowerChart.JumpLattice.letterPart` | `Lift.KummerChart.JumpLattice.letterPart` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:275` | The part of W(C^♭) ⊗ L at the letter i: |
| `Lift.RootTowerChart.JumpLattice.letterProj` | `Lift.KummerChart.JumpLattice.letterProj` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:279` | The endomorphism q⁻¹ Σ_{n<q} (ω(i)⁻¹ζ)^n of W(C^♭) ⊗ L, q = p^f − 1; |
| `Lift.RootTowerChart.JumpLattice.letterProj_mem_constantsModE` | `Lift.KummerChart.JumpLattice.letterProj_mem_constantsModE` | lemma | `New/Lift/LongGap.lean:447` | For l > 0, let x in φ^l M have form values in the field 𝒦₀ that are Γ'-invariant modulo t^A. |
| `Lift.RootTowerChart.JumpLattice.letterProj_mem_letterPart` | `Lift.KummerChart.JumpLattice.letterProj_mem_letterPart` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:68` |  |
| `Lift.RootTowerChart.JumpLattice.letterProj_mem_of_valueFieldPoints` | `Lift.KummerChart.JumpLattice.letterProj_mem_of_valueFieldPoints` | lemma | `New/Lift/HodgeExpansion.lean:181` |  |
| `Lift.RootTowerChart.JumpLattice.letterProj_mem_withExponents` | `Lift.KummerChart.JumpLattice.letterProj_mem_withExponents` | lemma | `New/Lift/HodgeExpansion.lean:176` |  |
| `Lift.RootTowerChart.JumpLattice.letterProj_mk_mem_ainfLattice` | `Lift.KummerChart.JumpLattice.letterProj_mk_mem_ainfLattice` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:129` |  |
| `Lift.RootTowerChart.JumpLattice.locKisinPart` | `Lift.KummerChart.JumpLattice.locKisinPart` | abbrev | `New/Lift/HodgeExpansion.lean:23` | For an A_inf-submodule Q of W(C^♭)⊗L, the Z_p-submodule of B = `Lift.RootTowerChart.JumpLattice.kisinLoc` of the elements that lie in Q. |
| `Lift.RootTowerChart.JumpLattice.locLetterPart` | `Lift.KummerChart.JumpLattice.locLetterPart` | abbrev | `New/Lift/ExponentLattices.lean:94` | The S-module of x in `Lift.RootTowerChart.JumpLattice.kisinLoc` at the letter i with the standard exponents of level l: |
| `Lift.RootTowerChart.JumpLattice.mem_hodgeFil_of_hodge_basis` | `Lift.KummerChart.JumpLattice.mem_hodgeFil_of_hodge_basis` | lemma | `New/Lift/HodgeExpansion.lean:102` | For x in Frac(A_inf) ⊗ L: |
| `Lift.RootTowerChart.JumpLattice.mem_letterPart_iff_letterProj` | `Lift.KummerChart.JumpLattice.mem_letterPart_iff_letterProj` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:72` |  |
| `Lift.RootTowerChart.JumpLattice.mem_letterPart_iff_mulZeta` | `Lift.KummerChart.JumpLattice.mem_letterPart_iff_mulZeta` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:49` |  |
| `Lift.RootTowerChart.JumpLattice.mem_withExponents_of_deep` | `Lift.KummerChart.JumpLattice.mem_withExponents_of_deep` | lemma | `New/Lift/HodgeExpansion.lean:41` | If x has exponents lo at the letter i (`Lift.RootTowerChart.JumpLattice.withExponents`) and gx − x has exponents hi for all g in Γ', then x has exponents hi(a, u) where l |
| `Lift.RootTowerChart.JumpLattice.mem_withExponents_of_le` | `Lift.KummerChart.JumpLattice.mem_withExponents_of_le` | lemma | `New/Lift/ExponentLattices.lean:127` |  |
| `Lift.RootTowerChart.JumpLattice.mem_withExponents_of_mem_hodgeFil` | `Lift.KummerChart.JumpLattice.mem_withExponents_of_mem_hodgeFil` | lemma | `New/Lift/ExponentLattices.lean:122` |  |
| `Lift.RootTowerChart.JumpLattice.mem_withExponents_of_smul` | `Lift.KummerChart.JumpLattice.mem_withExponents_of_smul` | lemma | `New/Lift/ExponentLattices.lean:147` | Saturation: |
| `Lift.RootTowerChart.JumpLattice.mem_withExponents_stdExponent_iff` | `Lift.KummerChart.JumpLattice.mem_withExponents_stdExponent_iff` | lemma | `New/Lift/HodgeExpansion.lean:148` | An element x of W(C^♭) ⊗ L lies in `kisinLocAinf` at the letter i with the standard exponents (0 at φ^a E for a < l, −u for a ≥ l) if and only if x lies in `frobKisinAinf |
| `Lift.RootTowerChart.JumpLattice.mk_one_mem_ainfLattice` | `Lift.KummerChart.JumpLattice.mk_one_mem_ainfLattice` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:127` |  |
| `Lift.RootTowerChart.JumpLattice.mulZeta` | `Lift.KummerChart.JumpLattice.mulZeta` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:267` | Scalar multiplication on L by the root of unity ζ of the coefficient ring O, as an equivariant map from L to itself. |
| `Lift.RootTowerChart.JumpLattice.phi_pow_mem_kisinLoc` | `Lift.KummerChart.JumpLattice.phi_pow_mem_kisinLoc` | lemma | `New/Lift/ExponentLattices.lean:190` |  |
| `Lift.RootTowerChart.JumpLattice.phi_pow_mem_withExponents` | `Lift.KummerChart.JumpLattice.phi_pow_mem_withExponents` | lemma | `New/Lift/HodgeExpansion.lean:134` |  |
| `Lift.RootTowerChart.JumpLattice.phi_pow_smul_letterTeich` | `Lift.KummerChart.JumpLattice.phi_pow_smul_letterTeich` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:64` |  |
| `Lift.RootTowerChart.JumpLattice.phi_pow_smul_mem_letterPart_iff` | `Lift.KummerChart.JumpLattice.phi_pow_smul_mem_letterPart_iff` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:79` |  |
| `Lift.RootTowerChart.JumpLattice.pow_smul_gal_sub_mem_span_of_dvd` | `Lift.KummerChart.JumpLattice.pow_smul_gal_sub_mem_span_of_dvd` | lemma | `Lib/PadicHodge/WachGamma/GaloisOnFrames.lean:14` |  |
| `Lift.RootTowerChart.JumpLattice.raiseExponent` | `Lift.KummerChart.JumpLattice.raiseExponent` | def | `New/Lift/LongGap.lean:354` | The system of exponents obtained from o by raising the single value o(a, u) by 1. |
| `Lift.RootTowerChart.JumpLattice.semilinearAct` | `Lift.KummerChart.JumpLattice.semilinearAct` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:224` | The action of an element m of ℤ × Γ on W(C^♭) ⊗ L, as a map semilinear for the action of m on A_inf. |
| `Lift.RootTowerChart.JumpLattice.semilinearAct_apply` | `Lift.KummerChart.JumpLattice.semilinearAct_apply` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:224` | The action of an element m of ℤ × Γ on W(C^♭) ⊗ L, as a map semilinear for the action of m on A_inf. |
| `Lift.RootTowerChart.JumpLattice.shiftedStd` | `Lift.KummerChart.JumpLattice.shiftedStd` | abbrev | `New/Lift/LongGap.lean:412` | The system of exponents obtained from the standard one of level l (0 for a < l, −u for a ≥ l) by adding o(u) at the point a = 0. |
| `Lift.RootTowerChart.JumpLattice.smul_letterProj` | `Lift.KummerChart.JumpLattice.smul_letterProj` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:57` |  |
| `Lift.RootTowerChart.JumpLattice.smul_mem_ainfLattice` | `Lift.KummerChart.JumpLattice.smul_mem_ainfLattice` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:117` |  |
| `Lift.RootTowerChart.JumpLattice.smul_mem_fracSpan` | `Lift.KummerChart.JumpLattice.smul_mem_fracSpan` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:120` |  |
| `Lift.RootTowerChart.JumpLattice.smul_mem_kisinAinf` | `Lift.KummerChart.JumpLattice.smul_mem_kisinAinf` | lemma | `Lib/PadicHodge/WachGamma/GaloisOnFrames.lean:31` | If g in Γ satisfies gΓ'g⁻¹ ⊂ Γ', then g maps the module `Lift.RootTowerChart.JumpLattice.kisinAinf` of L into itself. |
| `Lift.RootTowerChart.JumpLattice.smul_sub_mem_withExponents` | `Lift.KummerChart.JumpLattice.smul_sub_mem_withExponents` | lemma | `New/Lift/ExponentLattices.lean:170` |  |
| `Lift.RootTowerChart.JumpLattice.smul_sub_mem_zTauUnit_smul_of_deep` | `Lift.KummerChart.JumpLattice.smul_sub_mem_zTauUnit_smul_of_deep` | lemma | `New/Lift/ExponentLattices.lean:256` | If x lies in 𝒩, g in Γ', and gx − x has exponents c at the letter i, then (gx − x)/(zτ) also has exponents c at i. |
| `Lift.RootTowerChart.JumpLattice.smul_sub_mem_zTau_kisinLocAinf` | `Lift.KummerChart.JumpLattice.smul_sub_mem_zTau_kisinLocAinf` | lemma | `New/Lift/ExponentLattices.lean:176` | For x in 𝒩 and g in Γ', gx − x is divisible by zτ in A_inf·𝒩, i.e. |
| `Lift.RootTowerChart.JumpLattice.span_kisinLoc` | `Lift.KummerChart.JumpLattice.span_kisinLoc` | lemma | `New/Lift/ExponentLattices.lean:197` |  |
| `Lift.RootTowerChart.JumpLattice.sum_letterProj` | `Lift.KummerChart.JumpLattice.sum_letterProj` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:139` |  |
| `Lift.RootTowerChart.JumpLattice.tau_pow_smul_mem_ainfLattice_of_chi` | `Lift.KummerChart.JumpLattice.tau_pow_smul_mem_ainfLattice_of_chi` | lemma | `New/Lift/CokernelKillers.lean:43` |  |
| `Lift.RootTowerChart.JumpLattice.toGalLattice` | `Lift.KummerChart.JumpLattice.toGalLattice` | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:183` | A lattice Y, crystalline over Γ', with finite sets U_i of integers containing its jumps at every embedding γ of O with γ(ζ) = θ(ω(i)), for each letter i. |
| `Lift.RootTowerChart.JumpLattice.valueAt` | `Lift.KummerChart.JumpLattice.valueAt` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:300` | For an A_inf-linear μ: |
| `Lift.RootTowerChart.JumpLattice.valueAt_comp_wittMap` | `Lift.KummerChart.JumpLattice.valueAt_comp_wittMap` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:136` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_coordRetract_sub_mem_hodgeFil` | `Lift.KummerChart.JumpLattice.valueAt_coordRetract_sub_mem_hodgeFil` | lemma | `New/Lift/HodgeExpansion.lean:120` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_frobEUnit_zpow_smul` | `Lift.KummerChart.JumpLattice.valueAt_frobEUnit_zpow_smul` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:123` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_mem_hodgeFil_of_mem_ainfLattice` | `Lift.KummerChart.JumpLattice.valueAt_mem_hodgeFil_of_mem_ainfLattice` | lemma | `New/Lift/ExponentLattices.lean:130` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_mem_of_hodgeFil_le` | `Lift.KummerChart.JumpLattice.valueAt_mem_of_hodgeFil_le` | lemma | `New/Lift/ExponentLattices.lean:243` | If x has exponents c at i and μ is a form of type u at the letter a steps before i, then μ(φ^{−a}x) lies in every B_dR^+-submodule W containing t^{c_a(v)}B_dR^+ for all a |
| `Lift.RootTowerChart.JumpLattice.valueAt_mem_valueField` | `Lift.KummerChart.JumpLattice.valueAt_mem_valueField` | lemma | `New/Lift/ExponentLattices.lean:203` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_smul_sub` | `Lift.KummerChart.JumpLattice.valueAt_smul_sub` | lemma | `New/Lift/ExponentLattices.lean:166` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_zero` | `Lift.KummerChart.JumpLattice.valueAt_zero` | lemma | `New/Lift/ExponentLattices.lean:99` |  |
| `Lift.RootTowerChart.JumpLattice.valueFieldPoints` | `Lift.KummerChart.JumpLattice.valueFieldPoints` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:238` | For an A_inf-submodule Q of W(C^♭) ⊗ L, the S-submodule of x in Q with μ(x) in the field 𝒦₀ (`Lift.RootTowerChart.valueField` 0) for every Γ'-equivariant form μ. |
| `Lift.RootTowerChart.JumpLattice.withExponents` | `Lift.KummerChart.JumpLattice.withExponents` | def | `New/Lift/ExponentLattices.lean:88` | The x in `kisinLocAinf` (A_inf·𝒩, 𝒩 = `kisinLoc`) at the letter i with exponents c: |
| `Lift.RootTowerChart.JumpLattice.wittMap` | `Lift.KummerChart.JumpLattice.wittMap` | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:206` | For an O-linear map F between the lattices underlying L and L', the W(C^♭)-linear map 1 ⊗ F from W(C^♭) ⊗ L to W(C^♭) ⊗ L'. |
| `Lift.RootTowerChart.JumpLattice.wittMap_mem_ainfLattice` | `Lift.KummerChart.JumpLattice.wittMap_mem_ainfLattice` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:32` |  |
| `Lift.RootTowerChart.JumpLattice.wittPairing` | `Lift.KummerChart.JumpLattice.wittPairing` | abbrev | `New/Lift/HodgeExpansion.lean:82` | For an O-bilinear map b: |
| `Lift.RootTowerChart.JumpLattice.wittPairing_letterProj_left` | `Lift.KummerChart.JumpLattice.wittPairing_letterProj_left` | lemma | `New/Lift/HodgeExpansion.lean:87` |  |
| `Lift.RootTowerChart.JumpLattice.wittPairing_mem_saturateBy` | `Lift.KummerChart.JumpLattice.wittPairing_mem_saturateBy` | lemma | `New/Lift/HodgeExpansion.lean:90` |  |
| `Lift.RootTowerChart.JumpLattice.wittPairing_mem_withExponents` | `Lift.KummerChart.JumpLattice.wittPairing_mem_withExponents` | lemma | `New/Lift/HodgeExpansion.lean:188` | Exponents add: |
| `Lift.RootTowerChart.JumpLattice.zTauUnit_smul` | `Lift.KummerChart.JumpLattice.zTauUnit_smul` | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:90` |  |
| `Lift.RootTowerChart.Letter` | `Lift.KummerChart.Letter` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:155` | The letters of a Kummer chart: |
| `Lift.RootTowerChart.Letter.stepBack` | `Lift.KummerChart.Letter.stepBack` | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:194` | The letter a steps before i: |
| `Lift.RootTowerChart.LetterRoot` | `Lift.KummerChart.LetterRoot` | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:170` | The elements ζ of O with ζ^q = 1, where q = p^f − 1 is the number of letters of the chart. |
| `Lift.RootTowerChart.PairingSide` | `Lift.KummerChart.PairingSide` | structure | `New/Lift/CupProductBound.lean:17` | One side of a pairing: |
| `Lift.RootTowerChart.PairingSide.C` | `Lift.KummerChart.PairingSide.C` |  | `New/Lift/CupProductBound.lean:18` |  |
| `Lift.RootTowerChart.PairingSide.HasDeepPoint` | `Lift.KummerChart.PairingSide.HasDeepPoint` | def | `New/Lift/LongGap.lean:70` | Condition on S at letter i: |
| `Lift.RootTowerChart.PairingSide.KillsCokernel` | `Lift.KummerChart.PairingSide.KillsCokernel` | def | `New/Lift/CokernelKillers.lean:64` | p^κE^s kills the cokernel at the letter i: |
| `Lift.RootTowerChart.PairingSide.Reaches` | `Lift.KummerChart.PairingSide.Reaches` | def | `New/Lift/LongGap.lean:56` | The additive endomorphism A of 𝒩 has cost e: |
| `Lift.RootTowerChart.PairingSide.Reaches.mem_of_stable` | `Lift.KummerChart.PairingSide.Reaches.mem_of_stable` | lemma | `New/Lift/LongGap.lean:117` |  |
| `Lift.RootTowerChart.PairingSide.SidePairing` | `Lift.KummerChart.PairingSide.SidePairing` | abbrev | `New/Lift/LongGap.lean:60` | The type of pairings (`Lift.Pairing`) between the lattices Y and Y' of the sides S and S'. |
| `Lift.RootTowerChart.PairingSide.SidePairing.isSafe_of_exponents` | `Lift.KummerChart.PairingSide.SidePairing.isSafe_of_exponents` | lemma | `New/Lift/LongGap.lean:239` | For paired sides let w, y lie over 0 with exponents o, o' at i, and let the third side have at σ^{−l}i a point over p^κ with antitone exponents o₂. |
| `Lift.RootTowerChart.PairingSide.SidePairing.isSafe_smul_sub` | `Lift.KummerChart.PairingSide.SidePairing.isSafe_smul_sub` | lemma | `New/Lift/LongGap.lean:260` | Under the hypotheses of `Lift.RootTowerChart.PairingSide.SidePairing.isSafe_of_exponents` on the point of the third side, on y and on o, o': |
| `Lift.RootTowerChart.PairingSide.SidePairing.scaledCupBounds_of_cut_windows` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_of_cut_windows` | lemma | `New/Lift/SparseThickLetters.lean:199` |  |
| `Lift.RootTowerChart.PairingSide.SidePairing.scaledCupBounds_of_killsCokernel` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_of_killsCokernel` | lemma | `New/Lift/LongGap.lean:326` | Paired sides, jump sets in opposite windows, p^κE^a kills for the three extensions, no non-zero multiple of p within 6(a+η+W) of 0, ±b_i. |
| `Lift.RootTowerChart.PairingSide.SidePairing.scaledCupBounds_of_points_at_cuts` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_of_points_at_cuts` | lemma | `New/Lift/LongGap.lean:268` | The walk. |
| `Lift.RootTowerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick` | lemma | `New/Lift/SparseThickLetters.lean:253` | Sparse thick letters. |
| `Lift.RootTowerChart.PairingSide.SidePairing.scaledCupBounds_two_sizes` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_two_sizes` | lemma | `New/Lift/SparseThickLetters.lean:273` |  |
| `Lift.RootTowerChart.PairingSide.constantAt` | `Lift.KummerChart.PairingSide.constantAt` | def | `New/Lift/CokernelKillers.lean:54` | For c in C and a letter i, the image of 1⊗c in W(C^♭)⊗C under the projector to the letter i. |
| `Lift.RootTowerChart.PairingSide.constantAt_mem_locLetterPart` | `Lift.KummerChart.PairingSide.constantAt_mem_locLetterPart` | lemma | `New/Lift/CokernelKillers.lean:97` |  |
| `Lift.RootTowerChart.PairingSide.deepConstants` | `Lift.KummerChart.PairingSide.deepConstants` | def | `New/Lift/FewLowJumps.lean:20` | The images in W(C^♭) ⊗ C of the x in `Lift.RootTowerChart.PairingSide.deepElements` i c that lie at the letter i with exponents t − u at E and −u at φ^a E, a ≥ 1. |
| `Lift.RootTowerChart.PairingSide.deepElements` | `Lift.KummerChart.PairingSide.deepElements` | def | `New/Lift/LongGap.lean:46` | The Z_p-module of x in 𝒩 (`Lift.RootTowerChart.JumpLattice.kisinLoc`) of the extension that lie over a constant at i and are deep for o: |
| `Lift.RootTowerChart.PairingSide.exists_extend_form` | `Lift.KummerChart.PairingSide.exists_extend_form` | lemma | `New/Lift/LongGap.lean:100` | An invariant functional μ on Y with μ(1 ⊗ Y) in a B_dR^+-submodule W of B_dR extends to an invariant functional on the extension of C by Y that maps the A_inf-span of the |
| `Lift.RootTowerChart.PairingSide.exists_inclKer_eq_of_projTriv_eq_zero` | `Lift.KummerChart.PairingSide.exists_inclKer_eq_of_projTriv_eq_zero` | lemma | `New/Lift/LongGap.lean:127` | Strictness: |
| `Lift.RootTowerChart.PairingSide.exists_lift_of_mem_liftIdeal` | `Lift.KummerChart.PairingSide.exists_lift_of_mem_liftIdeal` | lemma | `New/Lift/CokernelKillers.lean:116` | If f in S lies in the ideal `Lift.RootTowerChart.PairingSide.liftIdeal` (modulus r, level l, letter i), there is t in S such that (f − rt)y lifts to φ^{l*}N of the extens |
| `Lift.RootTowerChart.PairingSide.exists_reaches_deep` | `Lift.KummerChart.PairingSide.exists_reaches_deep` | lemma | `New/Lift/LongGap.lean:160` | For a finite set I of steps (a, n) there is an additive map A on 𝒩, of cost the sum of v_p(n) + d + 3a (`cost`, d = `differentExp`) over I, raising depth c to depth c' wh |
| `Lift.RootTowerChart.PairingSide.exists_relLength_deepConstants_le` | `Lift.KummerChart.PairingSide.exists_relLength_deepConstants_le` | lemma | `New/Lift/FewLowJumps.lean:101` | Unramified chart, p ≥ 5, jumps in the windows, p away from 0 and ±b_i: |
| `Lift.RootTowerChart.PairingSide.exists_scaledCupBounds_few_low_jumps` | `Lift.KummerChart.PairingSide.exists_scaledCupBounds_few_low_jumps` | lemma | `New/Lift/FewLowJumps.lean:148` | Few low jumps (unramified chart, p ≥ 5, window and gap hypotheses; |
| `Lift.RootTowerChart.PairingSide.exists_z_pow_mem_liftIdeal` | `Lift.KummerChart.PairingSide.exists_z_pow_mem_liftIdeal` | lemma | `New/Lift/CokernelKillers.lean:174` | If all allowed jumps are ≤ n, then for each κ some power z^a with (p − 1)a ≤ e(n + κ) lies, at every letter, in the level-zero ideal `Lift.RootTowerChart.PairingSide.lift |
| `Lift.RootTowerChart.PairingSide.extLattice` | `Lift.KummerChart.PairingSide.extLattice` | abbrev | `New/Lift/CupProductBound.lean:24` | For a side S, the lattice datum formed by the extension of the trivial lattice C by Y given by the cocycles of S, with ζ and the jump sets of S. |
| `Lift.RootTowerChart.PairingSide.inclKer` | `Lift.KummerChart.PairingSide.inclKer` | abbrev | `New/Lift/LongGap.lean:38` | The inclusion of Y into the extension of C by Y, as an equivariant map of lattice data. |
| `Lift.RootTowerChart.PairingSide.isSafe_sum` | `Lift.KummerChart.PairingSide.isSafe_sum` | lemma | `New/Lift/LongGap.lean:86` |  |
| `Lift.RootTowerChart.PairingSide.kerLattice` | `Lift.KummerChart.PairingSide.kerLattice` | structure | `New/Lift/CupProductBound.lean:17` | One side of a pairing: |
| `Lift.RootTowerChart.PairingSide.kerWithExponents` | `Lift.KummerChart.PairingSide.kerWithExponents` | def | `New/Lift/LongGap.lean:50` | The A_inf-submodule of elements of W(C^♭) ⊗ Ỹ, Ỹ the extension of S, with exponents o at the letter i (`Lift.RootTowerChart.JumpLattice.withExponents`) that map to 0 in W |
| `Lift.RootTowerChart.PairingSide.kerWithExponents_le_deepElements` | `Lift.KummerChart.PairingSide.kerWithExponents_le_deepElements` | lemma | `New/Lift/LongGap.lean:121` |  |
| `Lift.RootTowerChart.PairingSide.killsCokernel_at_cut` | `Lift.KummerChart.PairingSide.killsCokernel_at_cut` | lemma | `New/Lift/SparseThickLetters.lean:178` | Let the jump sets of S be bounded by β_i + W ≤ 2b − s_i. |
| `Lift.RootTowerChart.PairingSide.killsCokernel_of_isUnramified` | `Lift.KummerChart.PairingSide.killsCokernel_of_isUnramified` | lemma | `New/Lift/CokernelKillers.lean:188` | Unramified chart, p ≥ 5: |
| `Lift.RootTowerChart.PairingSide.liftIdeal` | `Lift.KummerChart.PairingSide.liftIdeal` | def | `New/Lift/CokernelKillers.lean:58` | The ideal of A_inf generated by r and the a that multiply the letter-i part of A_inf ⊗ C into the image of the extension's module of standard exponents of level l. |
| `Lift.RootTowerChart.PairingSide.liftIdeal_le_of_p_pow_mem` | `Lift.KummerChart.PairingSide.liftIdeal_le_of_p_pow_mem` | lemma | `New/Lift/CokernelKillers.lean:91` | Nakayama step: |
| `Lift.RootTowerChart.PairingSide.mem_liftIdeal_iff` | `Lift.KummerChart.PairingSide.mem_liftIdeal_iff` | lemma | `New/Lift/CokernelKillers.lean:69` | s lies in `Lift.RootTowerChart.PairingSide.liftIdeal` iff for some t in A_inf and every c in C, (s − rt) times the letter-i part of 1⊗c lifts to an element of the extensi |
| `Lift.RootTowerChart.PairingSide.mem_liftIdeal_of_derivation` | `Lift.KummerChart.PairingSide.mem_liftIdeal_of_derivation` | lemma | `New/Lift/CokernelKillers.lean:128` | If f in S lies in the level-one ideal `Lift.RootTowerChart.PairingSide.liftIdeal` at the letter i and zτE(s + βf) = α(gf − f) with g in Γ' and s, α, β in A_inf, then s li |
| `Lift.RootTowerChart.PairingSide.mem_liftIdeal_of_mul_E_pow` | `Lift.KummerChart.PairingSide.mem_liftIdeal_of_mul_E_pow` | lemma | `New/Lift/CokernelKillers.lean:158` | If p^c z^a E^n lies in the level-one ideal `Lift.RootTowerChart.PairingSide.liftIdeal` at the letter i, then so does p^b z^κ whenever b ≥ c + dn + v_p(n!) and κ ≥ a + n,  |
| `Lift.RootTowerChart.PairingSide.mem_liftIdeal_zero_of_mem_one` | `Lift.KummerChart.PairingSide.mem_liftIdeal_zero_of_mem_one` | lemma | `New/Lift/CokernelKillers.lean:145` | For the ideals J_l = `Lift.RootTowerChart.PairingSide.liftIdeal` with one modulus r: |
| `Lift.RootTowerChart.PairingSide.mul_E_pow_mem_liftIdeal_one` | `Lift.KummerChart.PairingSide.mul_E_pow_mem_liftIdeal_one` | lemma | `New/Lift/CokernelKillers.lean:83` |  |
| `Lift.RootTowerChart.PairingSide.p_pow_mem_liftIdeal_self` | `Lift.KummerChart.PairingSide.p_pow_mem_liftIdeal_self` | lemma | `New/Lift/CokernelKillers.lean:74` |  |
| `Lift.RootTowerChart.PairingSide.p_pow_mul_z_pow_mem_liftIdeal_iff` | `Lift.KummerChart.PairingSide.p_pow_mul_z_pow_mem_liftIdeal_iff` | lemma | `New/Lift/CokernelKillers.lean:109` |  |
| `Lift.RootTowerChart.PairingSide.phi_pow_mem_liftIdeal_iff` | `Lift.KummerChart.PairingSide.phi_pow_mem_liftIdeal_iff` | lemma | `New/Lift/CokernelKillers.lean:102` |  |
| `Lift.RootTowerChart.PairingSide.phi_pow_smul_constantAt` | `Lift.KummerChart.PairingSide.phi_pow_smul_constantAt` | lemma | `New/Lift/CokernelKillers.lean:80` |  |
| `Lift.RootTowerChart.PairingSide.phi_pow_smul_mem_pointsOver` | `Lift.KummerChart.PairingSide.phi_pow_smul_mem_pointsOver` | lemma | `New/Lift/LongGap.lean:213` |  |
| `Lift.RootTowerChart.PairingSide.pointsOver` | `Lift.KummerChart.PairingSide.pointsOver` | def | `New/Lift/LongGap.lean:64` | x lies in `Lift.RootTowerChart.JumpLattice.kisinLoc` of the extension, maps to p^e times the letter-i part of 1⊗c, has exponents o, and all gx − x (g ∈ Γ') have exponents |
| `Lift.RootTowerChart.PairingSide.pointsOver_nonempty_of_costs` | `Lift.KummerChart.PairingSide.pointsOver_nonempty_of_costs` | lemma | `New/Lift/LongGap.lean:192` | A point over p^e c with exponents o₁ and depth o gives a point over p^{e'} c of depth o' with exponents `Lift.RootTowerChart.JumpLattice.improvedExponent`, if I contains  |
| `Lift.RootTowerChart.PairingSide.pointsOver_nonempty_of_killsCokernel` | `Lift.KummerChart.PairingSide.pointsOver_nonempty_of_killsCokernel` | lemma | `New/Lift/LongGap.lean:148` | If p^κ E^s kills the cokernel at the letter i (`Lift.RootTowerChart.PairingSide.KillsCokernel`), then for each c in C there is a point over p^κ c whose exponents and dept |
| `Lift.RootTowerChart.PairingSide.pointsOver_nonempty_of_long_gap` | `Lift.KummerChart.PairingSide.pointsOver_nonempty_of_long_gap` | lemma | `New/Lift/LongGap.lean:456` | Long gap, unramified chart, l > 0: |
| `Lift.RootTowerChart.PairingSide.pointsOver_nonempty_of_noMultipleNear` | `Lift.KummerChart.PairingSide.pointsOver_nonempty_of_noMultipleNear` | lemma | `New/Lift/LongGap.lean:312` | If p divides no nonzero integer within n of 0, ±b, and all steps from depth o to hi occur at E in this range, a point over p^κ c with exponents lo gives one over p^{κ+(8n |
| `Lift.RootTowerChart.PairingSide.projTriv` | `Lift.KummerChart.PairingSide.projTriv` | abbrev | `New/Lift/CupProductBound.lean:36` | The projection from the extension of C by Y onto the trivial lattice C, as an equivariant map of lattice data. |
| `Lift.RootTowerChart.PairingSide.projTrivLoc` | `Lift.KummerChart.PairingSide.projTrivLoc` | abbrev | `New/Lift/LongGap.lean:41` | The Z_p-linear map from `Lift.RootTowerChart.JumpLattice.kisinLoc` of the extension of C by Y to W(C^♭) ⊗ C induced by the projection onto C. |
| `Lift.RootTowerChart.PairingSide.relLength_deepConstants_le` | `Lift.KummerChart.PairingSide.relLength_deepConstants_le` | lemma | `New/Lift/FewLowJumps.lean:35` | Unramified chart: |
| `Lift.RootTowerChart.PairingSide.smul_sub_mem_kerWithExponents` | `Lift.KummerChart.PairingSide.smul_sub_mem_kerWithExponents` | lemma | `New/Lift/LongGap.lean:203` |  |
| `Lift.RootTowerChart.PairingSide.stepBack_zero` | `Lift.KummerChart.PairingSide.stepBack_zero` | lemma | `New/Lift/LongGap.lean:35` |  |
| `Lift.RootTowerChart.PairingSide.sub_mem_kerWithExponents_of_pointsOver` | `Lift.KummerChart.PairingSide.sub_mem_kerWithExponents_of_pointsOver` | lemma | `New/Lift/LongGap.lean:208` |  |
| `Lift.RootTowerChart.PairingSide.tensorLattice` | `Lift.KummerChart.PairingSide.tensorLattice` | abbrev | `New/Lift/CupProductBound.lean:45` | For two sides S, S', the lattice datum Y ⊗_O Y' with the element ζ and, at each letter i, the sumset U(i) + U'(i) of their integer sets. |
| `Lift.RootTowerChart.PairingSide.trivLattice` | `Lift.KummerChart.PairingSide.trivLattice` | abbrev | `New/Lift/CupProductBound.lean:31` | For a side S, the lattice datum formed by C with trivial action of Γ, with ζ and jump set {0} at every letter. |
| `Lift.RootTowerChart.PairingSide.wittFst` | `Lift.KummerChart.PairingSide.wittFst` | abbrev | `New/Lift/CupProductBound.lean:41` | For a side S with extension Ỹ = Y ⊕ C, the W(C^♭)-linear map W(C^♭) ⊗ Ỹ → W(C^♭) ⊗ Y induced by the projection to the first summand. |
| `Lift.RootTowerChart.PairingSide.wittFst_inclKer` | `Lift.KummerChart.PairingSide.wittFst_inclKer` | lemma | `New/Lift/LongGap.lean:83` |  |
| `Lift.RootTowerChart.PairingSide.wittPairing_constantAt_and_thirdPairing` | `Lift.KummerChart.PairingSide.wittPairing_constantAt_and_thirdPairing` | lemma | `New/Lift/LongGap.lean:224` |  |
| `Lift.RootTowerChart.PairingSide.zero_mem` | `Lift.KummerChart.PairingSide.zero_mem` |  | `New/Lift/CupProductBound.lean:18` |  |
| `Lift.RootTowerChart.PairingSide.α` | `Lift.KummerChart.PairingSide.α` |  | `New/Lift/CupProductBound.lean:18` |  |
| `Lift.RootTowerChart.chart` | `Lift.KummerChart.chart` | class | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:149` | A Kummer chart: |
| `Lift.RootTowerChart.chart_isChartOf` | `Lift.KummerChart.chart_isChartOf` | lemma | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:167` |  |
| `Lift.RootTowerChart.coord₀_one` | `Lift.KummerChart.coord₀_one` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:73` |  |
| `Lift.RootTowerChart.cost` | `Lift.KummerChart.cost` | def | `New/Lift/ExponentLattices.lean:24` | The cost of the step n at p_a = φ^a(E): |
| `Lift.RootTowerChart.differentExp` | `Lift.KummerChart.differentExp` | def | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:162` | The number d = 0 if the index e of the chart is 1, and d = v_p(e) + 1 otherwise. |
| `Lift.RootTowerChart.exists_depth_step` | `Lift.KummerChart.exists_depth_step` | lemma | `New/Lift/ExponentLattices.lean:32` | For n ≠ 0 there are g in Γ', a unit ω and υ, X in A_inf with g p_a = ω p_a, p_a ∣ gs − s for all s in S, zτX = ω^n − 1, and υX ≡ p^{cost(a,n)} modulo p_a = φ^a E. |
| `Lift.RootTowerChart.exists_depth_step_zero` | `Lift.KummerChart.exists_depth_step_zero` | lemma | `New/Lift/ExponentLattices.lean:68` | There are p^{d+3a} elements t_l of Γ', d = `Lift.RootTowerChart.differentExp`, such that φ^a(E) divides g(∑ t_l s) − ∑ t_l s in A_inf for all g in Γ' and s in S. |
| `Lift.RootTowerChart.exists_derivative_dvd_p_pow` | `Lift.KummerChart.exists_derivative_dvd_p_pow` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:129` | For a Kummer chart there is a polynomial P over Λ with E dividing P(z) in S and θ(P'(z)) dividing p^d in the integers of C_p, where d = 0 if e = 1 and d = v_p(e) + 1 othe |
| `Lift.RootTowerChart.exists_smul_z` | `Lift.KummerChart.exists_smul_z` |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:154` |  |
| `Lift.RootTowerChart.few_low_jumps` | `Lift.KummerChart.few_low_jumps` | lemma | `New/Lift/ExponentTheorems.lean:66` | Unramified chart, p ≥ 5, L crystalline, U and U' in opposite windows, size and gap conditions. |
| `Lift.RootTowerChart.fixes` | `Lift.KummerChart.fixes` |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:150` |  |
| `Lift.RootTowerChart.frobEUnit` | `Lift.KummerChart.frobEUnit` | def | `Lib/PadicHodge/WachKisin/KummerChart.lean:114` | The image in W(C^♭) of the element φ^a(E) of A_inf attached to the Kummer chart, as a unit; |
| `Lift.RootTowerChart.frobE_dvd_phi_pow_tau` | `Lift.KummerChart.frobE_dvd_phi_pow_tau` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:153` |  |
| `Lift.RootTowerChart.frobE_eq` | `Lift.KummerChart.frobE_eq` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:107` |  |
| `Lift.RootTowerChart.frobE_ne_zero` | `Lift.KummerChart.frobE_ne_zero` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:125` |  |
| `Lift.RootTowerChart.frobE_zpow_mem_hodgeFil` | `Lift.KummerChart.frobE_zpow_mem_hodgeFil` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:57` | For every a ≥ 0 and every integer m, the m-th power of the image of φ^a(E) under φ^{−a} followed by A_inf → B_dR lies in t^m B_dR^+. |
| `Lift.RootTowerChart.galMonoid` | `Lift.KummerChart.galMonoid` | def | `Lib/PadicHodge/WachKisin/KummerChart.lean:102` | The submonoid of ℤ × Γ consisting of the elements (0, g) with g in the subgroup Γ' of the Kummer chart. |
| `Lift.RootTowerChart.galMonoid_smul_mem_hodgeFil` | `Lift.KummerChart.galMonoid_smul_mem_hodgeFil` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:41` |  |
| `Lift.RootTowerChart.index_coprime` | `Lift.KummerChart.index_coprime` |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:150` |  |
| `Lift.RootTowerChart.instCoeSortCoeffsType` | `Lift.KummerChart.instCoeSortCoeffsType` | instance | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:179` |  |
| `Lift.RootTowerChart.instFintypeLetter` | `Lift.KummerChart.instFintypeLetter` | instance | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:157` |  |
| `Lift.RootTowerChart.instInvertiblePadicIntCastCardLetter` | `Lift.KummerChart.instInvertiblePadicIntCastCardLetter` | instance | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:159` |  |
| `Lift.RootTowerChart.instMulSemiringActionSubtypeFrobGroupMemSubmonoidGalMonoidBdR` | `Lift.KummerChart.instMulSemiringActionSubtypeFrobGroupMemSubmonoidGalMonoidBdR` | instance | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:33` |  |
| `Lift.RootTowerChart.instOverGpSubtypeGMemSubgroupΓ'` | `Lift.KummerChart.instOverGpSubtypeGMemSubgroupΓ'` | instance | `Lib/PadicHodge/WachKisin/KummerChart.lean:146` | `Γ'` is a group over `G_p`. |
| `Lift.RootTowerChart.instSMulDistribClassSubtypeFrobGroupMemSubmonoidGalMonoidAinfBdR` | `Lift.KummerChart.instSMulDistribClassSubtypeFrobGroupMemSubmonoidGalMonoidAinfBdR` | instance | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:36` |  |
| `Lift.RootTowerChart.isChartOf` | `Lift.KummerChart.isChartOf` |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:152` |  |
| `Lift.RootTowerChart.letterFrob` | `Lift.KummerChart.letterFrob` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:163` | The permutation i ↦ i^p of the letters, the units of the field with p^f elements. |
| `Lift.RootTowerChart.letterJumps` | `Lift.KummerChart.letterJumps` | def | `New/Lift/ExponentTheorems.lean:42` | For a letter i, the union of {0} and the finite sets U(g) over the Z_p-algebra maps g: |
| `Lift.RootTowerChart.letterTeich` | `Lift.KummerChart.letterTeich` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:167` | The multiplicative map sending a letter to its Teichmüller lift in the Witt vectors of the field with p^f elements, viewed in the ring S of the chart. |
| `Lift.RootTowerChart.mem_cupOrthogonal_of_scaledCupBounds` | `Lift.KummerChart.mem_cupOrthogonal_of_scaledCupBounds` | lemma | `New/Lift/ExponentTheorems.lean:53` |  |
| `Lift.RootTowerChart.mem_valueField_of_fixed` | `Lift.KummerChart.mem_valueField_of_fixed` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:69` | An element x of B_dR fixed by all of Γ' lies in B_dR^+ and in the field 𝒦₀ (`Lift.RootTowerChart.valueField`). |
| `Lift.RootTowerChart.mul_mem_hodgeFil_iff_of_not_frobE_dvd` | `Lift.KummerChart.mul_mem_hodgeFil_iff_of_not_frobE_dvd` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:50` | If r in A_inf is not divisible by φ^a(E), then for integers m, n and x in B_dR, φ^{−a}(r)^m·x lies in tⁿB_dR^+ if and only if x does. |
| `Lift.RootTowerChart.nearOne_le` | `Lift.KummerChart.nearOne_le` |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:153` |  |
| `Lift.RootTowerChart.not_frobE_dvd_frobE_of_ne` | `Lift.KummerChart.not_frobE_dvd_frobE_of_ne` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:159` | For a Kummer chart and a ≠ b, the element φ^b(E) of A_inf is prime to φ^a(E), that is, not divisible by it. |
| `Lift.RootTowerChart.not_frobE_dvd_p` | `Lift.KummerChart.not_frobE_dvd_p` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:151` | For a Kummer chart and a ≥ 0, the element p of A_inf is prime to φ^a(E), that is, not divisible by it. |
| `Lift.RootTowerChart.not_frobE_dvd_zTau` | `Lift.KummerChart.not_frobE_dvd_zTau` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:173` | For a Kummer chart and a ≥ 0, the element δ = zτ of A_inf is prime to φ^a(E), that is, not divisible by it. |
| `Lift.RootTowerChart.p_not_dvd_frobE` | `Lift.KummerChart.p_not_dvd_frobE` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:109` |  |
| `Lift.RootTowerChart.phiInvToBdR_mem_hodgeFil_one_iff` | `Lift.KummerChart.phiInvToBdR_mem_hodgeFil_one_iff` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:45` | For r in A_inf, the image of φ^{−a}(r) in B_dR lies in tB_dR^+ if and only if φ^a(E) divides r in A_inf. |
| `Lift.RootTowerChart.phiInvToBdR_mem_valueField` | `Lift.KummerChart.phiInvToBdR_mem_valueField` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:61` |  |
| `Lift.RootTowerChart.phi_pow_smul_z` | `Lift.KummerChart.phi_pow_smul_z` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:166` |  |
| `Lift.RootTowerChart.smul_phiInvToBdR` | `Lift.KummerChart.smul_phiInvToBdR` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:38` |  |
| `Lift.RootTowerChart.smul_phi_pow_comm` | `Lift.KummerChart.smul_phi_pow_comm` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:163` |  |
| `Lift.RootTowerChart.smul_sub_mem_hodgeFil_of_valueField` | `Lift.KummerChart.smul_sub_mem_hodgeFil_of_valueField` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:97` | Let x in B_dR^+ lie in the field 𝒦_a (`Lift.RootTowerChart.valueField`) and g, t_1, …, t_m in Γ'. |
| `Lift.RootTowerChart.stdExponent` | `Lift.KummerChart.stdExponent` | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:197` | The exponent at φ^a E on the line of the jump u that is 0 for a < l and −u for a ≥ l. |
| `Lift.RootTowerChart.sum_map_mem_of_valueField` | `Lift.KummerChart.sum_map_mem_of_valueField` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:78` | Let f: |
| `Lift.RootTowerChart.thetaPhiInv_phi_pow` | `Lift.KummerChart.thetaPhiInv_phi_pow` | lemma | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:156` |  |
| `Lift.RootTowerChart.toGp_def` | `Lift.KummerChart.toGp_def` | instance | `Lib/PadicHodge/WachKisin/KummerChart.lean:146` | `Γ'` is a group over `G_p`. |
| `Lift.RootTowerChart.universalSide` | `Lift.KummerChart.universalSide` | abbrev | `New/Lift/ExponentTheorems.lean:47` | For L satisfying `Lift.InClass` F ⊥ U, with F containing only supersets of Γ': |
| `Lift.RootTowerChart.valueField` | `Lift.KummerChart.valueField` | def | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:19` | The subfield 𝒦_a of B_dR generated over the fixed field K' of Γ' by the images of S_B and φ^{−a}S. |
| `Lift.RootTowerChart.valueField_zero_le` | `Lift.KummerChart.valueField_zero_le` | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:64` |  |
| `Lift.RootTowerChart.zTau` | `Lift.KummerChart.zTau` | def | `Lib/PadicHodge/WachKisin/KummerChart.lean:105` | The element δ = zτ of A_inf, where z is the coordinate of the Kummer chart. |
| `Lift.RootTowerChart.zTauUnit` | `Lift.KummerChart.zTauUnit` | def | `Lib/PadicHodge/WachKisin/KummerChart.lean:118` | The image in W(C^♭) of δ = zτ, as a unit; |
| `Lift.RootTowerChart.zTau_dvd_phi_pow_smul` | `Lift.KummerChart.zTau_dvd_phi_pow_smul` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:168` |  |
| `Lift.RootTowerChart.zTau_mul_E_dvd_smul_sub` | `Lift.KummerChart.zTau_mul_E_dvd_smul_sub` | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:177` | For a Kummer chart, g in its group Γ' and s ∈ S, the element zτE divides gs − s in A_inf. |
| `Lift.RootTowerChart.Γ'` | `Lift.KummerChart.Γ'` |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:150` |  |
| `Lift.exists_rootTower_chart` | `Lift.exists_kummer_chart` | lemma | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:173` | If j(Γ) is open, there is a chart over Λ = W(F_{p^f}) with ef = [G_p : |

## Kummer sequence (2)

| functional name | old name | kind | declared in | doc comment |
|---|---|---|---|---|
| `nthPowerSeq` | `kummerSeq` | abbrev | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:22` | The Kummer short complex T → Hom(ℚ, G_m) → G_m of functors along g, formed by evaluation at 1 and its kernel T, the Tate module. |
| `shortExact_nthPowerSeq` | `shortExact_kummerSeq` | lemma | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:40` | For a functor g from C to tests over A, the Kummer sequence 0 → T → Hom(ℚ, G_m) → G_m → 0 of functors along g is short exact; |

## Gram matrix (113)

| functional name | old name | kind | declared in | doc comment |
|---|---|---|---|---|
| `AuxPair.pairingMatrixFactor` | `AuxPair.gramFactor` | def | `New/Exchange/CharacterLiftNorm.lean:78` | The number [K₀ : |
| `Data.compressedPairingMatrixOp` | `Data.compressedGramOp` | def | `New/Rows/LiftVolumeHeight.lean:26` | The endomorphism z ↦ k·pr_L(gl(gl* z)) of the subspace L of V, where gl* is the adjoint of gl and pr_L the orthogonal projection to L. |
| `Data.det_compressedPairingMatrixOp` | `Data.det_compressedGramOp` | lemma | `New/Rows/LiftVolumeHeight.lean:35` | `normDet(u)² · det(compressedPairingMatrixOp k (range u) gl) = k^(dim range u) · normDet(gl* ∘ u)²`. |
| `Data.norm_det_compressedPairingMatrixOp_arch_le` | `Data.norm_det_compressedGramOp_arch_le` | lemma | `New/Rows/LiftVolumeHeight.lean:74` | Let gl* be injective on L and gl gl*L tested (`AuxPair.IsTested`). |
| `Data.norm_det_compressedPairingMatrixOp_padic_le` | `Data.norm_det_compressedGramOp_padic_le` | lemma | `New/Rows/LiftVolumeHeight.lean:47` | Let gl* be injective on L, gl gl*L tested (`AuxPair.IsTested`), gl ζ integral at φ: |
| `Filling.Fits.J_eq_ratPairingMatrix` | `Filling.Fits.J_eq_ratGram` | lemma | `New/Filling/PoincareSeries.lean:45` |  |
| `Filling.classCoord_conj_splitPairingMatrix` | `Filling.classCoord_conj_splitGram` | lemma | `New/Filling/NearTerms.lean:255` |  |
| `Filling.classCoord_pairingMatrix` | `Filling.classCoord_gram` | lemma | `New/Filling/BoxPartition.lean:102` |  |
| `Filling.det_pairingMatrix_linkMetric_ne_zero` | `Filling.det_gram_linkMetric_ne_zero` | lemma | `New/Filling/BoxPartition.lean:115` |  |
| `Filling.det_submatrix_realFramePairingMatrix_ratToInf` | `Filling.det_submatrix_realFrameGram_ratToInf` | lemma | `New/Filling/Setup.lean:381` |  |
| `Filling.frameDisc_framePairingMatrix_besselU_mul` | `Filling.frameDisc_frameGram_besselU_mul` | lemma | `New/Filling/StableCells.lean:57` |  |
| `Filling.framePairingMatrix_eq_frameImage` | `Filling.frameGram_eq_frameImage` | lemma | `Lib/DiscreteSeries/Bruhat/EichlerMaps.lean:44` |  |
| `Filling.framePairingMatrix_inv` | `Filling.frameGram_inv` | lemma | `Lib/DiscreteSeries/Bruhat/EichlerMaps.lean:48` |  |
| `Filling.framePairingMatrix_termPosition` | `Filling.frameGram_termPosition` | lemma | `New/Filling/NearTerms.lean:262` |  |
| `Filling.leadingMinor_framePairingMatrix_besselU_mul` | `Filling.leadingMinor_frameGram_besselU_mul` | lemma | `Lib/DiscreteSeries/Bruhat/EichlerMaps.lean:34` |  |
| `Filling.liouville_pairingMatrix` | `Filling.liouville_gram` | lemma | `New/Filling/BoxPartition.lean:45` | Liouville inequality for Gram determinants: |
| `Filling.map_splitPairingMatrix_latMiddle` | `Filling.map_splitGram_latMiddle` | lemma | `New/Filling/LevelBridge.lean:29` |  |
| `Filling.map_splitPairingMatrix_ratMiddle` | `Filling.map_splitGram_ratMiddle` | lemma | `New/Filling/Setup.lean:138` |  |
| `Filling.pairingMatrixDiscReal_realFramePairingMatrix_ratToInf` | `Filling.gramDiscReal_realFrameGram_ratToInf` | lemma | `New/Filling/NearTerms.lean:233` |  |
| `Filling.pairingMatrix_basisScaleGL` | `Filling.gram_basisScaleGL` | lemma | `New/Filling/Setup.lean:188` |  |
| `Filling.pairingMatrix_classCoordX₀` | `Filling.gram_classCoordX₀` | lemma | `New/Filling/BoxPartition.lean:98` |  |
| `Filling.pairingMatrix_linkForm_eq_zero_of_le_link` | `Filling.gram_linkForm_eq_zero_of_le_link` | lemma | `New/Filling/BoxPartition.lean:110` |  |
| `Filling.pairingMatrix_linkMatrix_mul` | `Filling.gram_linkMatrix_mul` | lemma | `New/Filling/BoxPartition.lean:125` |  |
| `Filling.ratPairingMatrix` | `Filling.ratGram` | abbrev | `New/Filling/CrudeBoundDefs.lean:68` | The Gram matrix over E of the form h on V: |
| `Filling.realFramePairingMatrix_ratToInf` | `Filling.realFrameGram_ratToInf` | lemma | `New/Filling/Setup.lean:377` |  |
| `Filling.transpose_splitPairingMatrix` | `Filling.transpose_splitGram` | lemma | `New/Filling/LevelBridge.lean:114` |  |
| `GradeZeroPart.pairingMatrix_incl` | `GradeZeroPart.gram_incl` |  | `New/Seesaw/EdgePair.lean:95` |  |
| `Grading.IsAdaptedAt.pairingMatrix_string_entry` | `Grading.IsAdaptedAt.gram_string_entry` | lemma | `New/Seesaw/EqualLinesOrbit.lean:54` |  |
| `Grading.J_inv_eq_gradedPairingMatrix` | `Grading.J_inv_eq_gradedGram` | lemma | `Lib/Weil/Periods/FiniteBesselGroup.lean:85` |  |
| `Grading.map_gradedPairingMatrix_mul_apply` | `Grading.map_gradedGram_mul_apply` | lemma | `Lib/Weil/Periods/FiniteBesselGroup.lean:76` |  |
| `Grading.pairingMatrix_eq` | `Grading.gram_eq` |  | `Lib/Weil/Periods/DegreeAndUnipotent.lean:34` |  |
| `HasLeftInv.of_isUnit_pairingMatrix` | `HasLeftInv.of_isUnit_gram` | lemma | `Lib/Adelic/Witt/FrameAction.lean:107` |  |
| `HyperbolicBasis.pairingMatrix_eq` | `HyperbolicBasis.gram_eq` |  | `Lib/DiscreteSeries/Bruhat/BigCell.lean:239` |  |
| `HyperbolicBasis.pairingMatrix_floorBasis` | `HyperbolicBasis.gram_floorBasis` | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:275` |  |
| `IsUnimodular.splitPairingMatrix` | `IsUnimodular.splitGram` | lemma | `Lib/General/LinearAlgebra/ColumnLattices.lean:97` | If the Gram matrix T on V_ϱ is hermitian and invertible over the subring R, then so is the Gram matrix of the whole space obtained by adding ϱ hyperbolic planes. |
| `LevelPlaces.LevelForm.norm_map_det_pairingMatrix_le` | `LevelPlaces.LevelForm.norm_map_det_gram_le` | lemma | `Lib/Adelic/CuspForms/LevelForms.lean:218` | If the squared covolume of y is at most e^V at every automorphism of ℂ, then \|σ(det G)\| ≤ e^V for the Gram matrix G of y. |
| `PolyRep.MixedCartanEmbedding.pairingMatrix_eq` | `PolyRep.MixedCartanEmbedding.gram_eq` |  | `Lib/GLn/Dual/MixedCartan.lean:23` |  |
| `Shape.Form.framePairingMatrix` | `Shape.Form.frameGram` | def | `Lib/General/LinearAlgebra/ExtendColumns.lean:150` | For a square matrix γ on the whole space with Gram matrix J, the submatrix of Jγ on the frame indices: |
| `Shape.Form.splitPairingMatrix` | `Shape.Form.splitGram` | def | `Lib/General/LinearAlgebra/ExtendColumns.lean:95` | The Gram matrix of the whole space: |
| `Shape.middlePairingMatrix` | `Shape.middleGram` | def | `Lib/General/LinearAlgebra/ExtendColumns.lean:91` | For N in R, the block diagonal Gram matrix on V_ϱ that is the identity on X₀ and −N at z. |
| `SignFrame.pairingMatrix_eq` | `SignFrame.gram_eq` | class | `Lib/General/LinearAlgebra/FramedCoefficient.lean:117` | A frame for the complex matrix J with signs ε: |
| `Size.pairingMatrix_mem_ofSize` | `Size.gram_mem_ofSize` |  | `New/RealPlace/Size.lean:22` |  |
| `Space.Splitting.pairingMatrix_eq_hypSum` | `Space.Splitting.gram_eq_hypSum` | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:200` |  |
| `Space.Splitting.pairingMatrix_frameAt` | `Space.Splitting.gram_frameAt` | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:264` |  |
| `Space.Splitting.pairingMatrix_ii` | `Space.Splitting.gram_ii` |  | `Lib/Weil/MixedModel/ZeroTerm.lean:63` |  |
| `Space.Splitting.pairingMatrix_ik` | `Space.Splitting.gram_ik` |  | `Lib/Weil/MixedModel/ZeroTerm.lean:64` |  |
| `Space.Splitting.pairingMatrix_il` | `Space.Splitting.gram_il` |  | `Lib/Weil/MixedModel/ZeroTerm.lean:65` |  |
| `Space.Splitting.pairingMatrix_ki` | `Space.Splitting.gram_ki` | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:102` |  |
| `Space.Splitting.pairingMatrix_kk` | `Space.Splitting.gram_kk` |  | `Lib/Weil/MixedModel/ZeroTerm.lean:60` |  |
| `Space.Splitting.pairingMatrix_kl` | `Space.Splitting.gram_kl` | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:99` |  |
| `Space.Splitting.pairingMatrix_li` | `Space.Splitting.gram_li` | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:109` |  |
| `Space.Splitting.pairingMatrix_lk` | `Space.Splitting.gram_lk` |  | `Lib/Weil/MixedModel/ZeroTerm.lean:62` |  |
| `Space.Splitting.pairingMatrix_ll` | `Space.Splitting.gram_ll` |  | `Lib/Weil/MixedModel/ZeroTerm.lean:61` |  |
| `Space.mem_U_one_iff_pairingMatrix_eq` | `Space.mem_U_one_iff_gram_eq` | lemma | `Lib/LocalGL/TraceFormula/TraceComparison.lean:69` |  |
| `Space.pairingMatrix_at_point_eq_map` | `Space.gram_at_point_eq_map` | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:48` |  |
| `Space.pairingMatrix_point` | `Space.gram_point` |  | `Lib/Adelic/Unitary/SpaceDefs.lean:271` |  |
| `Space.pairingMatrix_xFin` | `Space.gram_xFin` | lemma | `Lib/Weil/Periods/FiniteBesselGroup.lean:136` | For a hermitian space (J, x), the finite part x_f of x satisfies x_fᴴ J x_f = 1 over the finite adeles. |
| `U.pairingMatrix_invariant` | `U.gram_invariant` | lemma | `Lib/General/Groups/ValuationPair.lean:212` |  |
| `coe_pairingMatrixSection` | `coe_gramSection` | lemma | `New/RealPlace/GramSection.lean:55` | For Z in the open set Ω (Z invertible, with last diagonal entry of Z⁻¹ of absolute value less than 1), the matrix underlying the section γ_Z ∈ G₁ equals the explicit matr |
| `conj_pairingMatrixForm` | `conj_gramForm` | lemma | `Lib/GLn/SchurModule/SchurOrthogonality.lean:47` |  |
| `continuous_pairingMatrixDiscReal` | `continuous_gramDiscReal` | lemma | `New/RealPlace/GramSectionBounds.lean:64` |  |
| `exists_compact_pairingMatrix_entry` | `exists_compact_gram_entry` | lemma | `Lib/Adelic/Reduction/MahlerForms.lean:43` |  |
| `exists_eq_mul_pairingMatrixSection_mul` | `exists_eq_mul_gramSection_mul` | lemma | `New/RealPlace/GramSection.lean:66` | If γ ∈ G₁ has Z(γ) in Ω, then γ = u h γ_{Z(γ)} h' u' with u, u' in the frame-fixing unipotent group U⁰ and h, h' in the image of U(κ). |
| `exists_finite_pairingMatrix` | `exists_finite_gram` | lemma | `Lib/Adelic/Reduction/MahlerForms.lean:66` | For compact K ⊂ GL_n(𝔸) there are finite F, compact C: |
| `exists_frame_gradedPairingMatrix` | `exists_frame_gradedGram` | lemma | `New/Seesaw/FramesForY.lean:29` | Let N > 0 be an integer, φ: |
| `frameCols_pairingMatrix_sectionMatrix` | `frameCols_gram_sectionMatrix` | lemma | `New/RealPlace/GramSection.lean:20` |  |
| `framePairingMatrix_diag_mul` | `frameGram_diag_mul` | lemma | `New/RealPlace/LocalTheorem.lean:92` | For b ≤ ϱ, the diagonal entry h(f_{b+1}, x f_{b+1}) of Z(x) is unchanged when x is multiplied on the left or on the right by an element t of Q_{b+1} ∩ H_b. |
| `framePairingMatrix_eq_form_orbitPoint` | `frameGram_eq_form_orbitPoint` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:220` | Let the form h with Gram matrix `T.splitGram` be hermitian and invertible. |
| `framePairingMatrix_inv_mul_mul` | `frameGram_inv_mul_mul` | lemma | `Lib/Adelic/Witt/FrameAction.lean:184` |  |
| `gradedPairingMatrix` | `gradedGram` | def | `Lib/Weil/Periods/DegreeAndUnipotent.lean:22` | The Gram matrix of X plus a string of length s: |
| `hyperbolicPairingMatrix` | `hyperbolicGram` | abbrev | `Lib/General/LinearAlgebra/ExtendColumns.lean:82` | The Gram matrix of hyperbolic planes indexed by σ plus the form T: |
| `inclMatrix_pairingMatrix_eq_one` | `inclMatrix_gram_eq_one` | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:155` |  |
| `inclMatrix_pairingMatrix_eq_zero` | `inclMatrix_gram_eq_zero` | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:152` |  |
| `inclMatrix_pairingMatrix_mul_eq_self` | `inclMatrix_gram_mul_eq_self` | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:165` |  |
| `inclMatrix_pairingMatrix_mul_eq_zero` | `inclMatrix_gram_mul_eq_zero` | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:162` |  |
| `instIsHermUnitBesselIndexSplitPairingMatrixOfMiddleIndex` | `instIsHermUnitBesselIndexSplitGramOfMiddleIndex` | instance | `Lib/Adelic/Poincare/BesselSubgroup.lean:23` |  |
| `instIsProbabilityMeasureSubtypeUnitsMatrixSumFinϱMiddleIndexComplexMemSubgroupGeneralLinearGroupBesselIndexGMiddlePairingMatrixOfNatMapκUEmbedHVolume` | `instIsProbabilityMeasureSubtypeUnitsMatrixSumFinϱMiddleIndexComplexMemSubgroupGeneralLinearGroupBesselIndexGMiddleGramOfNatMapκUEmbedHVolume` | instance | `Lib/DiscreteSeries/Bruhat/ComplexPlace.lean:157` |  |
| `instSFiniteSubtypeGeneralLinearGroupBesselIndexMemSubgroupUSplitPairingMatrixHeisenbergMeasure` | `instSFiniteSubtypeGeneralLinearGroupBesselIndexMemSubgroupUSplitGramHeisenbergMeasure` | instance | `Lib/DiscreteSeries/Bruhat/BigCell.lean:319` |  |
| `latMiddlePairingMatrix` | `latMiddleGram` | def | `New/Filling/EichlerFlag.lean:17` | The Gram matrix of X₀ ⊕ Ez in the basis x_i (i ≠ k₀), v, z, where v = x_{k₀}/π̄ + z/N is isotropic (N = ππ̄), h(v, z) = −1 and h(z, z) = −N. |
| `le_lintegral_of_pairingMatrixSection` | `le_lintegral_of_gramSection` | lemma | `New/RealPlace/SobolevCell.lean:19` | Let f ≥ 0 be measurable on G₁ and g = `pairingMatrixDiscReal`, Ω = `Shape.openCell`, c_G = `Shape.openCellConst`. |
| `lintegral_pairingMatrixSection_integral_le` | `lintegral_gramSection_integral_le` | lemma | `New/RealPlace/SobolevCell.lean:62` | Let F satisfy `HasSchurBound` with constants P ≥ 8r, D; |
| `measurable_pairingMatrixSection` | `measurable_gramSection` | lemma | `New/RealPlace/GramSection.lean:42` |  |
| `norm_pairingMatrix_det_le_of_operators` | `norm_gram_det_le_of_operators` | lemma | `New/Selmer/DeterminantBound.lean:112` | Let A span Z, of finite dimension, x_b ∈ Z. |
| `norm_realFramePairingMatrix_le_mul` | `norm_realFrameGram_le_mul` | lemma | `New/RealPlace/FrameNorm.lean:94` |  |
| `pairingMatrixDiscReal` | `gramDiscReal` | def | `New/Filling/BesselSystem.lean:40` | For a (ϱ+1)×(ϱ+1) complex matrix Z, the real number 𝗀(Z) = \|det Z\|² − \|D_ϱ\|², D_ϱ the leading principal minor of order ϱ. |
| `pairingMatrixDiscReal_eq` | `gramDiscReal_eq` | lemma | `New/RealPlace/GramSectionBounds.lean:57` |  |
| `pairingMatrixForm` | `gramForm` | def | `Lib/GLn/SchurModule/WeightRepBasic.lean:47` | The sesquilinear form (ξ,η) ↦ ξ* G η on complex coordinate vectors of weight κ, conjugate linear in ξ, with G the integer Gram matrix. |
| `pairingMatrixForm_apply` | `gramForm_apply` | lemma | `Lib/GLn/SchurModule/WeightRepBasic.lean:50` |  |
| `pairingMatrixForm_highestVector_self` | `gramForm_highestVector_self` | lemma | `Lib/GLn/SchurModule/SchurOrthogonality.lean:105` | If each l_w is injective, the vector v⁺ = `highestVector` κ l is a unit vector for the Gram form of weight κ: |
| `pairingMatrixForm_map_weightRep` | `gramForm_map_weightRep` | lemma | `Lib/GLn/SchurModule/WeightRepBasic.lean:121` |  |
| `pairingMatrixForm_mem_embValRing` | `gramForm_mem_embValRing` | lemma | `Lib/Adelic/CuspForms/LevelForms.lean:175` | If u has gauge at most 1 for Weyl's lattice at g under j∘conj, and v has gauge at most 1 under j, then the Gram pairing u*Gv is integral with respect to j: |
| `pairingMatrixSection` | `gramSection` | def | `New/RealPlace/GramSection.lean:25` | The section γ_Z: |
| `pairingMatrixSection_eventuallyEq` | `gramSection_eventuallyEq` | lemma | `New/RealPlace/GramSection.lean:57` |  |
| `pairingMatrix_besselLatticeBasis` | `gram_besselLatticeBasis` | lemma | `New/Filling/EichlerFlag.lean:45` |  |
| `pairingMatrix_inclMatrix` | `gram_inclMatrix` | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:256` |  |
| `pairingMatrix_inv_of_pairingMatrix_eq` | `gram_inv_of_gram_eq` | lemma | `Lib/General/Groups/ValuationPair.lean:183` |  |
| `pairingMatrix_map_real` | `gram_map_real` | lemma | `Lib/ClassField/HeckeCharacter/LineParabolic.lean:171` |  |
| `pairingMatrix_mkAdelicGL` | `gram_mkAdelicGL` | lemma | `Lib/Adelic/Witt/SpaceOperations.lean:165` |  |
| `pairingMatrix_mul` | `gram_mul` | lemma | `Lib/General/Groups/ValuationPair.lean:177` |  |
| `pairingMatrix_mul_of_pairingMatrix_eq` | `gram_mul_of_gram_eq` | lemma | `Lib/General/Groups/ValuationPair.lean:180` |  |
| `planeSumPairingMatrix` | `planeSumGram` | abbrev | `Lib/General/Measure/Place.lean:96` | The Gram matrix of a hyperbolic plane plus the form T: |
| `realFramePairingMatrix` | `realFrameGram` | abbrev | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:64` | For y∈G₁, the (ϱ+1)×(ϱ+1) complex matrix Z(y) of products h(f_j, y f_l) of the frame with its translate. |
| `realFramePairingMatrix_cellChart` | `realFrameGram_cellChart` | lemma | `Lib/DiscreteSeries/Bruhat/ComplexPlace.lean:112` |  |
| `realFramePairingMatrix_eq_frameMatrix_mul` | `realFrameGram_eq_frameMatrix_mul` | lemma | `New/RealPlace/FrameNorm.lean:90` |  |
| `realFramePairingMatrix_eq_inner` | `realFrameGram_eq_inner` | lemma | `New/RealPlace/FrameNorm.lean:81` |  |
| `realFramePairingMatrix_mul_invariant` | `realFrameGram_mul_invariant` | lemma | `New/RealPlace/FrameNorm.lean:85` |  |
| `realFramePairingMatrix_pairingMatrixSection` | `realFrameGram_gramSection` | lemma | `New/RealPlace/GramSection.lean:61` | For Z in Ω, the element γ_Z of G₁ has frame matrix Z(γ_Z) = Z. |
| `splitPairingMatrix_col` | `splitGram_col` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:169` |  |
| `splitPairingMatrix_eq_ite_oppositeIndex` | `splitGram_eq_ite_oppositeIndex` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:40` |  |
| `splitPairingMatrix_mul` | `splitGram_mul` | lemma | `Lib/General/LinearAlgebra/ColumnLattices.lean:76` |  |
| `splitPairingMatrix_mulVec` | `splitGram_mulVec` | lemma | `New/Filling/StableCells.lean:15` |  |
| `splitPairingMatrix_mulVec_pair` | `splitGram_mulVec_pair` | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:172` |  |
| `splittingOfPairingMatrix` | `splittingOfGram` | def | `Lib/Weil/MixedModel/ZeroTerm.lean:77` | The splitting of V whose l, k, i are the three column blocks of a matrix M, when M*JM is the Gram matrix of hyperbolic space plus V₀ and ranks agree. |

## Artin map (43)

| functional name | old name | kind | declared in | doc comment |
|---|---|---|---|---|
| `IsLocalReciprocity` | `IsLocalArtin` | def | `Lib/ClassField/Places/LocalDefs.lean:82` | The homomorphism f : |
| `IsLocalReciprocity.exists_frob_of_isUniformiser` | `IsLocalArtin.exists_frob_of_isUniformiser` | lemma | `Lib/ClassField/LocalDuality/RealPlaceSymbols.lean:155` |  |
| `IsPlaceOver.abelianLift_reciprocityAt` | `IsPlaceOver.abelianLift_artinAt` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:175` |  |
| `IsPlaceOver.abelianLift_reciprocityAt_eq_one_iff` | `IsPlaceOver.abelianLift_artinAt_eq_one_iff` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:185` |  |
| `IsPlaceOver.abelianLift_reciprocityAt_of_unramified` | `IsPlaceOver.abelianLift_artinAt_of_unramified` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:129` | Let A lie over v, χ be trivial on the inertia group of A and φ an arithmetic Frobenius at A. |
| `IsPlaceOver.abelianLift_reciprocityAt_principal` | `IsPlaceOver.abelianLift_artinAt_principal` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:179` |  |
| `IsPlaceOver.denseRange_localReciprocity` | `IsPlaceOver.denseRange_localArtin` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:125` | For A lying over w, the local Artin map from K_w^× to the abelianised decomposition group of A has dense image. |
| `IsPlaceOver.exists_frob_inv_eq_localReciprocity` | `IsPlaceOver.exists_frob_inv_eq_localArtin` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:133` | For A lying over w and a uniformiser x of K_w, the local Artin symbol of x is the class of s⁻¹ for some arithmetic Frobenius s in the decomposition group of A. |
| `IsPlaceOver.exists_inertia_eq_localReciprocity` | `IsPlaceOver.exists_inertia_eq_localArtin` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:139` | The local Artin map sends units into inertia: |
| `IsPlaceOver.exists_localReciprocity_eq` | `IsPlaceOver.exists_localArtin_eq` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:147` | For A lying over w, if s in the decomposition group acts on residues as the (N w)^n-th power, n ≥ 0, then its class is the local Artin symbol of some x ∈ K_w^× of order − |
| `IsPlaceOver.exists_localReciprocity_eq_tameGenerator` | `IsPlaceOver.exists_localArtin_eq_tameGenerator` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:268` | For A above w, there is a unit u of K_w whose local Artin image is the class of the chosen tame generator of inertia and whose residue generates the multiplicative group  |
| `IsPlaceOver.isLocalReciprocity_localReciprocity` | `IsPlaceOver.isLocalArtin_localArtin` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:50` | For A over w and an embedding of Ω in ℚ̄_p inducing A, f = `localReciprocity` satisfies χ(f x) = −inv(χ, x): |
| `IsPlaceOver.localReciprocity_adeleNorm` | `IsPlaceOver.localArtin_adeleNorm` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:76` | Let A lie over w in K, j: |
| `IsPlaceOver.localReciprocity_tame_symbol` | `IsPlaceOver.localArtin_tame_symbol` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:195` | Tame symbol: |
| `IsPlaceOver.range_abelianLift_reciprocityAt` | `IsPlaceOver.range_abelianLift_artinAt` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:110` | For A lying over v and a character χ of Γ, the image of K_v^× under χ∘Art_v equals the image under χ of the decomposition group of A. |
| `IsPlaceOver.reciprocityAt_eq_of_localReciprocity_eq` | `IsPlaceOver.artinAt_eq_of_localArtin_eq` | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:166` | For A lying over w, if the local Artin symbol of x is the class of g in the abelianised decomposition group of A, then `reciprocityAt` sends x to the class of g in the ab |
| `IsPlaceOver.reciprocityAt_trivial_iff_decompGroup_le` | `IsPlaceOver.artinAt_trivial_iff_decompGroup_le` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:116` |  |
| `IsPlaceOver.reciprocityAt_units_trivial_iff_unramified` | `IsPlaceOver.artinAt_units_trivial_iff_unramified` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:120` |  |
| `QZChar.eventually_reciprocityAt_eq_one` | `QZChar.eventually_artinAt_eq_one` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:139` |  |
| `QZChar.sup_le_ker_abelianLift_reciprocityMap` | `QZChar.sup_le_ker_abelianLift_artinMap` | lemma | `Lib/ClassField/Global/Avatars.lean:55` | Let χ kill all complex conjugations, the inertia groups off S, and let nχ kill the decomposition groups at S. |
| `Witt.reciprocity_schreier_witt` | `Witt.artin_schreier_witt` | lemma | `Lib/PadicHodge/PeriodRings/ThetaKernel.lean:40` | Artin–Schreier–Witt equations: |
| `abelianLift_reciprocityAt_of_mem_closure` | `abelianLift_artinAt_of_mem_closure` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:201` | Let the continuous character χ : |
| `abelianLift_reciprocityMap_adeleNorm` | `abelianLift_artinMap_adeleNorm` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:209` |  |
| `abelianLift_reciprocityMap_eq_finprod` | `abelianLift_artinMap_eq_finprod` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:148` | For every character χ of Γ and finite idele a, χ(Art a) is the finitely supported product over the finite places v of χ(Art_v a_v). |
| `char_reciprocityMap_eq_one_iff` | `char_artinMap_eq_one_iff` | lemma | `Lib/ClassField/Global/NormTheorems.lean:64` | Let L/K be the extension cut out by the character χ. |
| `char_reciprocityMap_principalIdele_eq_one` | `char_artinMap_principalIdele_eq_one` | lemma | `Lib/ClassField/Global/ArtinReciprocity.lean:123` | Artin reciprocity: |
| `char_reciprocityMap_principalIdele_eq_one_iff` | `char_artinMap_principalIdele_eq_one_iff` | lemma | `Lib/ClassField/Global/ArtinReciprocity.lean:136` | Sign law: |
| `continuous_reciprocityMap` | `continuous_artinMap` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:159` | The global Artin map from the finite ideles of K to the abelianisation of Γ is continuous. |
| `exists_comp_reciprocityMap` | `exists_comp_artinMap` | lemma | `Lib/ClassField/Global/Avatars.lean:158` | Existence theorem: |
| `exists_localNorm_of_abelianLift_reciprocityAt` | `exists_localNorm_of_abelianLift_artinAt` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:215` | Let L be the field cut out by the character χ, w a finite place of L above v. |
| `index_ker_char_reciprocityMap` | `index_ker_char_artinMap` | lemma | `Lib/ClassField/Global/NormTheorems.lean:58` |  |
| `invAvatar_eq_of_reciprocityMap_eq` | `invAvatar_eq_of_artinMap_eq` | lemma | `New/Selmer/ValueFamilies.lean:91` |  |
| `localReciprocity` | `localArtin` | def | `Lib/ClassField/Places/LocalDefs.lean:92` | The local Artin map at v: |
| `reciprocityAt` | `artinAt` | def | `Lib/General/Groups/ArtinDefs.lean:96` | The local Artin map K_v^× → Γ^ab: |
| `reciprocityMap` | `artinMap` | def | `Lib/General/Groups/ArtinDefs.lean:102` | The global Artin map from finite ideles to Γ^ab, chosen so that χ(Art a) = ∑_v χ(Art_v a_v) for every continuous character χ of Γ. |
| `reciprocityMap_adeleNorm` | `artinMap_adeleNorm` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:172` | Norm compatibility: |
| `reciprocityMap_locIdele` | `artinMap_locIdele` | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:165` | The global Artin map sends the idele with the single component x at v to the local Artin symbol Art_v x. |
| `reciprocityMap_principalIdele` | `artinMap_principalIdele` | lemma | `Lib/ClassField/Global/ArtinReciprocity.lean:128` | The global Artin map kills the principal finite idele of every totally positive x ∈ K^×. |
| `reciprocityMap_star` | `artinMap_star` | lemma | `Lib/ClassField/Places/Conjugation.lean:32` | For a CM field E: |
| `reciprocityMap_surjective` | `artinMap_surjective` | lemma | `Lib/ClassField/Global/NormTheorems.lean:17` | The global Artin map from the finite ideles of the number field K to the abelianisation of its absolute Galois group Γ is surjective. |
| `reciprocity_law_component` | `artin_law_component` | lemma | `Lib/Cyclotomic/Kolyvagin/ComponentBound.lean:233` | Artin reciprocity over K = ℚ(ζ_{Nm}). |
| `reciprocity_reciprocity` | `artin_reciprocity` | lemma | `Lib/ClassField/Global/ArtinReciprocity.lean:66` | Artin's reciprocity law: |
| `reciprocity_reciprocity_cyclotomic` | `artin_reciprocity_cyclotomic` | lemma | `Lib/ClassField/Global/ArtinReciprocity.lean:16` | Artin reciprocity for K(μ_q), q an odd prime: |

## Haar measure (23)

| functional name | old name | kind | declared in | doc comment |
|---|---|---|---|---|
| `InvariantMeasure.det_eq_mul_of_block_triangular` | `Haar.det_eq_mul_of_block_triangular` | lemma | `Lib/DiscreteSeries/Haar/LogDerivative.lean:46` | Block triangular determinant: |
| `InvariantMeasure.lintegral_chart_rotate_le` | `Haar.lintegral_chart_rotate_le` | lemma | `Lib/DiscreteSeries/Haar/CompactDualMeasure.lean:135` | Let J be a hermitian involution, Φ: |
| `InvariantMeasure.val_ne_and_ne_val` | `Haar.val_ne_and_ne_val` | lemma | `Lib/DiscreteSeries/Haar/HaarColumnChart.lean:14` |  |
| `Place.invariantMeasure` | `Place.haar` |  | `Lib/General/Measure/Place.lean:22` |  |
| `RealPlaceSizes.invariantMeasureRatio` | `RealPlaceSizes.haarRatio` | def | `New/RealPlace/ComplexGauge.lean:43` | A chosen constant λ in [0, ∞] such that the measure 𝖬 of the level at ℂ is λ times the Haar measure of G₁. |
| `RealPlaceSizes.invariantMeasureRatio_spec` | `RealPlaceSizes.haarRatio_spec` | lemma | `New/RealPlace/ComplexGauge.lean:48` | For the level at ℂ, λ = `RealPlaceSizes.invariantMeasureRatio` has 0 < λ < ∞, 𝖬 = λ·dy, ∫ f d(θ_n ∗ ⋯ ∗ θ₀) = λ∫_{𝖴\G₁} f for measurable left 𝖴-invariant f ≥ 0, and λ·vol |
| `Shape.besselInvariantMeasure` | `Shape.besselHaar` | def | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:239` | The measure on 𝖴 that is the image of dx du under (x, u) ↦ u·x̃, with x unitriangular, x̃ its lift, dx Lebesgue measure and du = `Shape.besselInvariantMeasure₀`. |
| `Shape.besselInvariantMeasure₀` | `Shape.besselHaar₀` | def | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:235` | The measure on 𝖴⁰ that is the image of Lebesgue measure on the parameter space `Shape.UnipotentParams` under the parametrisation `unipotentOf`. |
| `ascConv_heisenbergMeasure_eq_besselInvariantMeasure` | `ascConv_heisenbergMeasure_eq_besselHaar` | lemma | `Lib/DiscreteSeries/Bruhat/ComplexFloorMeasure.lean:39` | The measure `Shape.besselInvariantMeasure` on 𝖴, viewed on G₁, equals the convolution η₀∗⋯∗η_{ϱ−1} of the measures of the floors. |
| `besselInvariantMeasure₀_spec` | `besselHaar₀_spec` | lemma | `Lib/DiscreteSeries/Bessel/RealMeasures.lean:121` | The free entries (`freeEntries` at `IsFreeEntry₀`) determine an element of 𝖴⁰, and they carry the measure `Shape.besselInvariantMeasure₀` on 𝖴⁰ to Lebesgue measure. |
| `exists_eq_smul_invariantMeasure` | `exists_eq_smul_haar` | lemma | `Lib/Adelic/QuotientMeasure/Unimodular.lean:205` | On a second countable locally compact group with a Haar measure μ that is also right invariant, every s-finite right invariant measure ν is dμ for some d in [0, ∞]. |
| `instIsProbabilityMeasureSubtypeGeneralLinearGroupComplexMemSubgroupUSignMatrixMaxCompactUInvariantMeasureK` | `instIsProbabilityMeasureSubtypeGeneralLinearGroupComplexMemSubgroupUSignMatrixMaxCompactUHaarK` | instance | `Lib/General/LinearAlgebra/ExpSurjective.lean:172` |  |
| `integral_invariantMeasure_eq_integral_openOrbit` | `integral_haar_eq_integral_openOrbit` | lemma | `Lib/DiscreteSeries/Character/SectorBound.lean:93` | Let o be injective, F continuous on GL_n(ℂ) with F(yb) = \|∏ b_ii^{r_i}\|²F(y) for o-triangular b, r_i = #{j : |
| `invariantMeasureK` | `haarK` | def | `Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean:59` | The Haar measure of total mass one on the compact group K=U(diag ε)∩U(n). |
| `invariantMeasureU` | `haarU` | def | `Lib/DiscreteSeries/Haar/CompactDualMeasure.lean:47` | The image under Cayley's chart of Lebesgue measure with density `cayleyDensity` divided by vol U(n), on the y with det(`cayleyDenom` J y) ≠ 0; |
| `isProbabilityMeasure_invariantMeasureU` | `isProbabilityMeasure_haarU` | instance | `Lib/DiscreteSeries/Haar/HaarMass.lean:18` | U(n) has mass 1 (the Cayley density has integral `volU n`): |
| `lintegral_comp_le_invariantMeasureU` | `lintegral_comp_le_haarU` | lemma | `Lib/DiscreteSeries/Haar/CompactDualMeasure.lean:163` |  |
| `map_invariantMeasure_eq_smul_of_semiconj` | `map_haar_eq_smul_of_semiconj` | lemma | `Lib/General/Measure/HaarModulus.lean:57` | Let e : |
| `map_mulVec_invariantMeasure` | `map_mulVec_haar` | lemma | `Lib/General/LinearAlgebra/HaarUnique.lean:32` |  |
| `map_mulVec_invariantMeasure_finAdele` | `map_mulVec_haar_finAdele` | lemma | `Lib/Adelic/Adeles/AdelicModulus.lean:64` |  |
| `map_restrict_invariantMeasure_eq` | `map_restrict_haar_eq` | lemma | `Lib/General/Measure/HaarModulus.lean:27` | For μ bi-invariant on Z, η left invariant on G, π: |
| `measurePreserving_freeEntries_besselInvariantMeasure` | `measurePreserving_freeEntries_besselHaar` | lemma | `Lib/DiscreteSeries/Bessel/RealMeasures.lean:198` | The free entries (`freeEntries` at `IsFreeEntry`) carry the measure `Shape.besselInvariantMeasure` on 𝖴 to Lebesgue measure. |
| `measurePreserving_invariantMeasureU` | `measurePreserving_haarU` | lemma | `Lib/DiscreteSeries/Haar/CompactDualMeasure.lean:173` | Let J, J' be hermitian involutions, a, b invertible, ε real nonzero, bᴴ(εJ)b = J'. |

Renamed, but with no declaration line of its own in the reference files (a field, an instance or a generated name): `Grading.instIsMulRightInvariantSubtypeGMemSubgroupBesselGroupHaar` to `Grading.instIsMulRightInvariantSubtypeGMemSubgroupBesselGroupInvariantMeasure`.

## Eponyms that are still in names (left open on purpose)

Declarations of the project whose full name still contains the word.  A word can have several meanings in the authors' text (a "Weil pair" is an element of the Weil group, not the Weil representation), so each family needs its own reading before it is renamed; this list is the to-do list.

| word | declarations |
|---|---|
| Bessel | 210 |
| Hecke | 128 |
| Weil | 117 |
| Hodge | 98 |
| Tate | 73 |
| Galois | 57 |
| Schur | 53 |
| Bruhat | 28 |
| Haar | 27 |
| Frobenius | 25 |
| Kisin | 22 |
| Weyl | 17 |
| Cartan | 16 |
| Fourier | 16 |
| Poincare | 15 |
| Gram | 14 |
| Euler | 12 |
| Jacobi | 9 |
| Mellin | 8 |
| Eichler | 7 |
| Dirichlet | 6 |
| Siegel | 6 |
| Artin | 6 |
| Iwasawa | 5 |
| Kummer | 5 |
| Hilbert | 5 |
| Fontaine | 3 |
| Selberg | 2 |
| Eisenstein | 1 |
