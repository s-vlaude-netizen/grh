# Functional names in the readable edition

Mathematics names its objects after the people who found them, which says who, and not what.  In this edition the declarations of the proof that carry such a name are renamed after what they do (rules: `maps/functional_glossary.tsv` (round 1, version 1) and `maps/functional_glossary_v2.tsv` with `maps/rename_fixups_v2.tsv` (round 2, version 2) of the tools repository; the rename is exact, made with the compiler's own reference files, see `notes/NAMING.md`).  The proof is the same: only names changed (and, in two places, how a proof is laid out or stated so that it does not depend on the order of names, see `README.md`).  Names that echo a Mathlib term (`IsHaarMeasure`, `HaarChar`, ...) keep it, so that a lemma about Mathlib's notion still says so.

1055 renamed declarations in 15 families: 538 in round 1 only, 495 in round 2 only, 22 in both (listed once, with their original name).  The column `round` says which.  Each row: the new name, the original name, where it is declared, the first sentence of its doc comment (the authors' own).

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
| Hecke operator (round 2) | double coset operator; idele class character | the operator that a double coset KgK defines (the sum of the action over the cosets in it), with its polynomial, eigenvalues and sizes; where the authors mean the character, idele class character | 125 |
| Weil representation (round 2) | oscillator representation; Frobenius power pair | the oscillator representation of a unitary group and its data (the Weil representation); a "Weil pair" (s, m) is renamed after what it is, a pair that makes s act as the m-th power of Frobenius | 113 |
| Tate module (round 2) | roots-of-unity module; cyclotomic dual | the Tate module of the multiplicative group, i.e. compatible systems of roots of unity, and what is built on it | 12 |
| Hodge (round 2) | cyclotomic weight; t-adic filtration; exterior cohomology | Hodge-Tate weights (named after the cyclotomic character), the filtration by powers of t, the cohomology of exterior powers, ... | 88 |
| Bessel (round 2) | equivariant function; level unipotent; frame ... | the functions that transform by a character on a unipotent subgroup and by a representation on a stabiliser (equivariant functions), the unipotent subgroups, measures, graphs and frames around them; names whose meaning the doc comments do not settle are left open | 157 |


## Hecke character (14)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `AlgIdeleClassChar` | `AlgHeckeChar` | 1 | abbrev | `Lib/General/Groups/ArtinDefs.lean:91` | The type of algebraic Hecke characters of K: |
| `AlgIdeleClassChar.avatar` | `AlgHeckeChar.avatar` | 1 | def | `Lib/ClassField/Global/Avatars.lean:257` | The p-adic avatar: |
| `AlgIdeleClassChar.avatar_frob` | `AlgHeckeChar.avatar_frob` | 1 | lemma | `Lib/PadicHodge/Characters/LocalCharacters.lean:52` | If w ∤ ℓ and θ is unramified at w, the ℓ-adic avatar of θ at a geometric Frobenius at A over w equals ι of the value of θ at the local idele of the chosen uniformiser at  |
| `AlgIdeleClassChar.avatar_localReciprocity` | `AlgHeckeChar.avatar_localArtin` | 1 | lemma | `Lib/ClassField/Global/Avatars.lean:264` | Let A lie over v, with v ∤ p or n_σ = 0 whenever ιℓ∘σ induces v. |
| `AlgIdeleClassChar.baseChange` | `AlgHeckeChar.baseChange` | 1 | def | `Lib/GaloisRep/Division/MultiplicityFreeSum.lean:130` | Base change ω ∘ N to E of an algebraic Hecke character ω of K₀; |
| `AlgIdeleClassChar.continuous_avatar` | `AlgHeckeChar.continuous_avatar` | 1 | lemma | `Lib/ClassField/Global/Avatars.lean:258` |  |
| `AlgIdeleClassChar.eventually_avatar_frob` | `AlgHeckeChar.eventually_avatar_frob` | 1 | lemma | `Lib/PadicHodge/Characters/LocalCharacters.lean:58` |  |
| `IdeleClassChar` | `HeckeChar` | 1 | abbrev | `Lib/ClassField/HeckeCharacter/CharacterDefs.lean:23` | The group of unitary Hecke characters of E: |
| `IdeleClassChar.atUnif` | `HeckeChar.atUnif` | 1 | def | `Lib/ClassField/HeckeCharacter/CharacterDefs.lean:39` | The value of the Hecke character χ at the local idele given by the chosen uniformiser at the finite place w. |
| `IdeleClassChar.finPart` | `HeckeChar.finPart` | 1 | def | `Lib/ClassField/HeckeCharacter/CharacterDefs.lean:34` | The homomorphism sending a unitary Hecke character of E to its restriction to the finite ideles, with values in ℂ^×. |
| `IdeleClassChar.isIdeleClassCharOfType_finPart` | `HeckeChar.isHeckeOfType_finPart` | 1+2 | lemma | `Lib/ClassField/HeckeL/AutCharLFunction.lean:40` | If the unitary Hecke character χ is z ↦ ∏_w (z_w/\|z_w\|)^{n_w} at infinity, its finite part has type n: |
| `IdeleClassChar.norm_atUnif` | `HeckeChar.norm_atUnif` | 1 | lemma | `Lib/Weil/Unramified/HeckeTransfer.lean:39` |  |
| `algIdeleClassChars` | `algHeckeChars` | 1 | def | `Lib/General/Groups/ArtinDefs.lean:84` | The group of pairs (θ, n): |
| `exists_twist_algIdeleClassChar` | `exists_twist_algHeckeChar` | 1 | lemma | `Lib/GaloisRep/Division/MultiplicityFreeSum.lean:145` | Twisting by an algebraic Hecke character ω of E of type n: |

## Hecke algebra (9)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `BaseLevel.charpoly_mem_doubleCosetAlgebra` | `BaseLevel.charpoly_mem_heckeAlgebra` | 1 | lemma | `New/Patching/OnePrimeTie.lean:66` | Let N_x(g) be a(g) times the Galois representation of x, for a character a with values in O. |
| `BaseLevel.doubleCosetAlgebra` | `BaseLevel.heckeAlgebra` | 1 | def | `Lib/LocalGL/TaylorWiles/HeckeAlgebra.lean:67` | The Hecke algebra: |
| `BaseLevel.isClosed_doubleCosetAlgebra` | `BaseLevel.isClosed_heckeAlgebra` | 1 | lemma | `Lib/LocalGL/TaylorWiles/HeckeAlgebra.lean:74` | The Hecke algebra is closed in the space of Q̄_ℓ-valued functions on systems. |
| `Data.commute_doubleCosetAlgebra_principalRep` | `Data.commute_heckeAlgebra_principalRep` | 1 | lemma | `New/Selmer/FitTwists.lean:164` |  |
| `Data.doubleCosetAlgebra` | `Data.heckeAlgebra` | 1 | def | `New/Selmer/FitTwists.lean:120` | The Hecke algebra away from g: |
| `doubleCosetAlgebra` | `heckeAlgebra` | 1 | def | `Lib/Shimura/IntegralModel/NeatLevel.lean:147` | The Hecke algebra: |
| `doubleCosetAlgebra.doubleCosetOperatorFn_conj` | `heckeAlgebra.heckeCosetFn_conj` | 1+2 | lemma | `Lib/Shimura/Transfer/MarkedPairs.lean:47` |  |
| `doubleCosetAlgebra.mem_GUPlus_of_ne_zero` | `heckeAlgebra.mem_GUPlus_of_ne_zero` | 1 | lemma | `Lib/Shimura/Transfer/MarkedPairs.lean:51` |  |
| `mem_doubleCosetAlgebra` | `mem_heckeAlgebra` | 1 | lemma | `Lib/Shimura/HeckeTower/WildType.lean:83` |  |

## Tate twist and lattice (5)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `Lift.CyclotomicTwist.smallPart_spec` | `Lift.TateTwist.smallPart_spec` | 1 | lemma | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:98` | Let S be the image of W(𝔪^♭) in M=W(C^♭)⊗ℤ/p^m(1). |
| `Lift.RootTowerChart.cyclotomicLattice` | `Lift.KummerChart.tateLattice` | 1 | abbrev | `New/Lift/LongGap.lean:23` | The lattice datum O(1), on which Γ acts through the cyclotomic character, with jump set {−1} at every letter (`Lift.RootTowerChart.Letter`, a unit of the field with p^f e |
| `cyclotomicTwist` | `tateTwist` | 1 | def | `Lib/ClassField/Places/SelmerDefs.lean:86` | The rank-one representation Λ(−e): |
| `cyclotomicTwist_smul` | `tateTwist_smul` | 1 | lemma | `New/Selmer/DeterminantBound.lean:87` |  |
| `hasTriangleCost_cyclotomicTwist` | `hasTriangleCost_tateTwist` | 1 | lemma | `New/Selmer/TateTwistSteps.lean:28` | Assume `IsPrimeTriangle`. |

## Weyl element (swap) (23)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `Filling.coe_swapElem_mul` | `Filling.coe_weylElem_mul` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:542` |  |
| `Filling.frameDisc_swapElem_mul` | `Filling.frameDisc_weylElem_mul` | 1 | lemma | `New/Filling/StableCells.lean:88` | For σ in the unitary group of the middle space, t = h(z, σz) and d the product of the first ϱ units of p, `frameDisc` N of Z(w_p σ) is d d̄ (t t̄ − N²); |
| `Filling.framePairingMatrix_swapElem_mul` | `Filling.frameGram_weylElem_mul` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:546` |  |
| `Filling.ratToInf_swapElem_mul` | `Filling.ratToInf_weylElem_mul` | 1 | lemma | `New/Filling/GlobalToLocal.lean:68` |  |
| `Level.lintegral_swapRatio_mul` | `Level.lintegral_weylRatio_mul` | 1 | lemma | `New/RealPlace/LevelGauge.lean:144` | For j ≤ ϱ and measurable Φ ≥ 0, ∫ Φ(w_q⁻¹w_p x) dθ(x) = ∏_{a=1}^{j} md(p_a/q_a)^{\|κ\|+2(ϱ−a+1)} ∫ Φ dθ, where θ = θ_{ϱ+1} ∗ ⋯ ∗ θ₀ and w_p, w_q have length j. |
| `Place.swapLaw` | `Place.weylLaw` | 1 | abbrev | `Lib/DiscreteSeries/Bruhat/BigCell.lean:250` | The law of w_l(c)⁻¹, w_l(c) the Weyl element of floor l, when c in A has the measure md(c)^{d_l} dc, d_l = \|κ\| + 1 + 2(ϱ − l − 1). |
| `coe_swapRatio` | `coe_weylRatio` | 1 | lemma | `New/RealPlace/Size.lean:31` |  |
| `commute_swapElem` | `commute_weylElem` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:217` |  |
| `commute_swapOn` | `commute_weylOn` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:204` |  |
| `continuous_swapElem` | `continuous_weylElem` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:332` |  |
| `floorSwap` | `floorWeyl` | 1 | def | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:59` | The Weyl element w_l(c): |
| `floorSwap_mem_floorGroup` | `floorWeyl_mem_floorGroup` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:202` |  |
| `framePairingMatrix_floorSwap` | `frameGram_floorWeyl` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:232` |  |
| `measurable_floorSwap` | `measurable_floorWeyl` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:339` | For a place A and any l, the map from A to the unitary group sending c to the Weyl element w_l(c) (`floorSwap`) is measurable. |
| `swapElem` | `weylElem` | 1 | def | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:55` | The Weyl element w_p of length l: |
| `swapElem_mul_left_comm` | `weylElem_mul_left_comm` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:221` |  |
| `swapElem_star` | `weylElem_star` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:219` |  |
| `swapElem_succ` | `weylElem_succ` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:211` |  |
| `swapElem_update` | `weylElem_update` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:214` |  |
| `swapElem_zero` | `weylElem_zero` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:209` |  |
| `swapOn` | `weylOn` | 1 | def | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:46` | The isometry e ↦ ce*, e* ↦ e/c̄, c = p(a), on the hyperbolic pair of each floor a < ϱ satisfying P with p(a) a unit; |
| `swapRatio` | `weylRatio` | 1 | def | `New/RealPlace/Size.lean:29` | The element w_q⁻¹w_p of the unitary group of V over A, for the Weyl elements w_p, w_q of length j. |
| `swapRatio_inv` | `weylRatio_inv` | 1 | lemma | `New/RealPlace/Size.lean:36` |  |

## Weyl representation (66)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `Data.Pair.highestWeightRepGauge_pointKernel_le_one` | `Data.Pair.weylGauge_pointKernel_le_one` | 1 | lemma | `New/Exchange/TriangleLevelExponent.lean:77` | If the prime l is coprime to the norm of every place in Q(ϑ), then `Data.Pair.denomBound` times the jet `Data.Pair.pointKernel` at (g, h) is integral at h: |
| `Data.highestWeightRepNormSq_Bmu_le` | `Data.weylNormSq_Bmu_le` | 1 | lemma | `New/Columns/LocalStatement.lean:204` | Size bound. |
| `Data.highestWeightRepNormSq_linePolyCoords_le` | `Data.weylNormSq_linePolyCoords_le` | 1 | lemma | `New/Rows/LineCoordinates.lean:199` | For 1 ≤ j ≤ m, specialising the coordinates `Data.linePolyCoords` by z and φ: |
| `Data.highestWeightRepNormSq_restrictToY_le` | `Data.weylNormSq_restrictToY_le` | 1 | lemma | `New/Seesaw/LiftCharacters.lean:41` |  |
| `DividedSplitting.highestWeightRepGauge_cartanProduct_le` | `DividedSplitting.weylGauge_cartanProduct_le` | 1 | lemma | `New/Rows/CartanIntegrality.lean:56` | Let L be glued for s and M ≠ 0 an integer in the ideal of the chosen places. |
| `DividedSplitting.norm_schur_inv_cols_le_highestWeightRepGauge` | `DividedSplitting.norm_schur_inv_cols_le_weylGauge` | 1 | lemma | `New/Rows/CartanIntegrality.lean:29` | Let 0 ≠ M ∈ 𝔐, the modulus at the places `O.chosenPlace`, `HasColumnsBelow` n l κ, g⁻¹·inc f = inc f·h⁻¹, and ϖ·(f-columns of `L.reducedInverse`)·K vanish off columns S f |
| `IsHCParam.pairingMatrixForm_conjWeylRep_eq_dsCoeff` | `IsHCParam.gramForm_conjWeylRep_eq_dsCoeff` | 1 | lemma | `Lib/Adelic/CuspForms/WeightParameter.lean:61` | If l is twice the Harish-Chandra parameter of (κ, e), the matrix coefficient ⟨v⁺, ρ(x)v⁺⟩ of ρ = `conjWeylRep` on the product of compact groups U(n), at v⁺ = `highestVect |
| `PolyRep.cm_mulVec_highestWeightRepEval` | `PolyRep.cm_mulVec_weylEval` | 1 | lemma | `Lib/GLn/Branching/BranchingVector.lean:87` | Over any commutative ring, the matrix of coordinates of the products of basis minor products for κ and κ' sends the evaluation vector ev_y for κ + κ' to the tensor produc |
| `PolyRep.coe_highestWeightRepNormSq` | `PolyRep.coe_weylNormSq` | 1 | lemma | `Lib/GLn/Branching/BranchingVector.lean:53` |  |
| `PolyRep.eval_highestWeightRepKernel_permArray` | `PolyRep.eval_weylKernel_permArray` | 1 | lemma | `Lib/GLn/SchurModule/Hook.lean:59` |  |
| `PolyRep.exists_int_branching_of_highestWeightRepKernel` | `PolyRep.exists_int_branching_of_weylKernel` | 1 | lemma | `Lib/GLn/Branching/Branching.lean:175` | If c·K_{γ(·+1)}·K_{κ'} = `toPoly` η, η integral of type κ₀ (kernels `highestWeightRepKernel` at the cyclic shift and at 1), some integer matrix B has BᵀG·ev₁ = coordinate |
| `PolyRep.exists_smul_highestWeightRepKernel_mul_eq_toPoly` | `PolyRep.exists_smul_weylKernel_mul_eq_toPoly` | 1 | lemma | `Lib/GLn/Branching/BranchingVector.lean:165` | Let κ₀(h) = κ'(h)+γ(h) for 0<h<\|n_τ\|, κ'(i) = 0 for i<q, and f number the rows with `rowPos` ≤ f+1. |
| `PolyRep.ext_highestWeightRepEval` | `PolyRep.ext_weylEval` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:33` | Over an infinite domain R, two linear maps L, L' from coordinate vectors of weight κ to a free module are equal if D(y)L(ev_y) = D(y)L'(ev_y) for all arrays y, where D =  |
| `PolyRep.ext_schur_highestWeightRepEval` | `PolyRep.ext_schur_weylEval` | 1 | lemma | `Lib/GLn/Branching/Branching.lean:30` | Over a field K of characteristic zero, two linear maps on coordinate vectors of weight κ that agree on all S_κ(g)ev, g in ∏_τ GL(n_τ,K), with ev the evaluation vector at  |
| `PolyRep.highestWeightRepKernel_borelMul` | `PolyRep.weylKernel_borelMul` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:55` |  |
| `PolyRep.highestWeightRepKernel_symm` | `PolyRep.weylKernel_symm` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:52` | The kernel K(x, y) = f(yᵀx) of `highestWeightRepKernel` is symmetric: |
| `PolyRep.highestWeightRepNormSq_highestWeightRepEval_permArray` | `PolyRep.weylNormSq_weylEval_permArray` | 1 | lemma | `Lib/GLn/Branching/BranchingVector.lean:61` | For bijections e_τ from the rows n_τ onto {0, …, \|n_τ\| − 1}, the evaluation vector at the permutation array `permArray` of e has squared norm 1 for the Gram form `highest |
| `PolyRep.highestWeightRepPairingMatrix_eq_submatrix` | `PolyRep.weylGram_eq_submatrix` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:105` | The Gram matrix `highestWeightRepPairingMatrix` does not depend on the labelling of the places: |
| `PolyRep.map_highestWeightRepKernel` | `PolyRep.map_weylKernel` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:42` |  |
| `PolyRep.nablaCombination_highestWeightRepPairingMatrixOver_mulVec` | `PolyRep.nablaCombination_weylGramOver_mulVec` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:66` |  |
| `PolyRep.rowSubst_highestWeightRepKernel_permArray` | `PolyRep.rowSubst_weylKernel_permArray` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:77` |  |
| `PolyRep.schur_conjTranspose_highestWeightRepPairingMatrix_schur` | `PolyRep.schur_conjTranspose_weylGram_schur` | 1 | lemma | `Lib/Adelic/CuspForms/DeltaForms.lean:35` | If the sizes fit κ (`FitsRanks`), then for complex n'_τ×n_τ matrices w_τ, z_τ: |
| `PolyRep.star_highestWeightRepEval` | `PolyRep.star_weylEval` | 1 | lemma | `Lib/GLn/Branching/BranchingVector.lean:55` |  |
| `conjHighestWeightMatrix` | `conjWeylMatrix` | 1 | abbrev | `Lib/GLn/SchurModule/WeightRepBasic.lean:20` | The matrix representation of the product over places of the unitary groups of the diagonal form of signs s: |
| `highestWeightRep` | `weylRep` | 1 | def | `Lib/GLn/SchurModule/RationalRep.lean:11` | The monoid homomorphism from ∏_τ GL(n_τ,R) to square matrices sending g to ∏_τ det(g_τ)^{e_τ} times the Schur matrix of g, for integers e_τ. |
| `highestWeightRepDimensionPoly` | `weylDimensionPoly` | 1 | def | `Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean:48` | For l = 2λ, the product of λ_i − λ_j over all pairs of indices with λ_j < λ_i, divided by ∏_{i<n} i!. |
| `highestWeightRepEval` | `weylEval` | 1 | def | `Lib/General/Algebra/ZerosCostDegree.lean:203` | For an array y over R, the vector whose i-th entry is the value b_i(y) of the basis minor product at y. |
| `highestWeightRepGauge` | `weylGauge` | 1 | def | `Lib/GLn/SchurModule/WeightRepBasic.lean:81` | The gauge of ξ at g: |
| `highestWeightRepGauge_classSum_le_one` | `weylGauge_classSum_le_one` | 1 | lemma | `Lib/Adelic/Hecke/ClassSumBounds.lean:12` |  |
| `highestWeightRepGauge_deltaForm_le` | `weylGauge_deltaForm_le` | 1 | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:104` | For K inside the stabiliser of the standard lattice and χ with values of finite order, the delta form attached to χ, x, v has, at every point g, gauge at ι at most the ga |
| `highestWeightRepGauge_embFin` | `weylGauge_embFin` | 1 | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:28` |  |
| `highestWeightRepGauge_le_one_iff` | `weylGauge_le_one_iff` | 1 | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:44` |  |
| `highestWeightRepGauge_le_one_of_integralAbove` | `weylGauge_le_one_of_integralAbove` | 1 | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:66` |  |
| `highestWeightRepGauge_mul` | `weylGauge_mul` | 1 | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:34` | The gauge of ξ at g is unchanged when g is multiplied on the right by an element k integral above p. |
| `highestWeightRepGauge_smul` | `weylGauge_smul` | 1 | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:41` |  |
| `highestWeightRepGauge_sum_le` | `weylGauge_sum_le` | 1 | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:48` |  |
| `highestWeightRepKernel` | `weylKernel` | 1 | def | `Lib/General/Algebra/ZerosCostDegree.lean:190` | For an array y over R, the polynomial x ↦ f(yᵀx), taken blockwise with the first \|n_τ\| columns of y, f the product of leading minors `highestPoly`. |
| `highestWeightRepKernel_mem_nablaFam` | `weylKernel_mem_nablaFam` | 1 | lemma | `Lib/GLn/SchurModule/Hook.lean:56` |  |
| `highestWeightRepNormSq` | `weylNormSq` | 1 | def | `Lib/GLn/Branching/BranchingVector.lean:21` | For a complex coordinate vector ξ, the real part of ξ* G ξ, where G is the integer Gram matrix. |
| `highestWeightRepNormSq_cartanProduct` | `weylNormSq_cartanProduct` | 1 | lemma | `Lib/GLn/Dual/ClassSum.lean:77` |  |
| `highestWeightRepNormSq_comp_smul` | `weylNormSq_comp_smul` | 1 | lemma | `Lib/GLn/Branching/BranchingVector.lean:29` |  |
| `highestWeightRepNormSq_deltaForm_le` | `weylNormSq_deltaForm_le` | 1 | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:116` | For a level K with a character χ whose values have finite order and σ ∈ Aut ℂ, the value at any g of the delta form δ_x(v) on U(I_n) satisfies ‖σ δ_x(v)(g)‖² ≤ \|Aut(x)\|²· |
| `highestWeightRepNormSq_le_mul_of_toPoly_eq` | `weylNormSq_le_mul_of_toPoly_eq` | 1 | lemma | `Lib/GLn/Branching/BranchingVector.lean:126` | If the polynomial attached by the Gram matrix to the complex vector ζ of weight κ+κ' is the product of those attached to ξ (weight κ) and η (weight κ'), then ‖ζ‖² ≤ ‖ξ‖²‖ |
| `highestWeightRepNormSq_nonneg` | `weylNormSq_nonneg` | 1 | lemma | `Lib/GLn/Branching/BranchingVector.lean:22` |  |
| `highestWeightRepNormSq_schur_le` | `weylNormSq_schur_le` | 1 | lemma | `Lib/Adelic/CuspForms/DeltaForms.lean:45` | If the sizes fit κ (`FitsRanks`), there are reals ρ_{τ,i} ≥ 0 with ∑_{i<\|n_τ\|} ρ_{τ,i} ≤ ∑_{a,b}\|z_τ(a,b)\|² and ‖S_κ(z)ξ‖² ≤ ∏_τ∏_{i<\|n_τ\|} ρ_{τ,i}^{λ(τ,i)}·‖ξ‖² for all  |
| `highestWeightRepNormSq_smul` | `weylNormSq_smul` | 1 | lemma | `Lib/GLn/Branching/BranchingVector.lean:25` |  |
| `highestWeightRepPairingMatrix` | `weylGram` | 1 | def | `Lib/General/Algebra/ZerosCostDegree.lean:194` | The Gram matrix: |
| `highestWeightRepPairingMatrixOver` | `weylGramOver` | 1 | abbrev | `Lib/General/Algebra/ZerosCostDegree.lean:218` | The integer Gram matrix `highestWeightRepPairingMatrix` of Weyl's lattice for the ranks n and column counts κ, with its entries mapped to the ring R. |
| `highestWeightRepPairingMatrix_isSymm` | `weylGram_isSymm` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:159` | The integer Gram matrix of the kernel f(yᵀx) in the basis of minor products is symmetric. |
| `highestWeightRepPairingMatrix_mul_fockPairing` | `weylGram_mul_fockPairing` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:167` | The integer Gram matrix times the matrix of Fock pairings ⟨b_i,b_j⟩ of the basis minor products equals the hook number times the identity matrix. |
| `highestWeightRepPairingMatrix_mul_schur` | `weylGram_mul_schur` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:174` | Over a domain of characteristic zero, for square matrices g_τ, G·S_κ(g) = S_κ(gᵀ)ᵀ·G with G the Gram matrix: |
| `highestWeightRepPairingMatrix_posDef` | `weylGram_posDef` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:182` | The integer Gram matrix, viewed as a complex matrix, is positive definite. |
| `highestWeightRep_cartanProduct` | `weylRep_cartanProduct` | 1 | lemma | `Lib/GLn/Dual/ClassSum.lean:72` |  |
| `highestWeightRep_coeff_eq_prod_weightMinors` | `weylRep_coeff_eq_prod_weightMinors` | 1 | lemma | `Lib/GLn/SchurModule/SchurOrthogonality.lean:76` | Let v be the evaluation vector of weight κ at the permutation matrices of orderings p_τ. |
| `highestWeightRep_entry_mem` | `weylRep_entry_mem` | 1 | lemma | `Lib/GLn/SchurModule/WeightRepBasic.lean:98` |  |
| `highestWeightRep_map` | `weylRep_map` | 1 | lemma | `Lib/GLn/SchurModule/WeightRepBasic.lean:95` |  |
| `map_nablaBasis_eq_mul_highestWeightRepEval` | `map_nablaBasis_eq_mul_weylEval` | 1 | lemma | `Lib/GLn/SchurModule/Hook.lean:65` | Let w be the permutation matrix of the row numbering e, φ a linear form, b_i a basis product. |
| `mem_uniformClosure_highestWeightRep_coeff` | `mem_uniformClosure_weylRep_coeff` | 1 | lemma | `Lib/GaloisRep/WeightCongruence/WeightCongruence.lean:80` | Let k ⊃ ℚ_l be algebraically closed and ultrametric, X compact, z: |
| `pairingMatrixForm_conjWeylRep` | `gramForm_conjWeylRep` | 1 | lemma | `Lib/GLn/SchurModule/WeightRepBasic.lean:112` | The Gram pairing on coordinate vectors of weight κ is invariant under the product of the compact groups U(n), acting in weight (κ, e). |
| `schur_mulVec_highestWeightRepEval` | `schur_mulVec_weylEval` | 1 | lemma | `Lib/GLn/SchurModule/Hook.lean:47` | If the sizes fit κ (`FitsRanks`), then ∏_τ det(y_τ)^{d_τ} · S_κ(z) ev_y = ev_{zy}, where ev is the evaluation vector, y_τ the first \|n_τ\| columns of block τ, and d_τ is g |
| `schur_mulVec_highestWeightRepEval_of_detExp_zero` | `schur_mulVec_weylEval_of_detExp_zero` | 1 | lemma | `Lib/GLn/SchurModule/Hook.lean:52` |  |
| `sqrt_highestWeightRepNormSq_classSum_le` | `sqrt_weylNormSq_classSum_le` | 1 | lemma | `Lib/Adelic/Hecke/ClassSumBounds.lean:19` |  |
| `sqrt_highestWeightRepNormSq_le_of_dual` | `sqrt_weylNormSq_le_of_dual` | 1 | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:75` | Duality for the Gram norm, σ an automorphism of ℂ: |
| `sqrt_highestWeightRepNormSq_sum_le` | `sqrt_weylNormSq_sum_le` | 1 | lemma | `Lib/Adelic/CuspForms/ClassReps.lean:82` |  |
| `toPoly_highestWeightRepEval` | `toPoly_weylEval` | 1 | lemma | `Lib/GLn/SchurModule/Gram.lean:95` | The polynomial attached by the Gram matrix to the evaluation vector ev_y is the kernel x ↦ f(yᵀx), f the highest weight product of leading minors. |
| `trace_highestWeightRep` | `trace_weylRep` | 1 | lemma | `Lib/DiscreteSeries/Character/WeylTrace.lean:23` | Weyl's character formula: |

## Kummer chart (262)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `Lift.RootTowerChart` | `Lift.KummerChart` | 1 | class | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:150` | A Kummer chart: |
| `Lift.RootTowerChart.Coeffs` | `Lift.KummerChart.Coeffs` | 1 | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:174` | A coefficient ring for the Kummer chart k: |
| `Lift.RootTowerChart.Coeffs.O` | `Lift.KummerChart.Coeffs.O` | 1 | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:174` | A coefficient ring for the Kummer chart k: |
| `Lift.RootTowerChart.Coeffs.algebraZp` | `Lift.KummerChart.Coeffs.algebraZp` | 1 | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:174` | A coefficient ring for the Kummer chart k: |
| `Lift.RootTowerChart.Coeffs.commRing` | `Lift.KummerChart.Coeffs.commRing` | 1 | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:174` | A coefficient ring for the Kummer chart k: |
| `Lift.RootTowerChart.Coeffs.ζ` | `Lift.KummerChart.Coeffs.ζ` | 1 |  | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:175` |  |
| `Lift.RootTowerChart.IsUnramified` | `Lift.KummerChart.IsUnramified` | 1 | def | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:166` | The Kummer chart is unramified: |
| `Lift.RootTowerChart.JumpLattice` | `Lift.KummerChart.JumpLattice` | 1 | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:183` | A lattice Y, crystalline over Γ', with finite sets U_i of integers containing its jumps at every embedding γ of O with γ(ζ) = θ(ω(i)), for each letter i. |
| `Lift.RootTowerChart.JumpLattice.Ambient` | `Lift.KummerChart.JumpLattice.Ambient` | 1 | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:202` | The module W(C^♭)⊗L for the lattice underlying L. |
| `Lift.RootTowerChart.JumpLattice.Functional` | `Lift.KummerChart.JumpLattice.Functional` | 1 | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:213` | The type of A_inf-linear maps from W(C^♭) ⊗ L to B_dR. |
| `Lift.RootTowerChart.JumpLattice.Hom` | `Lift.KummerChart.JumpLattice.Hom` | 1 | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:259` | A Γ-equivariant O-linear map L → L' between lattices with the same element ζ. |
| `Lift.RootTowerChart.JumpLattice.Hom.comp_wittMap_mem_forms` | `Lift.KummerChart.JumpLattice.Hom.comp_wittMap_mem_forms` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:35` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.map_coordRetract` | `Lift.KummerChart.JumpLattice.Hom.map_coordRetract` | 1 | lemma | `New/Lift/ExponentLattices.lean:234` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.map_mem_kisinAinf` | `Lift.KummerChart.JumpLattice.Hom.map_mem_kisinAinf` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:38` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.map_mem_withExponents` | `Lift.KummerChart.JumpLattice.Hom.map_mem_withExponents` | 1 | lemma | `New/Lift/ExponentLattices.lean:139` | Let F: |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap` | `Lift.KummerChart.JumpLattice.Hom.wittMap` | 1 | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:263` | For an equivariant map F : |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap_letterProj` | `Lift.KummerChart.JumpLattice.Hom.wittMap_letterProj` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:54` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap_mem_frobKisinAinf` | `Lift.KummerChart.JumpLattice.Hom.wittMap_mem_frobKisinAinf` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:42` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap_mem_kisinLoc` | `Lift.KummerChart.JumpLattice.Hom.wittMap_mem_kisinLoc` | 1 | lemma | `New/Lift/ExponentLattices.lean:113` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap_mem_kisinLocAinf` | `Lift.KummerChart.JumpLattice.Hom.wittMap_mem_kisinLocAinf` | 1 | lemma | `New/Lift/ExponentLattices.lean:110` |  |
| `Lift.RootTowerChart.JumpLattice.Hom.wittMap_smul` | `Lift.KummerChart.JumpLattice.Hom.wittMap_smul` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:29` |  |
| `Lift.RootTowerChart.JumpLattice.S_smul` | `Lift.KummerChart.JumpLattice.S_smul` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:52` |  |
| `Lift.RootTowerChart.JumpLattice.U` | `Lift.KummerChart.JumpLattice.U` | 1 |  | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:184` |  |
| `Lift.RootTowerChart.JumpLattice.ainfLattice` | `Lift.KummerChart.JumpLattice.ainfLattice` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:210` | The A_inf-submodule of W(C^♭) ⊗ L spanned by the elements 1 ⊗ y, y in L. |
| `Lift.RootTowerChart.JumpLattice.ainfLattice_eq_span_basis` | `Lift.KummerChart.JumpLattice.ainfLattice_eq_span_basis` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:98` |  |
| `Lift.RootTowerChart.JumpLattice.apply_eq_of_mem_fracSpan` | `Lift.KummerChart.JumpLattice.apply_eq_of_mem_fracSpan` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:101` |  |
| `Lift.RootTowerChart.JumpLattice.basisValues` | `Lift.KummerChart.JumpLattice.basisValues` | 1 | def | `Lib/PadicHodge/WachGamma/Letters.lean:95` | The B_dR-linear map sending μ: |
| `Lift.RootTowerChart.JumpLattice.coeff_mem_constantsModE` | `Lift.KummerChart.JumpLattice.coeff_mem_constantsModE` | 1 | lemma | `New/Lift/LongGap.lean:424` | Let l > 0, s = w(s) + E·t(s) on S, w(s) ∈ Λ. |
| `Lift.RootTowerChart.JumpLattice.comp_letterProj_mem_forms` | `Lift.KummerChart.JumpLattice.comp_letterProj_mem_forms` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:132` |  |
| `Lift.RootTowerChart.JumpLattice.conjForm` | `Lift.KummerChart.JumpLattice.conjForm` | 1 | def | `Lib/PadicHodge/WachGamma/Letters.lean:109` | The conjugate of an A_inf-linear map μ: |
| `Lift.RootTowerChart.JumpLattice.conjForm_apply` | `Lift.KummerChart.JumpLattice.conjForm_apply` | 1 | def | `Lib/PadicHodge/WachGamma/Letters.lean:109` | The conjugate of an A_inf-linear map μ: |
| `Lift.RootTowerChart.JumpLattice.conjForm_mem_forms` | `Lift.KummerChart.JumpLattice.conjForm_mem_forms` | 1 | lemma | `Lib/PadicHodge/WachGamma/GaloisOnFrames.lean:26` |  |
| `Lift.RootTowerChart.JumpLattice.constantsModE` | `Lift.KummerChart.JumpLattice.constantsModE` | 1 | def | `New/Lift/LongGap.lean:415` | The Z_p-module of x in `Lift.RootTowerChart.JumpLattice.locLetterPart` l i such that every gx − x, g in Γ', has at i the standard exponents of level l raised by A at E. |
| `Lift.RootTowerChart.JumpLattice.coordRetract` | `Lift.KummerChart.JumpLattice.coordRetract` | 1 | def | `New/Lift/ExponentLattices.lean:225` | A chosen S-linear map A_inf·𝒩 → 𝒩 sending a·x to λ₀(a)·x for a in A_inf and x in 𝒩, where λ₀: |
| `Lift.RootTowerChart.JumpLattice.coordRetract_mem_withExponents` | `Lift.KummerChart.JumpLattice.coordRetract_mem_withExponents` | 1 | lemma | `New/Lift/HodgeExpansion.lean:127` |  |
| `Lift.RootTowerChart.JumpLattice.coordRetract_of_mem_kisinLoc` | `Lift.KummerChart.JumpLattice.coordRetract_of_mem_kisinLoc` | 1 | lemma | `New/Lift/ExponentLattices.lean:231` |  |
| `Lift.RootTowerChart.JumpLattice.coordRetract_sum` | `Lift.KummerChart.JumpLattice.coordRetract_sum` | 1 | lemma | `New/Lift/ExponentLattices.lean:227` |  |
| `Lift.RootTowerChart.JumpLattice.cost_le_of_isUnramified` | `Lift.KummerChart.JumpLattice.cost_le_of_isUnramified` | 1 | lemma | `New/Lift/HodgeExpansion.lean:30` |  |
| `Lift.RootTowerChart.JumpLattice.crysForms` | `Lift.KummerChart.JumpLattice.crysForms` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:234` | The invariant functionals μ (`Lift.RootTowerChart.JumpLattice.forms`) whose restriction to 1 ⊗ L comes from a Z_p-linear map of L into the crystalline period ring B. |
| `Lift.RootTowerChart.JumpLattice.embJumps` | `Lift.KummerChart.JumpLattice.embJumps` | 1 |  | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:184` |  |
| `Lift.RootTowerChart.JumpLattice.embJumps_subset` | `Lift.KummerChart.JumpLattice.embJumps_subset` | 1 |  | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:188` |  |
| `Lift.RootTowerChart.JumpLattice.equivariant_iff_basisValues` | `Lift.KummerChart.JumpLattice.equivariant_iff_basisValues` | 1 | lemma | `Lib/PadicHodge/WachKisin/FrameTheorem.lean:31` |  |
| `Lift.RootTowerChart.JumpLattice.exists_comb_of_jumpMultiplicity_le` | `Lift.KummerChart.JumpLattice.exists_comb_of_jumpMultiplicity_le` | 1 | lemma | `New/Lift/LongGap.lean:361` | Unramified chart: |
| `Lift.RootTowerChart.JumpLattice.exists_coordRetract` | `Lift.KummerChart.JumpLattice.exists_coordRetract` | 1 | lemma | `New/Lift/ExponentLattices.lean:216` |  |
| `Lift.RootTowerChart.JumpLattice.exists_functional_extend` | `Lift.KummerChart.JumpLattice.exists_functional_extend` | 1 | lemma | `Lib/PadicHodge/WachKisin/FrameTheorem.lean:18` |  |
| `Lift.RootTowerChart.JumpLattice.exists_reaches_depth_succ` | `Lift.KummerChart.JumpLattice.exists_reaches_depth_succ` | 1 | lemma | `New/Lift/HodgeExpansion.lean:54` | For all a, n there are t_1, …, t_m in Γ' and υ in A_inf such that, for x in 𝒩 and forms μ, if μ(φ^{−a}x) is in K' modulo t^n, then μφ^{−a} of p^c x + υΣ(t_l − 1)x/(zτ) is |
| `Lift.RootTowerChart.JumpLattice.exists_span_formsOfType_mod_pred` | `Lift.KummerChart.JumpLattice.exists_span_formsOfType_mod_pred` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:152` | Let O be a domain and L potentially crystalline. |
| `Lift.RootTowerChart.JumpLattice.finrank_wittFq` | `Lift.KummerChart.JumpLattice.finrank_wittFq` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:86` |  |
| `Lift.RootTowerChart.JumpLattice.form_gal_smul` | `Lift.KummerChart.JumpLattice.form_gal_smul` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:112` |  |
| `Lift.RootTowerChart.JumpLattice.forms` | `Lift.KummerChart.JumpLattice.forms` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:217` | The set of A_inf-linear maps μ: |
| `Lift.RootTowerChart.JumpLattice.formsOfType` | `Lift.KummerChart.JumpLattice.formsOfType` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:283` | The A_inf-linear μ: |
| `Lift.RootTowerChart.JumpLattice.formsOfType_subset_pred_of_notMem` | `Lift.KummerChart.JumpLattice.formsOfType_subset_pred_of_notMem` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:180` | If n is not in the set U_i of allowed jumps, every invariant form with pole order at most n on the part of L at the letter i has pole order at most n − 1 there. |
| `Lift.RootTowerChart.JumpLattice.fracSpan` | `Lift.KummerChart.JumpLattice.fracSpan` | 1 | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:291` | The x in W(C^♭) ⊗ L that some non-zero element of A_inf multiplies into the A_inf-span of 1 ⊗ L. |
| `Lift.RootTowerChart.JumpLattice.frame_theorem` | `Lift.KummerChart.JumpLattice.frame_theorem` | 1 | lemma | `Lib/PadicHodge/WachKisin/FrameTheorem.lean:52` | Frame theorem, h the least bound of \|jumps\|: |
| `Lift.RootTowerChart.JumpLattice.frobEUnit_pow_smul` | `Lift.KummerChart.JumpLattice.frobEUnit_pow_smul` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:83` |  |
| `Lift.RootTowerChart.JumpLattice.frobEUnit_smul` | `Lift.KummerChart.JumpLattice.frobEUnit_smul` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:92` |  |
| `Lift.RootTowerChart.JumpLattice.frobEUnit_zpow_mem_withExponents` | `Lift.KummerChart.JumpLattice.frobEUnit_zpow_mem_withExponents` | 1 | lemma | `New/Lift/ExponentLattices.lean:155` | If x has exponents c at the letter i (`Lift.RootTowerChart.JumpLattice.withExponents`), then (φ^b E)^m·x, m an integer, has any exponents c' with c'(a,u) ≤ c(a,u) + m for |
| `Lift.RootTowerChart.JumpLattice.frobEUnit_zpow_smul_mem_kisinLoc` | `Lift.KummerChart.JumpLattice.frobEUnit_zpow_smul_mem_kisinLoc` | 1 | lemma | `New/Lift/ExponentLattices.lean:104` |  |
| `Lift.RootTowerChart.JumpLattice.frobE_smul_mem_kisinLocAinf_iff` | `Lift.KummerChart.JumpLattice.frobE_smul_mem_kisinLocAinf_iff` | 1 | lemma | `New/Lift/ExponentLattices.lean:101` |  |
| `Lift.RootTowerChart.JumpLattice.frobExponent` | `Lift.KummerChart.JumpLattice.frobExponent` | 1 | abbrev | `New/Lift/HodgeExpansion.lean:96` | The family of exponents c shifted by l levels: |
| `Lift.RootTowerChart.JumpLattice.frobGroup_smul_smul` | `Lift.KummerChart.JumpLattice.frobGroup_smul_smul` | 1 | lemma | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:219` |  |
| `Lift.RootTowerChart.JumpLattice.frobKisinAinf` | `Lift.KummerChart.JumpLattice.frobKisinAinf` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:248` | The A_inf-submodule φ^l(M) of W(C^♭) ⊗ L: |
| `Lift.RootTowerChart.JumpLattice.frobKisinAinf_zero` | `Lift.KummerChart.JumpLattice.frobKisinAinf_zero` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:82` |  |
| `Lift.RootTowerChart.JumpLattice.galMonoid_smul_localFieldOf` | `Lift.KummerChart.JumpLattice.galMonoid_smul_localFieldOf` | 1 | lemma | `New/Lift/HodgeExpansion.lean:48` |  |
| `Lift.RootTowerChart.JumpLattice.gal_smul_letterProj` | `Lift.KummerChart.JumpLattice.gal_smul_letterProj` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:61` |  |
| `Lift.RootTowerChart.JumpLattice.gal_smul_mem_kisinLocAinf` | `Lift.KummerChart.JumpLattice.gal_smul_mem_kisinLocAinf` | 1 | lemma | `New/Lift/ExponentLattices.lean:116` |  |
| `Lift.RootTowerChart.JumpLattice.gal_smul_mem_letterPart` | `Lift.KummerChart.JumpLattice.gal_smul_mem_letterPart` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:75` |  |
| `Lift.RootTowerChart.JumpLattice.improvedExponent` | `Lift.KummerChart.JumpLattice.improvedExponent` | 1 | abbrev | `New/Lift/HodgeExpansion.lean:35` | The exponents hi(a, u) where lo(a, u) > 0 and min(hi(a, u), 0) elsewhere; |
| `Lift.RootTowerChart.JumpLattice.inClass` | `Lift.KummerChart.JumpLattice.inClass` | 1 |  | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:186` |  |
| `Lift.RootTowerChart.JumpLattice.inr_smul` | `Lift.KummerChart.JumpLattice.inr_smul` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:106` |  |
| `Lift.RootTowerChart.JumpLattice.instIsTorsionFreeAinfAmbient` | `Lift.KummerChart.JumpLattice.instIsTorsionFreeAinfAmbient` | 1 | instance | `Lib/PadicHodge/WachKisin/FrameTheorem.lean:44` |  |
| `Lift.RootTowerChart.JumpLattice.instModulePadicIntSubmoduleElemSubtypeAinfMemSubalgebraWittFqFSAmbientKisinLoc_new` | `Lift.KummerChart.JumpLattice.instModulePadicIntSubmoduleElemSubtypeAinfMemSubalgebraWittFqFSAmbientKisinLoc_new` | 1 | instance | `New/Lift/HodgeExpansion.lean:19` |  |
| `Lift.RootTowerChart.JumpLattice.invariantsMod` | `Lift.KummerChart.JumpLattice.invariantsMod` | 1 | def | `New/Lift/HodgeExpansion.lean:27` | The Z_p-module of the x in W(C^♭) ⊗ L that are invariant modulo Q: |
| `Lift.RootTowerChart.JumpLattice.jumpBound` | `Lift.KummerChart.JumpLattice.jumpBound` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:295` | The least natural number a such that all Hodge–Tate jumps of L, as a Z_p-representation of Γ', lie in [−a, a]; |
| `Lift.RootTowerChart.JumpLattice.jumpMultiplicity` | `Lift.KummerChart.JumpLattice.jumpMultiplicity` | 1 | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:287` | The total multiplicity of the Hodge–Tate jump u of L over all embeddings γ of O in ℂ_p above the letter i, that is, with γ(ζ) = θ(ω(i)). |
| `Lift.RootTowerChart.JumpLattice.kisinAinf` | `Lift.KummerChart.JumpLattice.kisinAinf` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:229` | The A_inf-module of the x in A_inf[1/τ] ⊗ L with μ(φ^n x) in B_dR^+ for all n ≥ 1 and all μ in `Lift.RootTowerChart.JumpLattice.forms`. |
| `Lift.RootTowerChart.JumpLattice.kisinAinf_le_fracSpan` | `Lift.KummerChart.JumpLattice.kisinAinf_le_fracSpan` | 1 | lemma | `Lib/PadicHodge/WachKisin/FrameTheorem.lean:41` |  |
| `Lift.RootTowerChart.JumpLattice.kisinLoc` | `Lift.KummerChart.JumpLattice.kisinLoc` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:256` | The Kisin module N with all φ^a E inverted: |
| `Lift.RootTowerChart.JumpLattice.kisinLocAinf` | `Lift.KummerChart.JumpLattice.kisinLocAinf` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:252` | The module M = `Lift.RootTowerChart.JumpLattice.kisinAinf` with all φ^a E inverted: |
| `Lift.RootTowerChart.JumpLattice.kisinLocAinf_le_fracSpan` | `Lift.KummerChart.JumpLattice.kisinLocAinf_le_fracSpan` | 1 | lemma | `New/Lift/ExponentLattices.lean:163` |  |
| `Lift.RootTowerChart.JumpLattice.kisinModule` | `Lift.KummerChart.JumpLattice.kisinModule` | 1 | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:244` | The Kisin module of L: |
| `Lift.RootTowerChart.JumpLattice.letterOp` | `Lift.KummerChart.JumpLattice.letterOp` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:271` | The endomorphism ω(i)⁻¹ζ of W(C^♭) ⊗ L, with ζ acting through L and ω(i), the Teichmüller lift of the letter i, as a scalar. |
| `Lift.RootTowerChart.JumpLattice.letterOp_pow_mk` | `Lift.KummerChart.JumpLattice.letterOp_pow_mk` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:45` |  |
| `Lift.RootTowerChart.JumpLattice.letterPart` | `Lift.KummerChart.JumpLattice.letterPart` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:275` | The part of W(C^♭) ⊗ L at the letter i: |
| `Lift.RootTowerChart.JumpLattice.letterProj` | `Lift.KummerChart.JumpLattice.letterProj` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:279` | The endomorphism q⁻¹ Σ_{n<q} (ω(i)⁻¹ζ)^n of W(C^♭) ⊗ L, q = p^f − 1; |
| `Lift.RootTowerChart.JumpLattice.letterProj_mem_constantsModE` | `Lift.KummerChart.JumpLattice.letterProj_mem_constantsModE` | 1 | lemma | `New/Lift/LongGap.lean:447` | For l > 0, let x in φ^l M have form values in the field 𝒦₀ that are Γ'-invariant modulo t^A. |
| `Lift.RootTowerChart.JumpLattice.letterProj_mem_letterPart` | `Lift.KummerChart.JumpLattice.letterProj_mem_letterPart` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:68` |  |
| `Lift.RootTowerChart.JumpLattice.letterProj_mem_of_valueFieldPoints` | `Lift.KummerChart.JumpLattice.letterProj_mem_of_valueFieldPoints` | 1 | lemma | `New/Lift/HodgeExpansion.lean:181` |  |
| `Lift.RootTowerChart.JumpLattice.letterProj_mem_withExponents` | `Lift.KummerChart.JumpLattice.letterProj_mem_withExponents` | 1 | lemma | `New/Lift/HodgeExpansion.lean:176` |  |
| `Lift.RootTowerChart.JumpLattice.letterProj_mk_mem_ainfLattice` | `Lift.KummerChart.JumpLattice.letterProj_mk_mem_ainfLattice` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:129` |  |
| `Lift.RootTowerChart.JumpLattice.locKisinPart` | `Lift.KummerChart.JumpLattice.locKisinPart` | 1 | abbrev | `New/Lift/HodgeExpansion.lean:23` | For an A_inf-submodule Q of W(C^♭)⊗L, the Z_p-submodule of B = `Lift.RootTowerChart.JumpLattice.kisinLoc` of the elements that lie in Q. |
| `Lift.RootTowerChart.JumpLattice.locLetterPart` | `Lift.KummerChart.JumpLattice.locLetterPart` | 1 | abbrev | `New/Lift/ExponentLattices.lean:94` | The S-module of x in `Lift.RootTowerChart.JumpLattice.kisinLoc` at the letter i with the standard exponents of level l: |
| `Lift.RootTowerChart.JumpLattice.mem_letterPart_iff_letterProj` | `Lift.KummerChart.JumpLattice.mem_letterPart_iff_letterProj` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:72` |  |
| `Lift.RootTowerChart.JumpLattice.mem_letterPart_iff_mulZeta` | `Lift.KummerChart.JumpLattice.mem_letterPart_iff_mulZeta` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:49` |  |
| `Lift.RootTowerChart.JumpLattice.mem_tAdicFil_of_tScaled_basis` | `Lift.KummerChart.JumpLattice.mem_hodgeFil_of_hodge_basis` | 1+2 | lemma | `New/Lift/HodgeExpansion.lean:102` | For x in Frac(A_inf) ⊗ L: |
| `Lift.RootTowerChart.JumpLattice.mem_withExponents_of_deep` | `Lift.KummerChart.JumpLattice.mem_withExponents_of_deep` | 1 | lemma | `New/Lift/HodgeExpansion.lean:41` | If x has exponents lo at the letter i (`Lift.RootTowerChart.JumpLattice.withExponents`) and gx − x has exponents hi for all g in Γ', then x has exponents hi(a, u) where l |
| `Lift.RootTowerChart.JumpLattice.mem_withExponents_of_le` | `Lift.KummerChart.JumpLattice.mem_withExponents_of_le` | 1 | lemma | `New/Lift/ExponentLattices.lean:127` |  |
| `Lift.RootTowerChart.JumpLattice.mem_withExponents_of_mem_tAdicFil` | `Lift.KummerChart.JumpLattice.mem_withExponents_of_mem_hodgeFil` | 1+2 | lemma | `New/Lift/ExponentLattices.lean:122` |  |
| `Lift.RootTowerChart.JumpLattice.mem_withExponents_of_smul` | `Lift.KummerChart.JumpLattice.mem_withExponents_of_smul` | 1 | lemma | `New/Lift/ExponentLattices.lean:147` | Saturation: |
| `Lift.RootTowerChart.JumpLattice.mem_withExponents_stdExponent_iff` | `Lift.KummerChart.JumpLattice.mem_withExponents_stdExponent_iff` | 1 | lemma | `New/Lift/HodgeExpansion.lean:148` | An element x of W(C^♭) ⊗ L lies in `kisinLocAinf` at the letter i with the standard exponents (0 at φ^a E for a < l, −u for a ≥ l) if and only if x lies in `frobKisinAinf |
| `Lift.RootTowerChart.JumpLattice.mk_one_mem_ainfLattice` | `Lift.KummerChart.JumpLattice.mk_one_mem_ainfLattice` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:127` |  |
| `Lift.RootTowerChart.JumpLattice.mulZeta` | `Lift.KummerChart.JumpLattice.mulZeta` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:267` | Scalar multiplication on L by the root of unity ζ of the coefficient ring O, as an equivariant map from L to itself. |
| `Lift.RootTowerChart.JumpLattice.phi_pow_mem_kisinLoc` | `Lift.KummerChart.JumpLattice.phi_pow_mem_kisinLoc` | 1 | lemma | `New/Lift/ExponentLattices.lean:190` |  |
| `Lift.RootTowerChart.JumpLattice.phi_pow_mem_withExponents` | `Lift.KummerChart.JumpLattice.phi_pow_mem_withExponents` | 1 | lemma | `New/Lift/HodgeExpansion.lean:134` |  |
| `Lift.RootTowerChart.JumpLattice.phi_pow_smul_letterTeich` | `Lift.KummerChart.JumpLattice.phi_pow_smul_letterTeich` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:64` |  |
| `Lift.RootTowerChart.JumpLattice.phi_pow_smul_mem_letterPart_iff` | `Lift.KummerChart.JumpLattice.phi_pow_smul_mem_letterPart_iff` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:79` |  |
| `Lift.RootTowerChart.JumpLattice.pow_smul_gal_sub_mem_span_of_dvd` | `Lift.KummerChart.JumpLattice.pow_smul_gal_sub_mem_span_of_dvd` | 1 | lemma | `Lib/PadicHodge/WachGamma/GaloisOnFrames.lean:14` |  |
| `Lift.RootTowerChart.JumpLattice.raiseExponent` | `Lift.KummerChart.JumpLattice.raiseExponent` | 1 | def | `New/Lift/LongGap.lean:354` | The system of exponents obtained from o by raising the single value o(a, u) by 1. |
| `Lift.RootTowerChart.JumpLattice.semilinearAct` | `Lift.KummerChart.JumpLattice.semilinearAct` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:224` | The action of an element m of ℤ × Γ on W(C^♭) ⊗ L, as a map semilinear for the action of m on A_inf. |
| `Lift.RootTowerChart.JumpLattice.semilinearAct_apply` | `Lift.KummerChart.JumpLattice.semilinearAct_apply` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:224` | The action of an element m of ℤ × Γ on W(C^♭) ⊗ L, as a map semilinear for the action of m on A_inf. |
| `Lift.RootTowerChart.JumpLattice.shiftedStd` | `Lift.KummerChart.JumpLattice.shiftedStd` | 1 | abbrev | `New/Lift/LongGap.lean:412` | The system of exponents obtained from the standard one of level l (0 for a < l, −u for a ≥ l) by adding o(u) at the point a = 0. |
| `Lift.RootTowerChart.JumpLattice.smul_letterProj` | `Lift.KummerChart.JumpLattice.smul_letterProj` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:57` |  |
| `Lift.RootTowerChart.JumpLattice.smul_mem_ainfLattice` | `Lift.KummerChart.JumpLattice.smul_mem_ainfLattice` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:117` |  |
| `Lift.RootTowerChart.JumpLattice.smul_mem_fracSpan` | `Lift.KummerChart.JumpLattice.smul_mem_fracSpan` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:120` |  |
| `Lift.RootTowerChart.JumpLattice.smul_mem_kisinAinf` | `Lift.KummerChart.JumpLattice.smul_mem_kisinAinf` | 1 | lemma | `Lib/PadicHodge/WachGamma/GaloisOnFrames.lean:31` | If g in Γ satisfies gΓ'g⁻¹ ⊂ Γ', then g maps the module `Lift.RootTowerChart.JumpLattice.kisinAinf` of L into itself. |
| `Lift.RootTowerChart.JumpLattice.smul_sub_mem_withExponents` | `Lift.KummerChart.JumpLattice.smul_sub_mem_withExponents` | 1 | lemma | `New/Lift/ExponentLattices.lean:170` |  |
| `Lift.RootTowerChart.JumpLattice.smul_sub_mem_zTauUnit_smul_of_deep` | `Lift.KummerChart.JumpLattice.smul_sub_mem_zTauUnit_smul_of_deep` | 1 | lemma | `New/Lift/ExponentLattices.lean:256` | If x lies in 𝒩, g in Γ', and gx − x has exponents c at the letter i, then (gx − x)/(zτ) also has exponents c at i. |
| `Lift.RootTowerChart.JumpLattice.smul_sub_mem_zTau_kisinLocAinf` | `Lift.KummerChart.JumpLattice.smul_sub_mem_zTau_kisinLocAinf` | 1 | lemma | `New/Lift/ExponentLattices.lean:176` | For x in 𝒩 and g in Γ', gx − x is divisible by zτ in A_inf·𝒩, i.e. |
| `Lift.RootTowerChart.JumpLattice.span_kisinLoc` | `Lift.KummerChart.JumpLattice.span_kisinLoc` | 1 | lemma | `New/Lift/ExponentLattices.lean:197` |  |
| `Lift.RootTowerChart.JumpLattice.sum_letterProj` | `Lift.KummerChart.JumpLattice.sum_letterProj` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:139` |  |
| `Lift.RootTowerChart.JumpLattice.tau_pow_smul_mem_ainfLattice_of_chi` | `Lift.KummerChart.JumpLattice.tau_pow_smul_mem_ainfLattice_of_chi` | 1 | lemma | `New/Lift/CokernelKillers.lean:43` |  |
| `Lift.RootTowerChart.JumpLattice.toGalLattice` | `Lift.KummerChart.JumpLattice.toGalLattice` | 1 | structure | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:183` | A lattice Y, crystalline over Γ', with finite sets U_i of integers containing its jumps at every embedding γ of O with γ(ζ) = θ(ω(i)), for each letter i. |
| `Lift.RootTowerChart.JumpLattice.valueAt` | `Lift.KummerChart.JumpLattice.valueAt` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:300` | For an A_inf-linear μ: |
| `Lift.RootTowerChart.JumpLattice.valueAt_comp_wittMap` | `Lift.KummerChart.JumpLattice.valueAt_comp_wittMap` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:136` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_coordRetract_sub_mem_tAdicFil` | `Lift.KummerChart.JumpLattice.valueAt_coordRetract_sub_mem_hodgeFil` | 1+2 | lemma | `New/Lift/HodgeExpansion.lean:120` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_frobEUnit_zpow_smul` | `Lift.KummerChart.JumpLattice.valueAt_frobEUnit_zpow_smul` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:123` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_mem_of_tAdicFil_le` | `Lift.KummerChart.JumpLattice.valueAt_mem_of_hodgeFil_le` | 1+2 | lemma | `New/Lift/ExponentLattices.lean:243` | If x has exponents c at i and μ is a form of type u at the letter a steps before i, then μ(φ^{−a}x) lies in every B_dR^+-submodule W containing t^{c_a(v)}B_dR^+ for all a |
| `Lift.RootTowerChart.JumpLattice.valueAt_mem_tAdicFil_of_mem_ainfLattice` | `Lift.KummerChart.JumpLattice.valueAt_mem_hodgeFil_of_mem_ainfLattice` | 1+2 | lemma | `New/Lift/ExponentLattices.lean:130` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_mem_valueField` | `Lift.KummerChart.JumpLattice.valueAt_mem_valueField` | 1 | lemma | `New/Lift/ExponentLattices.lean:203` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_smul_sub` | `Lift.KummerChart.JumpLattice.valueAt_smul_sub` | 1 | lemma | `New/Lift/ExponentLattices.lean:166` |  |
| `Lift.RootTowerChart.JumpLattice.valueAt_zero` | `Lift.KummerChart.JumpLattice.valueAt_zero` | 1 | lemma | `New/Lift/ExponentLattices.lean:99` |  |
| `Lift.RootTowerChart.JumpLattice.valueFieldPoints` | `Lift.KummerChart.JumpLattice.valueFieldPoints` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:238` | For an A_inf-submodule Q of W(C^♭) ⊗ L, the S-submodule of x in Q with μ(x) in the field 𝒦₀ (`Lift.RootTowerChart.valueField` 0) for every Γ'-equivariant form μ. |
| `Lift.RootTowerChart.JumpLattice.withExponents` | `Lift.KummerChart.JumpLattice.withExponents` | 1 | def | `New/Lift/ExponentLattices.lean:88` | The x in `kisinLocAinf` (A_inf·𝒩, 𝒩 = `kisinLoc`) at the letter i with exponents c: |
| `Lift.RootTowerChart.JumpLattice.wittMap` | `Lift.KummerChart.JumpLattice.wittMap` | 1 | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:206` | For an O-linear map F between the lattices underlying L and L', the W(C^♭)-linear map 1 ⊗ F from W(C^♭) ⊗ L to W(C^♭) ⊗ L'. |
| `Lift.RootTowerChart.JumpLattice.wittMap_mem_ainfLattice` | `Lift.KummerChart.JumpLattice.wittMap_mem_ainfLattice` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:32` |  |
| `Lift.RootTowerChart.JumpLattice.wittPairing` | `Lift.KummerChart.JumpLattice.wittPairing` | 1 | abbrev | `New/Lift/HodgeExpansion.lean:82` | For an O-bilinear map b: |
| `Lift.RootTowerChart.JumpLattice.wittPairing_letterProj_left` | `Lift.KummerChart.JumpLattice.wittPairing_letterProj_left` | 1 | lemma | `New/Lift/HodgeExpansion.lean:87` |  |
| `Lift.RootTowerChart.JumpLattice.wittPairing_mem_saturateBy` | `Lift.KummerChart.JumpLattice.wittPairing_mem_saturateBy` | 1 | lemma | `New/Lift/HodgeExpansion.lean:90` |  |
| `Lift.RootTowerChart.JumpLattice.wittPairing_mem_withExponents` | `Lift.KummerChart.JumpLattice.wittPairing_mem_withExponents` | 1 | lemma | `New/Lift/HodgeExpansion.lean:188` | Exponents add: |
| `Lift.RootTowerChart.JumpLattice.zTauUnit_smul` | `Lift.KummerChart.JumpLattice.zTauUnit_smul` | 1 | lemma | `Lib/PadicHodge/WachGamma/Letters.lean:90` |  |
| `Lift.RootTowerChart.Letter` | `Lift.KummerChart.Letter` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:155` | The letters of a Kummer chart: |
| `Lift.RootTowerChart.Letter.stepBack` | `Lift.KummerChart.Letter.stepBack` | 1 | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:194` | The letter a steps before i: |
| `Lift.RootTowerChart.LetterRoot` | `Lift.KummerChart.LetterRoot` | 1 | abbrev | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:170` | The elements ζ of O with ζ^q = 1, where q = p^f − 1 is the number of letters of the chart. |
| `Lift.RootTowerChart.PairingSide` | `Lift.KummerChart.PairingSide` | 1 | structure | `New/Lift/CupProductBound.lean:17` | One side of a pairing: |
| `Lift.RootTowerChart.PairingSide.C` | `Lift.KummerChart.PairingSide.C` | 1 |  | `New/Lift/CupProductBound.lean:18` |  |
| `Lift.RootTowerChart.PairingSide.HasDeepPoint` | `Lift.KummerChart.PairingSide.HasDeepPoint` | 1 | def | `New/Lift/LongGap.lean:70` | Condition on S at letter i: |
| `Lift.RootTowerChart.PairingSide.KillsCokernel` | `Lift.KummerChart.PairingSide.KillsCokernel` | 1 | def | `New/Lift/CokernelKillers.lean:64` | p^κE^s kills the cokernel at the letter i: |
| `Lift.RootTowerChart.PairingSide.Reaches` | `Lift.KummerChart.PairingSide.Reaches` | 1 | def | `New/Lift/LongGap.lean:56` | The additive endomorphism A of 𝒩 has cost e: |
| `Lift.RootTowerChart.PairingSide.Reaches.mem_of_stable` | `Lift.KummerChart.PairingSide.Reaches.mem_of_stable` | 1 | lemma | `New/Lift/LongGap.lean:117` |  |
| `Lift.RootTowerChart.PairingSide.SidePairing` | `Lift.KummerChart.PairingSide.SidePairing` | 1 | abbrev | `New/Lift/LongGap.lean:60` | The type of pairings (`Lift.Pairing`) between the lattices Y and Y' of the sides S and S'. |
| `Lift.RootTowerChart.PairingSide.SidePairing.isSafe_of_exponents` | `Lift.KummerChart.PairingSide.SidePairing.isSafe_of_exponents` | 1 | lemma | `New/Lift/LongGap.lean:239` | For paired sides let w, y lie over 0 with exponents o, o' at i, and let the third side have at σ^{−l}i a point over p^κ with antitone exponents o₂. |
| `Lift.RootTowerChart.PairingSide.SidePairing.isSafe_smul_sub` | `Lift.KummerChart.PairingSide.SidePairing.isSafe_smul_sub` | 1 | lemma | `New/Lift/LongGap.lean:260` | Under the hypotheses of `Lift.RootTowerChart.PairingSide.SidePairing.isSafe_of_exponents` on the point of the third side, on y and on o, o': |
| `Lift.RootTowerChart.PairingSide.SidePairing.scaledCupBounds_of_cut_windows` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_of_cut_windows` | 1 | lemma | `New/Lift/SparseThickLetters.lean:201` |  |
| `Lift.RootTowerChart.PairingSide.SidePairing.scaledCupBounds_of_killsCokernel` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_of_killsCokernel` | 1 | lemma | `New/Lift/LongGap.lean:326` | Paired sides, jump sets in opposite windows, p^κE^a kills for the three extensions, no non-zero multiple of p within 6(a+η+W) of 0, ±b_i. |
| `Lift.RootTowerChart.PairingSide.SidePairing.scaledCupBounds_of_points_at_cuts` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_of_points_at_cuts` | 1 | lemma | `New/Lift/LongGap.lean:268` | The walk. |
| `Lift.RootTowerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_sparse_thick` | 1 | lemma | `New/Lift/SparseThickLetters.lean:255` | Sparse thick letters. |
| `Lift.RootTowerChart.PairingSide.SidePairing.scaledCupBounds_two_sizes` | `Lift.KummerChart.PairingSide.SidePairing.scaledCupBounds_two_sizes` | 1 | lemma | `New/Lift/SparseThickLetters.lean:275` |  |
| `Lift.RootTowerChart.PairingSide.constantAt` | `Lift.KummerChart.PairingSide.constantAt` | 1 | def | `New/Lift/CokernelKillers.lean:54` | For c in C and a letter i, the image of 1⊗c in W(C^♭)⊗C under the projector to the letter i. |
| `Lift.RootTowerChart.PairingSide.constantAt_mem_locLetterPart` | `Lift.KummerChart.PairingSide.constantAt_mem_locLetterPart` | 1 | lemma | `New/Lift/CokernelKillers.lean:97` |  |
| `Lift.RootTowerChart.PairingSide.deepConstants` | `Lift.KummerChart.PairingSide.deepConstants` | 1 | def | `New/Lift/FewLowJumps.lean:20` | The images in W(C^♭) ⊗ C of the x in `Lift.RootTowerChart.PairingSide.deepElements` i c that lie at the letter i with exponents t − u at E and −u at φ^a E, a ≥ 1. |
| `Lift.RootTowerChart.PairingSide.deepElements` | `Lift.KummerChart.PairingSide.deepElements` | 1 | def | `New/Lift/LongGap.lean:46` | The Z_p-module of x in 𝒩 (`Lift.RootTowerChart.JumpLattice.kisinLoc`) of the extension that lie over a constant at i and are deep for o: |
| `Lift.RootTowerChart.PairingSide.exists_extend_form` | `Lift.KummerChart.PairingSide.exists_extend_form` | 1 | lemma | `New/Lift/LongGap.lean:100` | An invariant functional μ on Y with μ(1 ⊗ Y) in a B_dR^+-submodule W of B_dR extends to an invariant functional on the extension of C by Y that maps the A_inf-span of the |
| `Lift.RootTowerChart.PairingSide.exists_inclKer_eq_of_projTriv_eq_zero` | `Lift.KummerChart.PairingSide.exists_inclKer_eq_of_projTriv_eq_zero` | 1 | lemma | `New/Lift/LongGap.lean:127` | Strictness: |
| `Lift.RootTowerChart.PairingSide.exists_lift_of_mem_liftIdeal` | `Lift.KummerChart.PairingSide.exists_lift_of_mem_liftIdeal` | 1 | lemma | `New/Lift/CokernelKillers.lean:116` | If f in S lies in the ideal `Lift.RootTowerChart.PairingSide.liftIdeal` (modulus r, level l, letter i), there is t in S such that (f − rt)y lifts to φ^{l*}N of the extens |
| `Lift.RootTowerChart.PairingSide.exists_reaches_deep` | `Lift.KummerChart.PairingSide.exists_reaches_deep` | 1 | lemma | `New/Lift/LongGap.lean:160` | For a finite set I of steps (a, n) there is an additive map A on 𝒩, of cost the sum of v_p(n) + d + 3a (`cost`, d = `differentExp`) over I, raising depth c to depth c' wh |
| `Lift.RootTowerChart.PairingSide.exists_relLength_deepConstants_le` | `Lift.KummerChart.PairingSide.exists_relLength_deepConstants_le` | 1 | lemma | `New/Lift/FewLowJumps.lean:101` | Unramified chart, p ≥ 5, jumps in the windows, p away from 0 and ±b_i: |
| `Lift.RootTowerChart.PairingSide.exists_scaledCupBounds_few_low_jumps` | `Lift.KummerChart.PairingSide.exists_scaledCupBounds_few_low_jumps` | 1 | lemma | `New/Lift/FewLowJumps.lean:148` | Few low jumps (unramified chart, p ≥ 5, window and gap hypotheses; |
| `Lift.RootTowerChart.PairingSide.exists_z_pow_mem_liftIdeal` | `Lift.KummerChart.PairingSide.exists_z_pow_mem_liftIdeal` | 1 | lemma | `New/Lift/CokernelKillers.lean:174` | If all allowed jumps are ≤ n, then for each κ some power z^a with (p − 1)a ≤ e(n + κ) lies, at every letter, in the level-zero ideal `Lift.RootTowerChart.PairingSide.lift |
| `Lift.RootTowerChart.PairingSide.extLattice` | `Lift.KummerChart.PairingSide.extLattice` | 1 | abbrev | `New/Lift/CupProductBound.lean:24` | For a side S, the lattice datum formed by the extension of the trivial lattice C by Y given by the cocycles of S, with ζ and the jump sets of S. |
| `Lift.RootTowerChart.PairingSide.inclKer` | `Lift.KummerChart.PairingSide.inclKer` | 1 | abbrev | `New/Lift/LongGap.lean:38` | The inclusion of Y into the extension of C by Y, as an equivariant map of lattice data. |
| `Lift.RootTowerChart.PairingSide.isSafe_sum` | `Lift.KummerChart.PairingSide.isSafe_sum` | 1 | lemma | `New/Lift/LongGap.lean:86` |  |
| `Lift.RootTowerChart.PairingSide.kerLattice` | `Lift.KummerChart.PairingSide.kerLattice` | 1 | structure | `New/Lift/CupProductBound.lean:17` | One side of a pairing: |
| `Lift.RootTowerChart.PairingSide.kerWithExponents` | `Lift.KummerChart.PairingSide.kerWithExponents` | 1 | def | `New/Lift/LongGap.lean:50` | The A_inf-submodule of elements of W(C^♭) ⊗ Ỹ, Ỹ the extension of S, with exponents o at the letter i (`Lift.RootTowerChart.JumpLattice.withExponents`) that map to 0 in W |
| `Lift.RootTowerChart.PairingSide.kerWithExponents_le_deepElements` | `Lift.KummerChart.PairingSide.kerWithExponents_le_deepElements` | 1 | lemma | `New/Lift/LongGap.lean:121` |  |
| `Lift.RootTowerChart.PairingSide.killsCokernel_at_cut` | `Lift.KummerChart.PairingSide.killsCokernel_at_cut` | 1 | lemma | `New/Lift/SparseThickLetters.lean:180` | Let the jump sets of S be bounded by β_i + W ≤ 2b − s_i. |
| `Lift.RootTowerChart.PairingSide.killsCokernel_of_isUnramified` | `Lift.KummerChart.PairingSide.killsCokernel_of_isUnramified` | 1 | lemma | `New/Lift/CokernelKillers.lean:188` | Unramified chart, p ≥ 5: |
| `Lift.RootTowerChart.PairingSide.liftIdeal` | `Lift.KummerChart.PairingSide.liftIdeal` | 1 | def | `New/Lift/CokernelKillers.lean:58` | The ideal of A_inf generated by r and the a that multiply the letter-i part of A_inf ⊗ C into the image of the extension's module of standard exponents of level l. |
| `Lift.RootTowerChart.PairingSide.liftIdeal_le_of_p_pow_mem` | `Lift.KummerChart.PairingSide.liftIdeal_le_of_p_pow_mem` | 1 | lemma | `New/Lift/CokernelKillers.lean:91` | Nakayama step: |
| `Lift.RootTowerChart.PairingSide.mem_liftIdeal_iff` | `Lift.KummerChart.PairingSide.mem_liftIdeal_iff` | 1 | lemma | `New/Lift/CokernelKillers.lean:69` | s lies in `Lift.RootTowerChart.PairingSide.liftIdeal` iff for some t in A_inf and every c in C, (s − rt) times the letter-i part of 1⊗c lifts to an element of the extensi |
| `Lift.RootTowerChart.PairingSide.mem_liftIdeal_of_derivation` | `Lift.KummerChart.PairingSide.mem_liftIdeal_of_derivation` | 1 | lemma | `New/Lift/CokernelKillers.lean:128` | If f in S lies in the level-one ideal `Lift.RootTowerChart.PairingSide.liftIdeal` at the letter i and zτE(s + βf) = α(gf − f) with g in Γ' and s, α, β in A_inf, then s li |
| `Lift.RootTowerChart.PairingSide.mem_liftIdeal_of_mul_E_pow` | `Lift.KummerChart.PairingSide.mem_liftIdeal_of_mul_E_pow` | 1 | lemma | `New/Lift/CokernelKillers.lean:158` | If p^c z^a E^n lies in the level-one ideal `Lift.RootTowerChart.PairingSide.liftIdeal` at the letter i, then so does p^b z^κ whenever b ≥ c + dn + v_p(n!) and κ ≥ a + n,  |
| `Lift.RootTowerChart.PairingSide.mem_liftIdeal_zero_of_mem_one` | `Lift.KummerChart.PairingSide.mem_liftIdeal_zero_of_mem_one` | 1 | lemma | `New/Lift/CokernelKillers.lean:145` | For the ideals J_l = `Lift.RootTowerChart.PairingSide.liftIdeal` with one modulus r: |
| `Lift.RootTowerChart.PairingSide.mul_E_pow_mem_liftIdeal_one` | `Lift.KummerChart.PairingSide.mul_E_pow_mem_liftIdeal_one` | 1 | lemma | `New/Lift/CokernelKillers.lean:83` |  |
| `Lift.RootTowerChart.PairingSide.p_pow_mem_liftIdeal_self` | `Lift.KummerChart.PairingSide.p_pow_mem_liftIdeal_self` | 1 | lemma | `New/Lift/CokernelKillers.lean:74` |  |
| `Lift.RootTowerChart.PairingSide.p_pow_mul_z_pow_mem_liftIdeal_iff` | `Lift.KummerChart.PairingSide.p_pow_mul_z_pow_mem_liftIdeal_iff` | 1 | lemma | `New/Lift/CokernelKillers.lean:109` |  |
| `Lift.RootTowerChart.PairingSide.phi_pow_mem_liftIdeal_iff` | `Lift.KummerChart.PairingSide.phi_pow_mem_liftIdeal_iff` | 1 | lemma | `New/Lift/CokernelKillers.lean:102` |  |
| `Lift.RootTowerChart.PairingSide.phi_pow_smul_constantAt` | `Lift.KummerChart.PairingSide.phi_pow_smul_constantAt` | 1 | lemma | `New/Lift/CokernelKillers.lean:80` |  |
| `Lift.RootTowerChart.PairingSide.phi_pow_smul_mem_pointsOver` | `Lift.KummerChart.PairingSide.phi_pow_smul_mem_pointsOver` | 1 | lemma | `New/Lift/LongGap.lean:213` |  |
| `Lift.RootTowerChart.PairingSide.pointsOver` | `Lift.KummerChart.PairingSide.pointsOver` | 1 | def | `New/Lift/LongGap.lean:64` | x lies in `Lift.RootTowerChart.JumpLattice.kisinLoc` of the extension, maps to p^e times the letter-i part of 1⊗c, has exponents o, and all gx − x (g ∈ Γ') have exponents |
| `Lift.RootTowerChart.PairingSide.pointsOver_nonempty_of_costs` | `Lift.KummerChart.PairingSide.pointsOver_nonempty_of_costs` | 1 | lemma | `New/Lift/LongGap.lean:192` | A point over p^e c with exponents o₁ and depth o gives a point over p^{e'} c of depth o' with exponents `Lift.RootTowerChart.JumpLattice.improvedExponent`, if I contains  |
| `Lift.RootTowerChart.PairingSide.pointsOver_nonempty_of_killsCokernel` | `Lift.KummerChart.PairingSide.pointsOver_nonempty_of_killsCokernel` | 1 | lemma | `New/Lift/LongGap.lean:148` | If p^κ E^s kills the cokernel at the letter i (`Lift.RootTowerChart.PairingSide.KillsCokernel`), then for each c in C there is a point over p^κ c whose exponents and dept |
| `Lift.RootTowerChart.PairingSide.pointsOver_nonempty_of_long_gap` | `Lift.KummerChart.PairingSide.pointsOver_nonempty_of_long_gap` | 1 | lemma | `New/Lift/LongGap.lean:456` | Long gap, unramified chart, l > 0: |
| `Lift.RootTowerChart.PairingSide.pointsOver_nonempty_of_noMultipleNear` | `Lift.KummerChart.PairingSide.pointsOver_nonempty_of_noMultipleNear` | 1 | lemma | `New/Lift/LongGap.lean:312` | If p divides no nonzero integer within n of 0, ±b, and all steps from depth o to hi occur at E in this range, a point over p^κ c with exponents lo gives one over p^{κ+(8n |
| `Lift.RootTowerChart.PairingSide.projTriv` | `Lift.KummerChart.PairingSide.projTriv` | 1 | abbrev | `New/Lift/CupProductBound.lean:36` | The projection from the extension of C by Y onto the trivial lattice C, as an equivariant map of lattice data. |
| `Lift.RootTowerChart.PairingSide.projTrivLoc` | `Lift.KummerChart.PairingSide.projTrivLoc` | 1 | abbrev | `New/Lift/LongGap.lean:41` | The Z_p-linear map from `Lift.RootTowerChart.JumpLattice.kisinLoc` of the extension of C by Y to W(C^♭) ⊗ C induced by the projection onto C. |
| `Lift.RootTowerChart.PairingSide.relLength_deepConstants_le` | `Lift.KummerChart.PairingSide.relLength_deepConstants_le` | 1 | lemma | `New/Lift/FewLowJumps.lean:35` | Unramified chart: |
| `Lift.RootTowerChart.PairingSide.smul_sub_mem_kerWithExponents` | `Lift.KummerChart.PairingSide.smul_sub_mem_kerWithExponents` | 1 | lemma | `New/Lift/LongGap.lean:203` |  |
| `Lift.RootTowerChart.PairingSide.stepBack_zero` | `Lift.KummerChart.PairingSide.stepBack_zero` | 1 | lemma | `New/Lift/LongGap.lean:35` |  |
| `Lift.RootTowerChart.PairingSide.sub_mem_kerWithExponents_of_pointsOver` | `Lift.KummerChart.PairingSide.sub_mem_kerWithExponents_of_pointsOver` | 1 | lemma | `New/Lift/LongGap.lean:208` |  |
| `Lift.RootTowerChart.PairingSide.tensorLattice` | `Lift.KummerChart.PairingSide.tensorLattice` | 1 | abbrev | `New/Lift/CupProductBound.lean:45` | For two sides S, S', the lattice datum Y ⊗_O Y' with the element ζ and, at each letter i, the sumset U(i) + U'(i) of their integer sets. |
| `Lift.RootTowerChart.PairingSide.trivLattice` | `Lift.KummerChart.PairingSide.trivLattice` | 1 | abbrev | `New/Lift/CupProductBound.lean:31` | For a side S, the lattice datum formed by C with trivial action of Γ, with ζ and jump set {0} at every letter. |
| `Lift.RootTowerChart.PairingSide.wittFst` | `Lift.KummerChart.PairingSide.wittFst` | 1 | abbrev | `New/Lift/CupProductBound.lean:41` | For a side S with extension Ỹ = Y ⊕ C, the W(C^♭)-linear map W(C^♭) ⊗ Ỹ → W(C^♭) ⊗ Y induced by the projection to the first summand. |
| `Lift.RootTowerChart.PairingSide.wittFst_inclKer` | `Lift.KummerChart.PairingSide.wittFst_inclKer` | 1 | lemma | `New/Lift/LongGap.lean:83` |  |
| `Lift.RootTowerChart.PairingSide.wittPairing_constantAt_and_thirdPairing` | `Lift.KummerChart.PairingSide.wittPairing_constantAt_and_thirdPairing` | 1 | lemma | `New/Lift/LongGap.lean:224` |  |
| `Lift.RootTowerChart.PairingSide.zero_mem` | `Lift.KummerChart.PairingSide.zero_mem` | 1 |  | `New/Lift/CupProductBound.lean:18` |  |
| `Lift.RootTowerChart.PairingSide.α` | `Lift.KummerChart.PairingSide.α` | 1 |  | `New/Lift/CupProductBound.lean:18` |  |
| `Lift.RootTowerChart.chart` | `Lift.KummerChart.chart` | 1 | class | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:150` | A Kummer chart: |
| `Lift.RootTowerChart.chart_isChartOf` | `Lift.KummerChart.chart_isChartOf` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:168` |  |
| `Lift.RootTowerChart.coord₀_one` | `Lift.KummerChart.coord₀_one` | 1 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:73` |  |
| `Lift.RootTowerChart.cost` | `Lift.KummerChart.cost` | 1 | def | `New/Lift/ExponentLattices.lean:24` | The cost of the step n at p_a = φ^a(E): |
| `Lift.RootTowerChart.differentExp` | `Lift.KummerChart.differentExp` | 1 | def | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:163` | The number d = 0 if the index e of the chart is 1, and d = v_p(e) + 1 otherwise. |
| `Lift.RootTowerChart.exists_depth_step` | `Lift.KummerChart.exists_depth_step` | 1 | lemma | `New/Lift/ExponentLattices.lean:32` | For n ≠ 0 there are g in Γ', a unit ω and υ, X in A_inf with g p_a = ω p_a, p_a ∣ gs − s for all s in S, zτX = ω^n − 1, and υX ≡ p^{cost(a,n)} modulo p_a = φ^a E. |
| `Lift.RootTowerChart.exists_depth_step_zero` | `Lift.KummerChart.exists_depth_step_zero` | 1 | lemma | `New/Lift/ExponentLattices.lean:68` | There are p^{d+3a} elements t_l of Γ', d = `Lift.RootTowerChart.differentExp`, such that φ^a(E) divides g(∑ t_l s) − ∑ t_l s in A_inf for all g in Γ' and s in S. |
| `Lift.RootTowerChart.exists_derivative_dvd_p_pow` | `Lift.KummerChart.exists_derivative_dvd_p_pow` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:129` | For a Kummer chart there is a polynomial P over Λ with E dividing P(z) in S and θ(P'(z)) dividing p^d in the integers of C_p, where d = 0 if e = 1 and d = v_p(e) + 1 othe |
| `Lift.RootTowerChart.exists_smul_z` | `Lift.KummerChart.exists_smul_z` | 1 |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:155` |  |
| `Lift.RootTowerChart.few_low_jumps` | `Lift.KummerChart.few_low_jumps` | 1 | lemma | `New/Lift/ExponentTheorems.lean:66` | Unramified chart, p ≥ 5, L crystalline, U and U' in opposite windows, size and gap conditions. |
| `Lift.RootTowerChart.fixes` | `Lift.KummerChart.fixes` | 1 |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:151` |  |
| `Lift.RootTowerChart.frobEUnit` | `Lift.KummerChart.frobEUnit` | 1 | def | `Lib/PadicHodge/WachKisin/KummerChart.lean:114` | The image in W(C^♭) of the element φ^a(E) of A_inf attached to the Kummer chart, as a unit; |
| `Lift.RootTowerChart.frobE_dvd_phi_pow_tau` | `Lift.KummerChart.frobE_dvd_phi_pow_tau` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:153` |  |
| `Lift.RootTowerChart.frobE_eq` | `Lift.KummerChart.frobE_eq` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:107` |  |
| `Lift.RootTowerChart.frobE_ne_zero` | `Lift.KummerChart.frobE_ne_zero` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:125` |  |
| `Lift.RootTowerChart.frobE_zpow_mem_tAdicFil` | `Lift.KummerChart.frobE_zpow_mem_hodgeFil` | 1+2 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:57` | For every a ≥ 0 and every integer m, the m-th power of the image of φ^a(E) under φ^{−a} followed by A_inf → B_dR lies in t^m B_dR^+. |
| `Lift.RootTowerChart.galMonoid` | `Lift.KummerChart.galMonoid` | 1 | def | `Lib/PadicHodge/WachKisin/KummerChart.lean:102` | The submonoid of ℤ × Γ consisting of the elements (0, g) with g in the subgroup Γ' of the Kummer chart. |
| `Lift.RootTowerChart.galMonoid_smul_mem_tAdicFil` | `Lift.KummerChart.galMonoid_smul_mem_hodgeFil` | 1+2 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:41` |  |
| `Lift.RootTowerChart.index_coprime` | `Lift.KummerChart.index_coprime` | 1 |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:151` |  |
| `Lift.RootTowerChart.instCoeSortCoeffsType` | `Lift.KummerChart.instCoeSortCoeffsType` | 1 | instance | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:179` |  |
| `Lift.RootTowerChart.instFintypeLetter` | `Lift.KummerChart.instFintypeLetter` | 1 | instance | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:157` |  |
| `Lift.RootTowerChart.instInvertiblePadicIntCastCardLetter` | `Lift.KummerChart.instInvertiblePadicIntCastCardLetter` | 1 | instance | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:159` |  |
| `Lift.RootTowerChart.instMulSemiringActionSubtypeFrobGroupMemSubmonoidGalMonoidBdR` | `Lift.KummerChart.instMulSemiringActionSubtypeFrobGroupMemSubmonoidGalMonoidBdR` | 1 | instance | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:33` |  |
| `Lift.RootTowerChart.instOverGpSubtypeGMemSubgroupΓ'` | `Lift.KummerChart.instOverGpSubtypeGMemSubgroupΓ'` | 1 | instance | `Lib/PadicHodge/WachKisin/KummerChart.lean:146` | `Γ'` is a group over `G_p`. |
| `Lift.RootTowerChart.instSMulDistribClassSubtypeFrobGroupMemSubmonoidGalMonoidAinfBdR` | `Lift.KummerChart.instSMulDistribClassSubtypeFrobGroupMemSubmonoidGalMonoidAinfBdR` | 1 | instance | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:36` |  |
| `Lift.RootTowerChart.isChartOf` | `Lift.KummerChart.isChartOf` | 1 |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:153` |  |
| `Lift.RootTowerChart.letterFrob` | `Lift.KummerChart.letterFrob` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:163` | The permutation i ↦ i^p of the letters, the units of the field with p^f elements. |
| `Lift.RootTowerChart.letterJumps` | `Lift.KummerChart.letterJumps` | 1 | def | `New/Lift/ExponentTheorems.lean:42` | For a letter i, the union of {0} and the finite sets U(g) over the Z_p-algebra maps g: |
| `Lift.RootTowerChart.letterTeich` | `Lift.KummerChart.letterTeich` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:167` | The multiplicative map sending a letter to its Teichmüller lift in the Witt vectors of the field with p^f elements, viewed in the ring S of the chart. |
| `Lift.RootTowerChart.mem_cupOrthogonal_of_scaledCupBounds` | `Lift.KummerChart.mem_cupOrthogonal_of_scaledCupBounds` | 1 | lemma | `New/Lift/ExponentTheorems.lean:53` |  |
| `Lift.RootTowerChart.mem_valueField_of_fixed` | `Lift.KummerChart.mem_valueField_of_fixed` | 1 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:69` | An element x of B_dR fixed by all of Γ' lies in B_dR^+ and in the field 𝒦₀ (`Lift.RootTowerChart.valueField`). |
| `Lift.RootTowerChart.mul_mem_tAdicFil_iff_of_not_frobE_dvd` | `Lift.KummerChart.mul_mem_hodgeFil_iff_of_not_frobE_dvd` | 1+2 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:50` | If r in A_inf is not divisible by φ^a(E), then for integers m, n and x in B_dR, φ^{−a}(r)^m·x lies in tⁿB_dR^+ if and only if x does. |
| `Lift.RootTowerChart.nearOne_le` | `Lift.KummerChart.nearOne_le` | 1 |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:154` |  |
| `Lift.RootTowerChart.not_frobE_dvd_frobE_of_ne` | `Lift.KummerChart.not_frobE_dvd_frobE_of_ne` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:159` | For a Kummer chart and a ≠ b, the element φ^b(E) of A_inf is prime to φ^a(E), that is, not divisible by it. |
| `Lift.RootTowerChart.not_frobE_dvd_p` | `Lift.KummerChart.not_frobE_dvd_p` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:151` | For a Kummer chart and a ≥ 0, the element p of A_inf is prime to φ^a(E), that is, not divisible by it. |
| `Lift.RootTowerChart.not_frobE_dvd_zTau` | `Lift.KummerChart.not_frobE_dvd_zTau` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:173` | For a Kummer chart and a ≥ 0, the element δ = zτ of A_inf is prime to φ^a(E), that is, not divisible by it. |
| `Lift.RootTowerChart.p_not_dvd_frobE` | `Lift.KummerChart.p_not_dvd_frobE` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:109` |  |
| `Lift.RootTowerChart.phiInvToBdR_mem_tAdicFil_one_iff` | `Lift.KummerChart.phiInvToBdR_mem_hodgeFil_one_iff` | 1+2 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:45` | For r in A_inf, the image of φ^{−a}(r) in B_dR lies in tB_dR^+ if and only if φ^a(E) divides r in A_inf. |
| `Lift.RootTowerChart.phiInvToBdR_mem_valueField` | `Lift.KummerChart.phiInvToBdR_mem_valueField` | 1 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:61` |  |
| `Lift.RootTowerChart.phi_pow_smul_z` | `Lift.KummerChart.phi_pow_smul_z` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:166` |  |
| `Lift.RootTowerChart.smul_phiInvToBdR` | `Lift.KummerChart.smul_phiInvToBdR` | 1 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:38` |  |
| `Lift.RootTowerChart.smul_phi_pow_comm` | `Lift.KummerChart.smul_phi_pow_comm` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:163` |  |
| `Lift.RootTowerChart.smul_sub_mem_tAdicFil_of_valueField` | `Lift.KummerChart.smul_sub_mem_hodgeFil_of_valueField` | 1+2 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:97` | Let x in B_dR^+ lie in the field 𝒦_a (`Lift.RootTowerChart.valueField`) and g, t_1, …, t_m in Γ'. |
| `Lift.RootTowerChart.stdExponent` | `Lift.KummerChart.stdExponent` | 1 | def | `Lib/PadicHodge/WachGamma/KisinModuleDefs.lean:197` | The exponent at φ^a E on the line of the jump u that is 0 for a < l and −u for a ≥ l. |
| `Lift.RootTowerChart.sum_map_mem_of_valueField` | `Lift.KummerChart.sum_map_mem_of_valueField` | 1 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:78` | Let f: |
| `Lift.RootTowerChart.thetaPhiInv_phi_pow` | `Lift.KummerChart.thetaPhiInv_phi_pow` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:157` |  |
| `Lift.RootTowerChart.toGp_def` | `Lift.KummerChart.toGp_def` | 1 | instance | `Lib/PadicHodge/WachKisin/KummerChart.lean:146` | `Γ'` is a group over `G_p`. |
| `Lift.RootTowerChart.universalSide` | `Lift.KummerChart.universalSide` | 1 | abbrev | `New/Lift/ExponentTheorems.lean:47` | For L satisfying `Lift.InClass` F ⊥ U, with F containing only supersets of Γ': |
| `Lift.RootTowerChart.valueField` | `Lift.KummerChart.valueField` | 1 | def | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:19` | The subfield 𝒦_a of B_dR generated over the fixed field K' of Γ' by the images of S_B and φ^{−a}S. |
| `Lift.RootTowerChart.valueField_zero_le` | `Lift.KummerChart.valueField_zero_le` | 1 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:64` |  |
| `Lift.RootTowerChart.zTau` | `Lift.KummerChart.zTau` | 1 | def | `Lib/PadicHodge/WachKisin/KummerChart.lean:105` | The element δ = zτ of A_inf, where z is the coordinate of the Kummer chart. |
| `Lift.RootTowerChart.zTauUnit` | `Lift.KummerChart.zTauUnit` | 1 | def | `Lib/PadicHodge/WachKisin/KummerChart.lean:118` | The image in W(C^♭) of δ = zτ, as a unit; |
| `Lift.RootTowerChart.zTau_dvd_phi_pow_smul` | `Lift.KummerChart.zTau_dvd_phi_pow_smul` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:168` |  |
| `Lift.RootTowerChart.zTau_mul_E_dvd_smul_sub` | `Lift.KummerChart.zTau_mul_E_dvd_smul_sub` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChart.lean:177` | For a Kummer chart, g in its group Γ' and s ∈ S, the element zτE divides gs − s in A_inf. |
| `Lift.RootTowerChart.Γ'` | `Lift.KummerChart.Γ'` | 1 |  | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:151` |  |
| `Lift.exists_rootTower_chart` | `Lift.exists_kummer_chart` | 1 | lemma | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:174` | If j(Γ) is open, there is a chart over Λ = W(F_{p^f}) with ef = [G_p : |

## Kummer sequence (2)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `nthPowerSeq` | `kummerSeq` | 1 | abbrev | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:22` | The Kummer short complex T → Hom(ℚ, G_m) → G_m of functors along g, formed by evaluation at 1 and its kernel T, the Tate module. |
| `shortExact_nthPowerSeq` | `shortExact_kummerSeq` | 1 | lemma | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:40` | For a functor g from C to tests over A, the Kummer sequence 0 → T → Hom(ℚ, G_m) → G_m → 0 of functors along g is short exact; |

## Gram matrix (113)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `AuxPair.pairingMatrixFactor` | `AuxPair.gramFactor` | 1 | def | `New/Exchange/CharacterLiftNorm.lean:78` | The number [K₀ : |
| `Data.compressedPairingMatrixOp` | `Data.compressedGramOp` | 1 | def | `New/Rows/LiftVolumeHeight.lean:26` | The endomorphism z ↦ k·pr_L(gl(gl* z)) of the subspace L of V, where gl* is the adjoint of gl and pr_L the orthogonal projection to L. |
| `Data.det_compressedPairingMatrixOp` | `Data.det_compressedGramOp` | 1 | lemma | `New/Rows/LiftVolumeHeight.lean:35` | `normDet(u)² · det(compressedPairingMatrixOp k (range u) gl) = k^(dim range u) · normDet(gl* ∘ u)²`. |
| `Data.norm_det_compressedPairingMatrixOp_arch_le` | `Data.norm_det_compressedGramOp_arch_le` | 1 | lemma | `New/Rows/LiftVolumeHeight.lean:74` | Let gl* be injective on L and gl gl*L tested (`AuxPair.IsTested`). |
| `Data.norm_det_compressedPairingMatrixOp_padic_le` | `Data.norm_det_compressedGramOp_padic_le` | 1 | lemma | `New/Rows/LiftVolumeHeight.lean:47` | Let gl* be injective on L, gl gl*L tested (`AuxPair.IsTested`), gl ζ integral at φ: |
| `Filling.Fits.J_eq_ratPairingMatrix` | `Filling.Fits.J_eq_ratGram` | 1 | lemma | `New/Filling/PoincareSeries.lean:45` |  |
| `Filling.classCoord_conj_splitPairingMatrix` | `Filling.classCoord_conj_splitGram` | 1 | lemma | `New/Filling/NearTerms.lean:256` |  |
| `Filling.classCoord_pairingMatrix` | `Filling.classCoord_gram` | 1 | lemma | `New/Filling/BoxPartition.lean:102` |  |
| `Filling.det_pairingMatrix_linkMetric_ne_zero` | `Filling.det_gram_linkMetric_ne_zero` | 1 | lemma | `New/Filling/BoxPartition.lean:115` |  |
| `Filling.det_submatrix_realFramePairingMatrix_ratToInf` | `Filling.det_submatrix_realFrameGram_ratToInf` | 1 | lemma | `New/Filling/Setup.lean:381` |  |
| `Filling.frameDisc_framePairingMatrix_levelUnipotent_mul` | `Filling.frameDisc_frameGram_besselU_mul` | 1+2 | lemma | `New/Filling/StableCells.lean:57` |  |
| `Filling.framePairingMatrix_eq_frameImage` | `Filling.frameGram_eq_frameImage` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/EichlerMaps.lean:44` |  |
| `Filling.framePairingMatrix_inv` | `Filling.frameGram_inv` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/EichlerMaps.lean:48` |  |
| `Filling.framePairingMatrix_termPosition` | `Filling.frameGram_termPosition` | 1 | lemma | `New/Filling/NearTerms.lean:263` |  |
| `Filling.leadingMinor_framePairingMatrix_levelUnipotent_mul` | `Filling.leadingMinor_frameGram_besselU_mul` | 1+2 | lemma | `Lib/DiscreteSeries/Bruhat/EichlerMaps.lean:34` |  |
| `Filling.liouville_pairingMatrix` | `Filling.liouville_gram` | 1 | lemma | `New/Filling/BoxPartition.lean:45` | Liouville inequality for Gram determinants: |
| `Filling.map_splitPairingMatrix_latMiddle` | `Filling.map_splitGram_latMiddle` | 1 | lemma | `New/Filling/LevelBridge.lean:29` |  |
| `Filling.map_splitPairingMatrix_ratMiddle` | `Filling.map_splitGram_ratMiddle` | 1 | lemma | `New/Filling/Setup.lean:138` |  |
| `Filling.pairingMatrixDiscReal_realFramePairingMatrix_ratToInf` | `Filling.gramDiscReal_realFrameGram_ratToInf` | 1 | lemma | `New/Filling/NearTerms.lean:234` |  |
| `Filling.pairingMatrix_basisScaleGL` | `Filling.gram_basisScaleGL` | 1 | lemma | `New/Filling/Setup.lean:188` |  |
| `Filling.pairingMatrix_classCoordX₀` | `Filling.gram_classCoordX₀` | 1 | lemma | `New/Filling/BoxPartition.lean:98` |  |
| `Filling.pairingMatrix_linkForm_eq_zero_of_le_link` | `Filling.gram_linkForm_eq_zero_of_le_link` | 1 | lemma | `New/Filling/BoxPartition.lean:110` |  |
| `Filling.pairingMatrix_linkMatrix_mul` | `Filling.gram_linkMatrix_mul` | 1 | lemma | `New/Filling/BoxPartition.lean:125` |  |
| `Filling.ratPairingMatrix` | `Filling.ratGram` | 1 | abbrev | `New/Filling/CrudeBoundDefs.lean:68` | The Gram matrix over E of the form h on V: |
| `Filling.realFramePairingMatrix_ratToInf` | `Filling.realFrameGram_ratToInf` | 1 | lemma | `New/Filling/Setup.lean:377` |  |
| `Filling.transpose_splitPairingMatrix` | `Filling.transpose_splitGram` | 1 | lemma | `New/Filling/LevelBridge.lean:118` |  |
| `GradeZeroPart.pairingMatrix_incl` | `GradeZeroPart.gram_incl` | 1 |  | `New/Seesaw/EdgePair.lean:95` |  |
| `Grading.IsAdaptedAt.pairingMatrix_string_entry` | `Grading.IsAdaptedAt.gram_string_entry` | 1 | lemma | `New/Seesaw/EqualLinesOrbit.lean:54` |  |
| `Grading.J_inv_eq_gradedPairingMatrix` | `Grading.J_inv_eq_gradedGram` | 1 | lemma | `Lib/Weil/Periods/FiniteBesselGroup.lean:85` |  |
| `Grading.map_gradedPairingMatrix_mul_apply` | `Grading.map_gradedGram_mul_apply` | 1 | lemma | `Lib/Weil/Periods/FiniteBesselGroup.lean:76` |  |
| `Grading.pairingMatrix_eq` | `Grading.gram_eq` | 1 |  | `Lib/Weil/Periods/DegreeAndUnipotent.lean:34` |  |
| `HasLeftInv.of_isUnit_pairingMatrix` | `HasLeftInv.of_isUnit_gram` | 1 | lemma | `Lib/Adelic/Witt/FrameAction.lean:107` |  |
| `HyperbolicBasis.pairingMatrix_eq` | `HyperbolicBasis.gram_eq` | 1 |  | `Lib/DiscreteSeries/Bruhat/BigCell.lean:240` |  |
| `HyperbolicBasis.pairingMatrix_floorBasis` | `HyperbolicBasis.gram_floorBasis` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:277` |  |
| `IsUnimodular.splitPairingMatrix` | `IsUnimodular.splitGram` | 1 | lemma | `Lib/General/LinearAlgebra/ColumnLattices.lean:97` | If the Gram matrix T on V_ϱ is hermitian and invertible over the subring R, then so is the Gram matrix of the whole space obtained by adding ϱ hyperbolic planes. |
| `LevelPlaces.LevelForm.norm_map_det_pairingMatrix_le` | `LevelPlaces.LevelForm.norm_map_det_gram_le` | 1 | lemma | `Lib/Adelic/CuspForms/LevelForms.lean:218` | If the squared covolume of y is at most e^V at every automorphism of ℂ, then \|σ(det G)\| ≤ e^V for the Gram matrix G of y. |
| `PolyRep.MixedCartanEmbedding.pairingMatrix_eq` | `PolyRep.MixedCartanEmbedding.gram_eq` | 1 |  | `Lib/GLn/Dual/MixedCartan.lean:23` |  |
| `Shape.Form.framePairingMatrix` | `Shape.Form.frameGram` | 1 | def | `Lib/General/LinearAlgebra/ExtendColumns.lean:150` | For a square matrix γ on the whole space with Gram matrix J, the submatrix of Jγ on the frame indices: |
| `Shape.Form.splitPairingMatrix` | `Shape.Form.splitGram` | 1 | def | `Lib/General/LinearAlgebra/ExtendColumns.lean:95` | The Gram matrix of the whole space: |
| `Shape.middlePairingMatrix` | `Shape.middleGram` | 1 | def | `Lib/General/LinearAlgebra/ExtendColumns.lean:91` | For N in R, the block diagonal Gram matrix on V_ϱ that is the identity on X₀ and −N at z. |
| `SignFrame.pairingMatrix_eq` | `SignFrame.gram_eq` | 1 | class | `Lib/General/LinearAlgebra/FramedCoefficient.lean:117` | A frame for the complex matrix J with signs ε: |
| `Size.pairingMatrix_mem_ofSize` | `Size.gram_mem_ofSize` | 1 |  | `New/RealPlace/Size.lean:22` |  |
| `Space.Splitting.pairingMatrix_eq_hypSum` | `Space.Splitting.gram_eq_hypSum` | 1 | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:200` |  |
| `Space.Splitting.pairingMatrix_frameAt` | `Space.Splitting.gram_frameAt` | 1 | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:264` |  |
| `Space.Splitting.pairingMatrix_ii` | `Space.Splitting.gram_ii` | 1 |  | `Lib/Weil/MixedModel/ZeroTerm.lean:63` |  |
| `Space.Splitting.pairingMatrix_ik` | `Space.Splitting.gram_ik` | 1 |  | `Lib/Weil/MixedModel/ZeroTerm.lean:64` |  |
| `Space.Splitting.pairingMatrix_il` | `Space.Splitting.gram_il` | 1 |  | `Lib/Weil/MixedModel/ZeroTerm.lean:65` |  |
| `Space.Splitting.pairingMatrix_ki` | `Space.Splitting.gram_ki` | 1 | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:102` |  |
| `Space.Splitting.pairingMatrix_kk` | `Space.Splitting.gram_kk` | 1 |  | `Lib/Weil/MixedModel/ZeroTerm.lean:60` |  |
| `Space.Splitting.pairingMatrix_kl` | `Space.Splitting.gram_kl` | 1 | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:99` |  |
| `Space.Splitting.pairingMatrix_li` | `Space.Splitting.gram_li` | 1 | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:109` |  |
| `Space.Splitting.pairingMatrix_lk` | `Space.Splitting.gram_lk` | 1 |  | `Lib/Weil/MixedModel/ZeroTerm.lean:62` |  |
| `Space.Splitting.pairingMatrix_ll` | `Space.Splitting.gram_ll` | 1 |  | `Lib/Weil/MixedModel/ZeroTerm.lean:61` |  |
| `Space.mem_U_one_iff_pairingMatrix_eq` | `Space.mem_U_one_iff_gram_eq` | 1 | lemma | `Lib/LocalGL/TraceFormula/TraceComparison.lean:69` |  |
| `Space.pairingMatrix_at_point_eq_map` | `Space.gram_at_point_eq_map` | 1 | lemma | `Lib/Weil/MixedModel/ZeroTerm.lean:48` |  |
| `Space.pairingMatrix_point` | `Space.gram_point` | 1 |  | `Lib/Adelic/Unitary/SpaceDefs.lean:271` |  |
| `Space.pairingMatrix_xFin` | `Space.gram_xFin` | 1 | lemma | `Lib/Weil/Periods/FiniteBesselGroup.lean:136` | For a hermitian space (J, x), the finite part x_f of x satisfies x_fᴴ J x_f = 1 over the finite adeles. |
| `U.pairingMatrix_invariant` | `U.gram_invariant` | 1 | lemma | `Lib/General/Groups/ValuationPair.lean:212` |  |
| `coe_pairingMatrixSection` | `coe_gramSection` | 1 | lemma | `New/RealPlace/GramSection.lean:55` | For Z in the open set Ω (Z invertible, with last diagonal entry of Z⁻¹ of absolute value less than 1), the matrix underlying the section γ_Z ∈ G₁ equals the explicit matr |
| `conj_pairingMatrixForm` | `conj_gramForm` | 1 | lemma | `Lib/GLn/SchurModule/SchurOrthogonality.lean:47` |  |
| `continuous_pairingMatrixDiscReal` | `continuous_gramDiscReal` | 1 | lemma | `New/RealPlace/GramSectionBounds.lean:64` |  |
| `exists_compact_pairingMatrix_entry` | `exists_compact_gram_entry` | 1 | lemma | `Lib/Adelic/Reduction/MahlerForms.lean:43` |  |
| `exists_eq_mul_pairingMatrixSection_mul` | `exists_eq_mul_gramSection_mul` | 1 | lemma | `New/RealPlace/GramSection.lean:66` | If γ ∈ G₁ has Z(γ) in Ω, then γ = u h γ_{Z(γ)} h' u' with u, u' in the frame-fixing unipotent group U⁰ and h, h' in the image of U(κ). |
| `exists_finite_pairingMatrix` | `exists_finite_gram` | 1 | lemma | `Lib/Adelic/Reduction/MahlerForms.lean:66` | For compact K ⊂ GL_n(𝔸) there are finite F, compact C: |
| `exists_frame_gradedPairingMatrix` | `exists_frame_gradedGram` | 1 | lemma | `New/Seesaw/FramesForY.lean:29` | Let N > 0 be an integer, φ: |
| `frameCols_pairingMatrix_sectionMatrix` | `frameCols_gram_sectionMatrix` | 1 | lemma | `New/RealPlace/GramSection.lean:20` |  |
| `framePairingMatrix_diag_mul` | `frameGram_diag_mul` | 1 | lemma | `New/RealPlace/LocalTheorem.lean:92` | For b ≤ ϱ, the diagonal entry h(f_{b+1}, x f_{b+1}) of Z(x) is unchanged when x is multiplied on the left or on the right by an element t of Q_{b+1} ∩ H_b. |
| `framePairingMatrix_eq_form_orbitPoint` | `frameGram_eq_form_orbitPoint` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:228` | Let the form h with Gram matrix `T.splitGram` be hermitian and invertible. |
| `framePairingMatrix_inv_mul_mul` | `frameGram_inv_mul_mul` | 1 | lemma | `Lib/Adelic/Witt/FrameAction.lean:187` |  |
| `gradedPairingMatrix` | `gradedGram` | 1 | def | `Lib/Weil/Periods/DegreeAndUnipotent.lean:22` | The Gram matrix of X plus a string of length s: |
| `hyperbolicPairingMatrix` | `hyperbolicGram` | 1 | abbrev | `Lib/General/LinearAlgebra/ExtendColumns.lean:82` | The Gram matrix of hyperbolic planes indexed by σ plus the form T: |
| `inclMatrix_pairingMatrix_eq_one` | `inclMatrix_gram_eq_one` | 1 | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:155` |  |
| `inclMatrix_pairingMatrix_eq_zero` | `inclMatrix_gram_eq_zero` | 1 | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:152` |  |
| `inclMatrix_pairingMatrix_mul_eq_self` | `inclMatrix_gram_mul_eq_self` | 1 | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:165` |  |
| `inclMatrix_pairingMatrix_mul_eq_zero` | `inclMatrix_gram_mul_eq_zero` | 1 | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:162` |  |
| `instIsHermUnitBasisIndexSplitPairingMatrixOfMiddleIndex` | `instIsHermUnitBesselIndexSplitGramOfMiddleIndex` | 1+2 | instance | `Lib/Adelic/Poincare/BesselSubgroup.lean:23` |  |
| `instIsProbabilityMeasureSubtypeUnitsMatrixSumFinϱMiddleIndexComplexMemSubgroupGeneralLinearGroupBasisIndexGMiddlePairingMatrixOfNatMapκUEmbedHVolume` | `instIsProbabilityMeasureSubtypeUnitsMatrixSumFinϱMiddleIndexComplexMemSubgroupGeneralLinearGroupBesselIndexGMiddleGramOfNatMapκUEmbedHVolume` | 1+2 | instance | `Lib/DiscreteSeries/Bruhat/ComplexPlace.lean:157` |  |
| `instSFiniteSubtypeGeneralLinearGroupBasisIndexMemSubgroupUSplitPairingMatrixHeisenbergMeasure` | `instSFiniteSubtypeGeneralLinearGroupBesselIndexMemSubgroupUSplitGramHeisenbergMeasure` | 1+2 | instance | `Lib/DiscreteSeries/Bruhat/BigCell.lean:321` |  |
| `latMiddlePairingMatrix` | `latMiddleGram` | 1 | def | `New/Filling/EichlerFlag.lean:17` | The Gram matrix of X₀ ⊕ Ez in the basis x_i (i ≠ k₀), v, z, where v = x_{k₀}/π̄ + z/N is isotropic (N = ππ̄), h(v, z) = −1 and h(z, z) = −N. |
| `le_lintegral_of_pairingMatrixSection` | `le_lintegral_of_gramSection` | 1 | lemma | `New/RealPlace/SobolevCell.lean:19` | Let f ≥ 0 be measurable on G₁ and g = `pairingMatrixDiscReal`, Ω = `Shape.openCell`, c_G = `Shape.openCellConst`. |
| `lintegral_pairingMatrixSection_integral_le` | `lintegral_gramSection_integral_le` | 1 | lemma | `New/RealPlace/SobolevCell.lean:63` | Let F satisfy `HasSchurBound` with constants P ≥ 8r, D; |
| `measurable_pairingMatrixSection` | `measurable_gramSection` | 1 | lemma | `New/RealPlace/GramSection.lean:42` |  |
| `norm_pairingMatrix_det_le_of_operators` | `norm_gram_det_le_of_operators` | 1 | lemma | `New/Selmer/DeterminantBound.lean:112` | Let A span Z, of finite dimension, x_b ∈ Z. |
| `norm_realFramePairingMatrix_le_mul` | `norm_realFrameGram_le_mul` | 1 | lemma | `New/RealPlace/FrameNorm.lean:95` |  |
| `pairingMatrixDiscReal` | `gramDiscReal` | 1 | def | `New/Filling/BesselSystem.lean:40` | For a (ϱ+1)×(ϱ+1) complex matrix Z, the real number 𝗀(Z) = \|det Z\|² − \|D_ϱ\|², D_ϱ the leading principal minor of order ϱ. |
| `pairingMatrixDiscReal_eq` | `gramDiscReal_eq` | 1 | lemma | `New/RealPlace/GramSectionBounds.lean:57` |  |
| `pairingMatrixForm` | `gramForm` | 1 | def | `Lib/GLn/SchurModule/WeightRepBasic.lean:47` | The sesquilinear form (ξ,η) ↦ ξ* G η on complex coordinate vectors of weight κ, conjugate linear in ξ, with G the integer Gram matrix. |
| `pairingMatrixForm_apply` | `gramForm_apply` | 1 | lemma | `Lib/GLn/SchurModule/WeightRepBasic.lean:50` |  |
| `pairingMatrixForm_highestVector_self` | `gramForm_highestVector_self` | 1 | lemma | `Lib/GLn/SchurModule/SchurOrthogonality.lean:105` | If each l_w is injective, the vector v⁺ = `highestVector` κ l is a unit vector for the Gram form of weight κ: |
| `pairingMatrixForm_map_weightRep` | `gramForm_map_weightRep` | 1 | lemma | `Lib/GLn/SchurModule/WeightRepBasic.lean:121` |  |
| `pairingMatrixForm_mem_embValRing` | `gramForm_mem_embValRing` | 1 | lemma | `Lib/Adelic/CuspForms/LevelForms.lean:175` | If u has gauge at most 1 for Weyl's lattice at g under j∘conj, and v has gauge at most 1 under j, then the Gram pairing u*Gv is integral with respect to j: |
| `pairingMatrixSection` | `gramSection` | 1 | def | `New/RealPlace/GramSection.lean:25` | The section γ_Z: |
| `pairingMatrixSection_eventuallyEq` | `gramSection_eventuallyEq` | 1 | lemma | `New/RealPlace/GramSection.lean:57` |  |
| `pairingMatrix_besselLatticeBasis` | `gram_besselLatticeBasis` | 1 | lemma | `New/Filling/EichlerFlag.lean:45` |  |
| `pairingMatrix_inclMatrix` | `gram_inclMatrix` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:257` |  |
| `pairingMatrix_inv_of_pairingMatrix_eq` | `gram_inv_of_gram_eq` | 1 | lemma | `Lib/General/Groups/ValuationPair.lean:183` |  |
| `pairingMatrix_map_real` | `gram_map_real` | 1 | lemma | `Lib/ClassField/HeckeCharacter/LineParabolic.lean:171` |  |
| `pairingMatrix_mkAdelicGL` | `gram_mkAdelicGL` | 1 | lemma | `Lib/Adelic/Witt/SpaceOperations.lean:165` |  |
| `pairingMatrix_mul` | `gram_mul` | 1 | lemma | `Lib/General/Groups/ValuationPair.lean:177` |  |
| `pairingMatrix_mul_of_pairingMatrix_eq` | `gram_mul_of_gram_eq` | 1 | lemma | `Lib/General/Groups/ValuationPair.lean:180` |  |
| `planeSumPairingMatrix` | `planeSumGram` | 1 | abbrev | `Lib/General/Measure/Place.lean:96` | The Gram matrix of a hyperbolic plane plus the form T: |
| `realFramePairingMatrix` | `realFrameGram` | 1 | abbrev | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:64` | For y∈G₁, the (ϱ+1)×(ϱ+1) complex matrix Z(y) of products h(f_j, y f_l) of the frame with its translate. |
| `realFramePairingMatrix_cellChart` | `realFrameGram_cellChart` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/ComplexPlace.lean:112` |  |
| `realFramePairingMatrix_eq_frameMatrix_mul` | `realFrameGram_eq_frameMatrix_mul` | 1 | lemma | `New/RealPlace/FrameNorm.lean:91` |  |
| `realFramePairingMatrix_eq_inner` | `realFrameGram_eq_inner` | 1 | lemma | `New/RealPlace/FrameNorm.lean:82` |  |
| `realFramePairingMatrix_mul_invariant` | `realFrameGram_mul_invariant` | 1 | lemma | `New/RealPlace/FrameNorm.lean:86` |  |
| `realFramePairingMatrix_pairingMatrixSection` | `realFrameGram_gramSection` | 1 | lemma | `New/RealPlace/GramSection.lean:61` | For Z in Ω, the element γ_Z of G₁ has frame matrix Z(γ_Z) = Z. |
| `splitPairingMatrix_col` | `splitGram_col` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:177` |  |
| `splitPairingMatrix_eq_ite_oppositeIndex` | `splitGram_eq_ite_oppositeIndex` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:40` |  |
| `splitPairingMatrix_mul` | `splitGram_mul` | 1 | lemma | `Lib/General/LinearAlgebra/ColumnLattices.lean:76` |  |
| `splitPairingMatrix_mulVec` | `splitGram_mulVec` | 1 | lemma | `New/Filling/StableCells.lean:15` |  |
| `splitPairingMatrix_mulVec_pair` | `splitGram_mulVec_pair` | 1 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:180` |  |
| `splittingOfPairingMatrix` | `splittingOfGram` | 1 | def | `Lib/Weil/MixedModel/ZeroTerm.lean:77` | The splitting of V whose l, k, i are the three column blocks of a matrix M, when M*JM is the Gram matrix of hyperbolic space plus V₀ and ranks agree. |

## Artin map (43)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `IsLocalReciprocity` | `IsLocalArtin` | 1 | def | `Lib/ClassField/Places/LocalDefs.lean:82` | The homomorphism f : |
| `IsLocalReciprocity.exists_frob_of_isUniformiser` | `IsLocalArtin.exists_frob_of_isUniformiser` | 1 | lemma | `Lib/ClassField/LocalDuality/RealPlaceSymbols.lean:155` |  |
| `IsPlaceOver.abelianLift_reciprocityAt` | `IsPlaceOver.abelianLift_artinAt` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:175` |  |
| `IsPlaceOver.abelianLift_reciprocityAt_eq_one_iff` | `IsPlaceOver.abelianLift_artinAt_eq_one_iff` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:185` |  |
| `IsPlaceOver.abelianLift_reciprocityAt_of_unramified` | `IsPlaceOver.abelianLift_artinAt_of_unramified` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:129` | Let A lie over v, χ be trivial on the inertia group of A and φ an arithmetic Frobenius at A. |
| `IsPlaceOver.abelianLift_reciprocityAt_principal` | `IsPlaceOver.abelianLift_artinAt_principal` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:179` |  |
| `IsPlaceOver.denseRange_localReciprocity` | `IsPlaceOver.denseRange_localArtin` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:125` | For A lying over w, the local Artin map from K_w^× to the abelianised decomposition group of A has dense image. |
| `IsPlaceOver.exists_frob_inv_eq_localReciprocity` | `IsPlaceOver.exists_frob_inv_eq_localArtin` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:133` | For A lying over w and a uniformiser x of K_w, the local Artin symbol of x is the class of s⁻¹ for some arithmetic Frobenius s in the decomposition group of A. |
| `IsPlaceOver.exists_inertia_eq_localReciprocity` | `IsPlaceOver.exists_inertia_eq_localArtin` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:139` | The local Artin map sends units into inertia: |
| `IsPlaceOver.exists_localReciprocity_eq` | `IsPlaceOver.exists_localArtin_eq` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:147` | For A lying over w, if s in the decomposition group acts on residues as the (N w)^n-th power, n ≥ 0, then its class is the local Artin symbol of some x ∈ K_w^× of order − |
| `IsPlaceOver.exists_localReciprocity_eq_tameGenerator` | `IsPlaceOver.exists_localArtin_eq_tameGenerator` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:268` | For A above w, there is a unit u of K_w whose local Artin image is the class of the chosen tame generator of inertia and whose residue generates the multiplicative group  |
| `IsPlaceOver.isLocalReciprocity_localReciprocity` | `IsPlaceOver.isLocalArtin_localArtin` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:50` | For A over w and an embedding of Ω in ℚ̄_p inducing A, f = `localReciprocity` satisfies χ(f x) = −inv(χ, x): |
| `IsPlaceOver.localReciprocity_adeleNorm` | `IsPlaceOver.localArtin_adeleNorm` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:76` | Let A lie over w in K, j: |
| `IsPlaceOver.localReciprocity_tame_symbol` | `IsPlaceOver.localArtin_tame_symbol` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:195` | Tame symbol: |
| `IsPlaceOver.range_abelianLift_reciprocityAt` | `IsPlaceOver.range_abelianLift_artinAt` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:110` | For A lying over v and a character χ of Γ, the image of K_v^× under χ∘Art_v equals the image under χ of the decomposition group of A. |
| `IsPlaceOver.reciprocityAt_eq_of_localReciprocity_eq` | `IsPlaceOver.artinAt_eq_of_localArtin_eq` | 1 | lemma | `Lib/ClassField/Local/ArtinMapAtPlace.lean:166` | For A lying over w, if the local Artin symbol of x is the class of g in the abelianised decomposition group of A, then `reciprocityAt` sends x to the class of g in the ab |
| `IsPlaceOver.reciprocityAt_trivial_iff_decompGroup_le` | `IsPlaceOver.artinAt_trivial_iff_decompGroup_le` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:116` |  |
| `IsPlaceOver.reciprocityAt_units_trivial_iff_unramified` | `IsPlaceOver.artinAt_units_trivial_iff_unramified` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:120` |  |
| `QZChar.eventually_reciprocityAt_eq_one` | `QZChar.eventually_artinAt_eq_one` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:139` |  |
| `QZChar.sup_le_ker_abelianLift_reciprocityMap` | `QZChar.sup_le_ker_abelianLift_artinMap` | 1 | lemma | `Lib/ClassField/Global/Avatars.lean:55` | Let χ kill all complex conjugations, the inertia groups off S, and let nχ kill the decomposition groups at S. |
| `Witt.reciprocity_schreier_witt` | `Witt.artin_schreier_witt` | 1 | lemma | `Lib/PadicHodge/PeriodRings/ThetaKernel.lean:40` | Artin–Schreier–Witt equations: |
| `abelianLift_reciprocityAt_of_mem_closure` | `abelianLift_artinAt_of_mem_closure` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:201` | Let the continuous character χ : |
| `abelianLift_reciprocityMap_adeleNorm` | `abelianLift_artinMap_adeleNorm` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:209` |  |
| `abelianLift_reciprocityMap_eq_finprod` | `abelianLift_artinMap_eq_finprod` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:148` | For every character χ of Γ and finite idele a, χ(Art a) is the finitely supported product over the finite places v of χ(Art_v a_v). |
| `char_reciprocityMap_eq_one_iff` | `char_artinMap_eq_one_iff` | 1 | lemma | `Lib/ClassField/Global/NormTheorems.lean:64` | Let L/K be the extension cut out by the character χ. |
| `char_reciprocityMap_principalIdele_eq_one` | `char_artinMap_principalIdele_eq_one` | 1 | lemma | `Lib/ClassField/Global/ArtinReciprocity.lean:123` | Artin reciprocity: |
| `char_reciprocityMap_principalIdele_eq_one_iff` | `char_artinMap_principalIdele_eq_one_iff` | 1 | lemma | `Lib/ClassField/Global/ArtinReciprocity.lean:136` | Sign law: |
| `continuous_reciprocityMap` | `continuous_artinMap` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:159` | The global Artin map from the finite ideles of K to the abelianisation of Γ is continuous. |
| `exists_comp_reciprocityMap` | `exists_comp_artinMap` | 1 | lemma | `Lib/ClassField/Global/Avatars.lean:158` | Existence theorem: |
| `exists_localNorm_of_abelianLift_reciprocityAt` | `exists_localNorm_of_abelianLift_artinAt` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:215` | Let L be the field cut out by the character χ, w a finite place of L above v. |
| `index_ker_char_reciprocityMap` | `index_ker_char_artinMap` | 1 | lemma | `Lib/ClassField/Global/NormTheorems.lean:58` |  |
| `invAvatar_eq_of_reciprocityMap_eq` | `invAvatar_eq_of_artinMap_eq` | 1 | lemma | `New/Selmer/ValueFamilies.lean:91` |  |
| `localReciprocity` | `localArtin` | 1 | def | `Lib/ClassField/Places/LocalDefs.lean:92` | The local Artin map at v: |
| `reciprocityAt` | `artinAt` | 1 | def | `Lib/General/Groups/ArtinDefs.lean:96` | The local Artin map K_v^× → Γ^ab: |
| `reciprocityMap` | `artinMap` | 1 | def | `Lib/General/Groups/ArtinDefs.lean:102` | The global Artin map from finite ideles to Γ^ab, chosen so that χ(Art a) = ∑_v χ(Art_v a_v) for every continuous character χ of Γ. |
| `reciprocityMap_adeleNorm` | `artinMap_adeleNorm` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:172` | Norm compatibility: |
| `reciprocityMap_locIdele` | `artinMap_locIdele` | 1 | lemma | `Lib/ClassField/Global/AlbertBrauerHasseNoether.lean:165` | The global Artin map sends the idele with the single component x at v to the local Artin symbol Art_v x. |
| `reciprocityMap_principalIdele` | `artinMap_principalIdele` | 1 | lemma | `Lib/ClassField/Global/ArtinReciprocity.lean:128` | The global Artin map kills the principal finite idele of every totally positive x ∈ K^×. |
| `reciprocityMap_star` | `artinMap_star` | 1 | lemma | `Lib/ClassField/Places/Conjugation.lean:32` | For a CM field E: |
| `reciprocityMap_surjective` | `artinMap_surjective` | 1 | lemma | `Lib/ClassField/Global/NormTheorems.lean:17` | The global Artin map from the finite ideles of the number field K to the abelianisation of its absolute Galois group Γ is surjective. |
| `reciprocity_law_component` | `artin_law_component` | 1 | lemma | `Lib/Cyclotomic/Kolyvagin/ComponentBound.lean:233` | Artin reciprocity over K = ℚ(ζ_{Nm}). |
| `reciprocity_reciprocity` | `artin_reciprocity` | 1 | lemma | `Lib/ClassField/Global/ArtinReciprocity.lean:66` | Artin's reciprocity law: |
| `reciprocity_reciprocity_cyclotomic` | `artin_reciprocity_cyclotomic` | 1 | lemma | `Lib/ClassField/Global/ArtinReciprocity.lean:16` | Artin reciprocity for K(μ_q), q an odd prime: |

## Haar measure (23)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `InvariantMeasure.det_eq_mul_of_block_triangular` | `Haar.det_eq_mul_of_block_triangular` | 1 | lemma | `Lib/DiscreteSeries/Haar/LogDerivative.lean:46` | Block triangular determinant: |
| `InvariantMeasure.lintegral_chart_rotate_le` | `Haar.lintegral_chart_rotate_le` | 1 | lemma | `Lib/DiscreteSeries/Haar/CompactDualMeasure.lean:135` | Let J be a hermitian involution, Φ: |
| `InvariantMeasure.val_ne_and_ne_val` | `Haar.val_ne_and_ne_val` | 1 | lemma | `Lib/DiscreteSeries/Haar/HaarColumnChart.lean:14` |  |
| `Place.invariantMeasure` | `Place.haar` | 1 |  | `Lib/General/Measure/Place.lean:22` |  |
| `RealPlaceSizes.invariantMeasureRatio` | `RealPlaceSizes.haarRatio` | 1 | def | `New/RealPlace/ComplexGauge.lean:43` | A chosen constant λ in [0, ∞] such that the measure 𝖬 of the level at ℂ is λ times the Haar measure of G₁. |
| `RealPlaceSizes.invariantMeasureRatio_spec` | `RealPlaceSizes.haarRatio_spec` | 1 | lemma | `New/RealPlace/ComplexGauge.lean:48` | For the level at ℂ, λ = `RealPlaceSizes.invariantMeasureRatio` has 0 < λ < ∞, 𝖬 = λ·dy, ∫ f d(θ_n ∗ ⋯ ∗ θ₀) = λ∫_{𝖴\G₁} f for measurable left 𝖴-invariant f ≥ 0, and λ·vol |
| `Shape.frameFixingUnipotentMeasure` | `Shape.besselHaar₀` | 1+2 | def | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:238` | The measure on 𝖴⁰ that is the image of Lebesgue measure on the parameter space `Shape.UnipotentParams` under the parametrisation `unipotentOf`. |
| `Shape.levelUnipotentMeasure` | `Shape.besselHaar` | 1+2 | def | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:242` | The measure on 𝖴 that is the image of dx du under (x, u) ↦ u·x̃, with x unitriangular, x̃ its lift, dx Lebesgue measure and du = `Shape.levelUnipotentMeasure₀`. |
| `ascConv_heisenbergMeasure_eq_levelUnipotentMeasure` | `ascConv_heisenbergMeasure_eq_besselHaar` | 1+2 | lemma | `Lib/DiscreteSeries/Bruhat/ComplexFloorMeasure.lean:39` | The measure `Shape.levelUnipotentMeasure` on 𝖴, viewed on G₁, equals the convolution η₀∗⋯∗η_{ϱ−1} of the measures of the floors. |
| `exists_eq_smul_invariantMeasure` | `exists_eq_smul_haar` | 1 | lemma | `Lib/Adelic/QuotientMeasure/Unimodular.lean:205` | On a second countable locally compact group with a Haar measure μ that is also right invariant, every s-finite right invariant measure ν is dμ for some d in [0, ∞]. |
| `frameFixingUnipotentMeasure_spec` | `besselHaar₀_spec` | 1+2 | lemma | `Lib/DiscreteSeries/Bessel/RealMeasures.lean:123` | The free entries (`freeEntries` at `IsFreeEntry₀`) determine an element of 𝖴⁰, and they carry the measure `Shape.levelUnipotentMeasure₀` on 𝖴⁰ to Lebesgue measure. |
| `instIsProbabilityMeasureSubtypeGeneralLinearGroupComplexMemSubgroupUSignMatrixMaxCompactUInvariantMeasureK` | `instIsProbabilityMeasureSubtypeGeneralLinearGroupComplexMemSubgroupUSignMatrixMaxCompactUHaarK` | 1 | instance | `Lib/General/LinearAlgebra/ExpSurjective.lean:172` |  |
| `integral_invariantMeasure_eq_integral_openOrbit` | `integral_haar_eq_integral_openOrbit` | 1 | lemma | `Lib/DiscreteSeries/Character/SectorBound.lean:93` | Let o be injective, F continuous on GL_n(ℂ) with F(yb) = \|∏ b_ii^{r_i}\|²F(y) for o-triangular b, r_i = #{j : |
| `invariantMeasureK` | `haarK` | 1 | def | `Lib/DiscreteSeries/FlenstedJensen/RepresentationDefs.lean:59` | The Haar measure of total mass one on the compact group K=U(diag ε)∩U(n). |
| `invariantMeasureU` | `haarU` | 1 | def | `Lib/DiscreteSeries/Haar/CompactDualMeasure.lean:47` | The image under Cayley's chart of Lebesgue measure with density `cayleyDensity` divided by vol U(n), on the y with det(`cayleyDenom` J y) ≠ 0; |
| `isProbabilityMeasure_invariantMeasureU` | `isProbabilityMeasure_haarU` | 1 | instance | `Lib/DiscreteSeries/Haar/HaarMass.lean:18` | U(n) has mass 1 (the Cayley density has integral `volU n`): |
| `lintegral_comp_le_invariantMeasureU` | `lintegral_comp_le_haarU` | 1 | lemma | `Lib/DiscreteSeries/Haar/CompactDualMeasure.lean:163` |  |
| `map_invariantMeasure_eq_smul_of_semiconj` | `map_haar_eq_smul_of_semiconj` | 1 | lemma | `Lib/General/Measure/HaarModulus.lean:57` | Let e : |
| `map_mulVec_invariantMeasure` | `map_mulVec_haar` | 1 | lemma | `Lib/General/LinearAlgebra/HaarUnique.lean:32` |  |
| `map_mulVec_invariantMeasure_finAdele` | `map_mulVec_haar_finAdele` | 1 | lemma | `Lib/Adelic/Adeles/AdelicModulus.lean:64` |  |
| `map_restrict_invariantMeasure_eq` | `map_restrict_haar_eq` | 1 | lemma | `Lib/General/Measure/HaarModulus.lean:27` | For μ bi-invariant on Z, η left invariant on G, π: |
| `measurePreserving_freeEntries_levelUnipotentMeasure` | `measurePreserving_freeEntries_besselHaar` | 1+2 | lemma | `Lib/DiscreteSeries/Bessel/RealMeasures.lean:203` | The free entries (`freeEntries` at `IsFreeEntry`) carry the measure `Shape.levelUnipotentMeasure` on 𝖴 to Lebesgue measure. |
| `measurePreserving_invariantMeasureU` | `measurePreserving_haarU` | 1 | lemma | `Lib/DiscreteSeries/Haar/CompactDualMeasure.lean:173` | Let J, J' be hermitian involutions, a, b invertible, ε real nonzero, bᴴ(εJ)b = J'. |

## Hecke operator (round 2) (125)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `AnalyticFamily.frameTranslate` | `AnalyticFamily.heckeTranslate` | 2 | def | `Lib/Shimura/Uniformisation/BallModel.lean:126` | The Hecke translate of an analytic family by γ: |
| `AutChar.HasWeight.isIdeleClassCharOfType` | `AutChar.HasWeight.isHeckeOfType` | 2 | lemma | `Lib/ClassField/HeckeL/AutCharLFunction.lean:63` | If the character ν of U(1)(𝔸) has weight e and tame part ψ, then the restriction of x ↦ ν(x/x̄) to the finite ideles of E is the finite part of a Hecke character of type  |
| `AuxPair.doubleCosetPolyOnForms` | `AuxPair.heckePolyOnForms` | 2 | def | `New/Rows/StackedDeterminants.lean:167` | The operator H_w(X) = ∑_{i≤n} (−X)^i q^{i(i−1)/2} T_{w,i} on the forms on V, with q the norm of w. |
| `AuxPair.doubleCosetPolyOnForms_comm` | `AuxPair.heckePolyOnForms_comm` | 2 | lemma | `New/Selmer/FitTwists.lean:75` | For places w ≠ w̄ and u ≠ ū at which the Hecke polynomial operators `AuxPair.doubleCosetPolyOnForms` are defined, H_w(X) and H_u(Y) commute on forms on V, for all X and Y |
| `AuxPair.doubleCosetPolyOnForms_eq_smul` | `AuxPair.heckePolyOnForms_eq_smul` | 2 | lemma | `New/Rows/StackedDeterminants.lean:173` |  |
| `AuxPair.doubleCosetPolyOnForms_testValue_eq_zero` | `AuxPair.heckePolyOnForms_testValue_eq_zero` | 2 | lemma | `New/Exchange/GridModuli.lean:23` | Let w be split, w and w̄ off M and Q, r = rk W. |
| `BaseLevel.doubleCosetAlgebraAction` | `BaseLevel.heckeAction` | 2 | def | `Lib/LocalGL/TaylorWiles/HeckeAlgebra.lean:70` | The O-algebra homomorphism sending t in the Hecke algebra to the lattice-preserving operator that multiplies forms of the system x by ι⁻¹(t(x)). |
| `BaseLevel.exists_localOps_aeval_doubleCoset` | `BaseLevel.exists_localOps_aeval_hecke` | 2 | lemma | `Lib/LocalGL/TaylorWiles/AuxPlaceOperators.lean:72` | A polynomial in the Hecke operator of IgI, I the pro-Iwahori, after an operator in `BaseLevel.localOps` with values in pro-Iwahori-fixed forms, is again in `BaseLevel.loc |
| `BaseLevel.localOps.commute_doubleCosetAlgebraAction` | `BaseLevel.localOps.commute_heckeAction` | 2 | lemma | `Lib/LocalGL/TaylorWiles/AuxPlaceOperators.lean:55` |  |
| `Data.IsGoodDatum.exists_doubleCoset_transfer` | `Data.IsGoodDatum.exists_hecke_transfer` | 2 | lemma | `New/Columns/LocalStatement.lean:50` | Hecke transfer. |
| `Data.det_doubleCosetAlgebraOnGood_eq` | `Data.det_heckeOnGood_eq` | 2 | lemma | `New/Trace/GoodFormTransfer.lean:94` | For spaces V, V' satisfying `Data.HasRigidLabels`, with finite-dimensional spaces of forms of principal level g (by `HasGap`), each p in `Data.doubleCosetAlgebra` has the |
| `Data.doubleCosetAlgebraOnGood` | `Data.heckeOnGood` | 2 | def | `New/Selmer/FitTwists.lean:171` | The action of the Hecke algebra `Data.doubleCosetAlgebra` on the good forms of V, the image of e₀, as a monoid homomorphism. |
| `Data.doubleCosetGenerator` | `Data.heckeOperator` | 2 | def | `New/Selmer/FitTwists.lean:128` | For x = (w, j), the element of `Data.doubleCosetAlgebra` acting on level g forms of every V by T_{w,j}, if w ≠ w̄ and neither is a chosen place; |
| `Data.exists_common_doubleCoset_rallis` | `Data.exists_common_hecke_rallis` | 2 | lemma | `New/Trace/GoodFormTransfer.lean:27` | Assume `HasGap` for the signatures s, s' of V, V'. |
| `Data.exists_doubleCoset_proj_eigenPart` | `Data.exists_hecke_proj_eigenPart` | 2 | lemma | `New/Selmer/FitTwists.lean:157` | For a system q and finitely many other systems, one Hecke element is 1 on the q-part and 0 on the other parts, on all spaces V at once. |
| `Data.heightLe_inv_twistedLValueProd_div` | `Data.heightLe_inv_heckeValueProd_div` | 2 | lemma | `New/Rows/HeckeValueHeight.lean:223` | For m-fold twists θ(ι) satisfying `Data.IsFitFamily` and 1 ≤ j ≤ m, the numbers (Γ(θ(ι)^j)/Γ(1))⁻¹, Γ = `Data.twistedLValueProd`, have height (`HeightLe`) at most 10m·x^9 |
| `Data.isEigenform_of_hasDoubleCosetPolyAt` | `Data.isEigenform_of_hasHeckePolyAt` | 2 | lemma | `New/GaloisRep/LabelUniqueness.lean:13` |  |
| `Data.trace_doubleCosetAlgebraOnGood_eq` | `Data.trace_heckeOnGood_eq` | 2 | lemma | `New/Trace/GoodFormTransfer.lean:56` | For spaces V, V' satisfying `Data.HasRigidLabels`, with finite-dimensional spaces of forms of principal level g (by `HasGap`), each p in `Data.doubleCosetAlgebra` has the |
| `Data.twistedLValueProd` | `Data.heckeValueProd` | 2 | def | `New/Rows/Separation.lean:60` | The product, over the three pairs (ν, z) of `Data.linePair`, of `lValueProd`((νϑ^{±1})⁻¹, z) off the chosen places and Q; |
| `DoubleCosetSizes` | `HeckeSizes` | 2 | def | `New/TwistedHecke/Counting.lean:163` | Size conditions, with c = 2k(k+1)dN²+2: |
| `HasDoubleCosetPolyAt` | `HasHeckePolyAt` | 2 | def | `Lib/Weil/Unramified/SphericalHecke.lean:129` | At the split place w, K_w fixes f, each Hecke operator T_{w,j} acts on f by a scalar t_j, and P = Σ(−1)^j q_w^{j(j−1)/2} t_j X^{n−j}. |
| `HasDoubleCosetPolyAt.isMonicOfDegree` | `HasHeckePolyAt.isMonicOfDegree` | 2 | lemma | `Lib/GaloisRep/Main/HeckeOperatorOfFunction.lean:19` |  |
| `IsBiInvariant.convolutionAction_adjoint` | `IsBiInvariant.heckeFun_adjoint` | 2 | lemma | `Lib/General/LinearAlgebra/ColumnLattices.lean:129` | Let O be a valuation subring of a field F, K = GL_n(O), f K-bi-invariant on finitely many cosets, B a GL_n(F)-invariant pairing, σ-semilinear in the first variable. |
| `IsBiInvariant.convolutionAction_comm` | `IsBiInvariant.heckeFun_comm` | 2 | lemma | `Lib/General/LinearAlgebra/ColumnLattices.lean:145` | Gelfand's trick: |
| `IsBiInvariant.convolutionAction_mem` | `IsBiInvariant.heckeFun_mem` | 2 | lemma | `Lib/Adelic/Hecke/HeckeBasic.lean:102` |  |
| `IsExponent.apply_partialCosetOperator` | `IsExponent.apply_partialHecke` | 2 | lemma | `Lib/LocalGL/Iwahori/HeckeCounts.lean:157` | Satake's formula, in stages: |
| `IsIdeleClassCharOfType` | `IsHeckeOfType` | 2 | def | `Lib/ClassField/HeckeL/EulerProduct.lean:109` | The character ψ of the finite ideles is the finite part of a Hecke character of type n: |
| `IsIdeleClassCharOfType.eulerProd_ne_zero` | `IsHeckeOfType.eulerProd_ne_zero` | 2 | lemma | `Lib/ClassField/HeckeL/HeckeContinuation.lean:184` | For a Hecke character ψ of a number field with ψ² ≠ 1 and a finite set S of primes, the partial L-function L^S(s, ψ) does not vanish at any real s ≥ 1. |
| `IsIdeleClassCharOfType.exists_analyticAt_one_eulerProd` | `IsHeckeOfType.exists_analyticAt_one_eulerProd` | 2 | lemma | `Lib/ClassField/HeckeL/HeckeContinuation.lean:107` | Hecke's theorem at s = 1: |
| `IsIdeleClassCharOfType.exists_hasPrimeDensity` | `IsHeckeOfType.exists_hasPrimeDensity` | 2 | lemma | `Lib/ClassField/HeckeL/HeckeContinuation.lean:167` | For a Hecke character ψ ≠ 1 and S finite, L^S(s, ψ) is continuous on real s ≥ 1, and the ψ(ϖ_v), v ∉ S, have density −m on primes of degree one for some integer m ≥ 0, wi |
| `IsIdeleClassCharOfType.ne_one` | `IsHeckeOfType.ne_one` | 2 | lemma | `Lib/ClassField/HeckeL/HeckeContinuation.lean:49` | Over a CM field K, if ψ is the finite part of a Hecke character of type n and n ≠ 0, then ψ is not the trivial character. |
| `IsIdeleClassCharOfType.norm_eq_one` | `IsHeckeOfType.norm_eq_one` | 2 | lemma | `Lib/ClassField/HeckeL/HeckeContinuation.lean:36` | A Hecke character ψ of type n on the finite ideles of K is unitary: |
| `IsIdeleClassCharOfType.norm_ideleClassCharCoeff_le` | `IsHeckeOfType.norm_heckeCoeff_le` | 2 | lemma | `Lib/ClassField/HeckeL/HeckeContinuation.lean:41` |  |
| `IsIdeleClassCharOfType.pow` | `IsHeckeOfType.pow` | 2 | lemma | `Lib/ClassField/HeckeL/HeckeContinuation.lean:44` |  |
| `IsIdeleClassCharOfType.tate_integral` | `IsHeckeOfType.tate_integral` | 2 | lemma | `Lib/ClassField/HeckeL/HeckeContinuation.lean:59` | Tate's finite integral: |
| `IsIdeleClassCharOfType.toAlgebraic` | `IsHeckeOfType.toAlgebraic` | 2 | def | `Lib/ClassField/HeckeL/AutCharLFunction.lean:24` | For ψ a character of finite ideles of type m(Φ_w) − m(Φ̄_w), with m(Φ_w) + m(Φ̄_w) = k constant, the algebraic Hecke character ψ\|·\|^{k/2} of infinity type m. |
| `IsIdeleClassCharOfType.toAlgebraic_locIdele` | `IsHeckeOfType.toAlgebraic_locIdele` | 2 | lemma | `Lib/ClassField/HeckeL/AutCharLFunction.lean:32` |  |
| `IsNullAlgebraElem` | `IsNullHecke` | 2 | def | `Lib/General/Geometry/Lefschetz.lean:174` | If b is supported on regular elements, finitely many marked pairs contribute and, for all α ∈ O_E^ν, the b-weighted z^h-coefficients of the local terms `localTerm` at 2α  |
| `IsOperatorOf.convolutionAction_mul` | `IsOperatorOf.heckeFun_mul` | 2 | lemma | `Lib/GaloisRep/Main/HeckeOperatorOfFunction.lean:46` |  |
| `IsRegularAlgebraElem` | `IsRegularHecke` | 2 | def | `Lib/Shimura/IntegralModel/NeatLevel.lean:170` | Regularity of f: |
| `IsUnitary.le_span_doubleCoset_eigenvectors` | `IsUnitary.le_span_hecke_eigenvectors` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:105` | Spectral theorem for Hecke operators: |
| `Isotypic.doubleCosetEigenvalues` | `Isotypic.heckeEigenvalues` | 2 | abbrev | `Lib/Adelic/CuspForms/BaseLevel.lean:59` | A chosen system of Hecke eigenvalues, one sequence for each finite place, whose isotypic space is x. |
| `Isotypic.doubleCosetPolyAt` | `Isotypic.heckePolyAt` | 2 | abbrev | `Lib/Adelic/CuspForms/BaseLevel.lean:63` | The Hecke polynomial at w, of degree the rank n, formed from the chosen eigenvalues of the isotypic space x at w. |
| `LevelPlaces.LevelForm.innerAt_doubleCosetPolyOnForms` | `LevelPlaces.LevelForm.innerAt_heckePolyOnForms` | 2 | lemma | `New/Selmer/FitTwists.lean:18` | For a place w ≠ w̄ at which the Hecke polynomial operators `AuxPair.doubleCosetPolyOnForms` are defined, the adjoint of H_w(X) for the σ-conjugate pairing `LevelPlaces.Le |
| `Model.isNullAlgebraElem_of_isNullFamily` | `Model.isNullHecke_of_isNullFamily` | 2 | lemma | `Lib/General/Geometry/Lefschetz.lean:190` | Let 𝔑 be neat and b in the Hecke algebra, with function f on cosets. |
| `TwistingData.hasType_twisted_doubleCosetOperator` | `TwistingData.hasType_twisted_hecke` | 2 | lemma | `New/TwistedHecke/ElementaryDivisors.lean:217` | Elementary divisors of the twisted Hecke operator (AF)(c) = ∑_b (u_e ⊗ (ρ(g_e) p^{depth} ρ(γ_b))ᵀ) F(src e), e = (c,b), the γ_b representing the cosets 𝒫γ of the parahori |
| `apply_convolutionAction` | `apply_heckeFun` | 2 | lemma | `Lib/Adelic/Hecke/HeckeBasic.lean:79` |  |
| `asAlgebraHom_tauDoubleCosetElem_comm` | `asAlgebraHom_tauHecke_comm` | 2 | lemma | `Lib/Shimura/HeckeTower/WildType.lean:150` |  |
| `coeff_doubleCosetPoly` | `coeff_heckePoly` | 2 | lemma | `Lib/GaloisRep/Main/HeckeOperatorOfFunction.lean:15` |  |
| `convolutionAction` | `heckeFun` | 2 | def | `Lib/General/LinearAlgebra/PartialDerivComm.lean:97` | For a function f on G, the operator ∑ f(g)π(g), summed over chosen representatives g of G/K (zero if infinitely many terms are nonzero): |
| `convolutionAction_basicDoubleCoset_inv` | `heckeFun_basicDoubleCoset_inv` | 2 | lemma | `Lib/Weil/Unramified/HeckeGL.lean:172` | For v fixed by K = GL_n(O_w), the function g ↦ 1_D(g⁻¹), D = `basicDoubleCoset` j, sends v to ∑_U π(γ_U⁻¹)v, over the j-dimensional subspaces U of k_w^n, with k_w the res |
| `convolutionAction_comp` | `heckeFun_comp` | 2 | lemma | `Lib/Adelic/Hecke/HeckeBasic.lean:73` | Let a : |
| `convolutionAction_convolutionAction` | `heckeFun_heckeFun` | 2 | lemma | `Lib/Adelic/Hecke/HeckeBasic.lean:89` | Let f, f' be nonzero at finitely many representatives of G/K, f right K-invariant, v fixed by K. |
| `convolutionAction_eq_sum` | `heckeFun_eq_sum` | 2 | lemma | `Lib/Adelic/Hecke/HeckeBasic.lean:55` | Let f(gk) = f(g) for k in K, and v be fixed by K. |
| `convolutionAction_eq_sum_pullback` | `heckeFun_eq_sum_pullback` | 2 | lemma | `Lib/Adelic/Hecke/HeckeBasic.lean:64` | Let f(gk) = f(g) for k in K, v fixed by K, and θ : |
| `convolutionAction_mem_levelSpace` | `heckeFun_mem_levelSpace` | 2 | lemma | `Lib/Adelic/Hecke/HeckeBasic.lean:97` |  |
| `convolutionAction_mem_localGroupAlgebra` | `heckeFun_mem_localGroupAlgebra` | 2 | lemma | `Lib/Adelic/CuspForms/BaseLevel.lean:75` |  |
| `convolutionAction_sum` | `heckeFun_sum` | 2 | lemma | `Lib/Adelic/Hecke/HeckeBasic.lean:25` |  |
| `doubleCosetOperator` | `heckeCoset` | 2 | def | `Lib/General/LinearAlgebra/PartialDerivComm.lean:100` | The Hecke operator of the double coset KgK: |
| `doubleCosetOperatorFn` | `heckeCosetFn` | 2 | abbrev | `Lib/Shimura/IntegralModel/NeatLevel.lean:157` | For an element f = ∑ a_g [g] of the Hecke algebra of level 𝔑, the combination of cosets ∑ a_g [gK], K = K(𝔑): |
| `doubleCosetOperatorGL` | `heckeGL` | 2 | def | `Lib/Adelic/Unitary/SpaceDefs.lean:137` | The j-th Hecke operator on a representation π of GL_n(E_w): |
| `doubleCosetOperatorGL_dual` | `heckeGL_dual` | 2 | lemma | `Lib/Weil/Unramified/HeckeGL.lean:191` | Let ϖ be a uniformiser of E_w, n = i + j, and v fixed by GL_n(O_w). |
| `doubleCosetOperatorGL_eq_sum` | `heckeGL_eq_sum` | 2 | lemma | `Lib/Weil/Unramified/HeckeGL.lean:182` | For v fixed by GL_n(O_w) in a representation π of GL_n(E_w), the j-th Hecke operator sends v to ∑_U π(γ_Uᵀ)v, over the j-dimensional subspaces U of k_w^n, with k_w the re |
| `doubleCosetOperatorGL_zero` | `heckeGL_zero` | 2 | lemma | `Lib/Weil/Unramified/HeckeGL.lean:197` |  |
| `doubleCosetOperator_mem_parahoricEigenspace` | `heckeCoset_mem_parahoricEigenspace` | 2 | lemma | `Lib/LocalGL/Iwahori/HeckeOnLineStabiliser.lean:31` | For smooth ρ, a uniformiser ϖ and any function χ, the pro-p Iwahori Hecke operator of diag(ϖ,1,…,1) preserves the pro-p Iwahori fixed vectors on which each integral k fix |
| `doubleCosetOperator_mulSingle_zero_eq` | `heckeCoset_mulSingle_zero_eq` | 2 | lemma | `Lib/LocalGL/Iwahori/HeckeCounts.lean:61` |  |
| `doubleCosetPoly` | `heckePoly` | 2 | def | `Lib/Weil/Unramified/SphericalHecke.lean:122` | For natural numbers q, N and a sequence t in a commutative ring, the polynomial Σ_{j=0}^{N} (−1)^j q^{j(j−1)/2} t_j X^{N−j}. |
| `doubleCosetPolyCoeff` | `heckePolyCoeff` | 2 | abbrev | `Lib/Adelic/Adeles/IdeleHilbert90.lean:27` | The number (−X)^d q^{d(d−1)/2} attached to a subspace U of k^n of dimension d, with q the number of elements of the field k (0 if k is infinite). |
| `doubleCosetPolyEval` | `heckePolyEval` | 2 | def | `Lib/Weil/Unramified/SphericalHecke.lean:157` | For a sequence t_i in a complex vector space and X ∈ ℂ, the sum ∑_{i=0}^{n} (−X)^i q^{binom(i,2)} t_i, with q the norm of w. |
| `doubleCosetPolyOp` | `heckePolyOp` | 2 | def | `Lib/Weil/Unramified/SphericalHecke.lean:164` | The Hecke polynomial at w as an operator on π: |
| `doubleCosetPolyOp_adjoint` | `heckePolyOp_adjoint` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:226` | Let w be split and B a G_f-invariant pairing of π and π', σ-semilinear in the first variable. |
| `doubleCosetPolyOp_eq_sum` | `heckePolyOp_eq_sum` | 2 | lemma | `Lib/Weil/Unramified/HeckeTransfer.lean:32` |  |
| `doubleCoset_dominant_eq_iwahoriDegree_smul` | `hecke_dominant_eq_iwahoriDegree_smul` | 2 | lemma | `Lib/LocalGL/Iwahori/HeckeCounts.lean:26` | For ρ a smooth representation of GL_N(E_w), t dominant and x fixed by the pro-p Iwahori subgroup I₁, the Hecke operator of the double coset I₁tI₁ sends x to ∏_{i<j} \|t_j/ |
| `doubleCoset_eq_frob_on_parahoricEigenspace` | `hecke_eq_frob_on_parahoricEigenspace` | 2 | lemma | `Lib/GaloisRep/LocalGlobal/TypeFrobenius.lean:47` | Let y in x be pro-p-Iwahori fixed at w ∤ ℓ, the line stabiliser acting by χ of the top left entry, χ(u) ≠ 0, χ(u)^(n!) ≠ 1. |
| `doubleCoset_transfer_of_equivariant` | `hecke_transfer_of_equivariant` | 2 | lemma | `Lib/Weil/Unramified/HeckeTransfer.lean:86` | Hecke transfer: |
| `doubleCoset_transfer_of_pairing` | `hecke_transfer_of_pairing` | 2 | lemma | `Lib/Weil/Unramified/HeckeTransfer.lean:102` | Let w be split, ranks n of S, n + k of T, a, b unramified and f the vacuum at w, B bilinear, ρ(h)B(f,v) = B(ω(g,h)f, π(g)v) for finite g, h, and v K_w-fixed. |
| `eq_zero_of_doubleCosetPolyOp_eq_zero` | `eq_zero_of_heckePolyOp_eq_zero` | 2 | lemma | `New/SiegelWeil/DescentsVanishPlanes.lean:17` | Let F be a bounded function on the adelic unitary group of rank m, spherical at a split place w and killed by the Hecke polynomial at w evaluated at X. |
| `eval_doubleCosetPoly` | `eval_heckePoly` | 2 | lemma | `Lib/Adelic/CuspForms/HeckePolyEval.lean:8` |  |
| `eventually_doubleCosetPoly_eq_string_mul` | `eventually_heckePoly_eq_string_mul` | 2 | lemma | `New/Selmer/HeckeString.lean:68` | Let the normalised representation u of an eigenform have integral characteristic polynomials, all with root 1. |
| `exists_commuting_doubleCoset_family` | `exists_commuting_hecke_family` | 2 | lemma | `Lib/GaloisRep/BaseChange/TwistedTraceSum.lean:28` | At a level L ≤ K_0 given by L₀ at S and B ∩ C elsewhere, commuting Hecke operators D_j at S and the T_{u,i} at spherical split u off S ∪ S̄ preserve π^L and commute; |
| `exists_doubleCoset_stable_matching` | `exists_hecke_stable_matching` | 2 | lemma | `Lib/GaloisRep/BaseChange/BaseChangeWeight.lean:62` | For a step E'/E, σ ≠ 1 and a set S of split matched places (`IsMatched`), some set of matching pairs (`IsMatchingPairAbove`) contains the pair of level indicators and, fo |
| `exists_iwahoriDoubleCosetHom_injective` | `exists_iwahoriHeckeHom_injective` | 2 | lemma | `Lib/LocalGL/Iwahori/IwahoriInjective.lean:82` | For F with a uniformiser and a smooth representation of GL_N(F), there is a strictly dominant t such that U_t is injective on the vectors fixed by the pro-p Iwahori subgr |
| `exists_local_doubleCoset_element` | `exists_local_hecke_element` | 2 | lemma | `Lib/Shimura/Transfer/PELDataExistence.lean:45` | Let 𝔑 ≠ 0, w̄ ∤ 𝔑, K(𝔑) ∩ GL(E_w) ≤ ker χ ≤ J ≤ GL(O_w), z central, zt in `GUPlus`. |
| `exists_padicModel_doubleCoset_contraction` | `exists_padicModel_hecke_contraction` | 2 | lemma | `Lib/GaloisRep/WeightCongruence/WeightCongruence.lean:213` | For w split there are a ≠ 0 (−1 if w ∤ l) and a linear T not increasing sup norms with TF = a·ι(P.coeff j)·F, F = `padicModel` κ κ' M f, whenever f has Hecke polynomial P |
| `exists_splitDoubleCosetOperator_eq_smul` | `exists_heckeSplit_eq_smul` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:251` | At a split place w, for every p there are scalars t_i such that each vector y with Hecke eigensystem p at w satisfies T_{w,i} y = t_i y for all i. |
| `exists_theta_lift_doubleCosetPoly` | `exists_theta_lift_heckePoly` | 2 | lemma | `Lib/GaloisRep/EvenRank/ThetaLift.lean:26` | Theta lift: |
| `hasDoubleCosetPolyAt_iff` | `hasHeckePolyAt_iff` | 2 | lemma | `Lib/GaloisRep/LocalGlobal/LocalTranslates.lean:30` | A form f has Hecke polynomial P at a split place w if and only if K_w fixes f and there are scalars t_j with T_{w,j} f = t_j f for all j and P = Σ(−1)^j q_w^{j(j−1)/2} t_ |
| `hasDoubleCosetPolyAt_iff_localFormRep` | `hasHeckePolyAt_iff_localFormRep` | 2 | lemma | `Lib/GaloisRep/LocalGlobal/LocalTranslates.lean:98` | At a split place w, a form x has Hecke polynomial P if and only if, in the local representation of GL_n(E_w) on forms, GL_n(O_w) fixes x, the j-th Hecke operator scales x |
| `hasDoubleCosetPolyAt_of_mem_eigenformsAt` | `hasHeckePolyAt_of_mem_eigenformsAt` | 2 | lemma | `Lib/Adelic/CuspForms/BaseLevel.lean:80` |  |
| `ideleClassCharCoeff` | `heckeCoeff` | 2 | def | `Lib/ClassField/HeckeL/EulerProduct.lean:118` | The function on finite places sending v outside S to the value of ψ at the local idele of the chosen uniformiser at v, and v in S to 0. |
| `isRoot_doubleCoset_string` | `isRoot_hecke_string` | 2 | lemma | `New/Selmer/HeckeString.lean:52` | Let every g have eigenvalue 1 on the normalised representation of the eigenform f. |
| `isScalarFrame_subspaceIsogeny` | `isScalarFrame_heckeIsogeny` | 2 | lemma | `Lib/Shimura/IntegralModel/UniversalPoints.lean:91` |  |
| `isSphericalWith_of_splitDoubleCosetOperator` | `isSphericalWith_of_heckeSplit` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:211` |  |
| `isSphericalWith_trivialDoubleCosetPoly` | `isSphericalWith_trivialHecke` | 2 | lemma | `Lib/Weil/Unramified/HeckeTransfer.lean:42` | At a split place w of norm q, a vector fixed by the finite adelic unitary group of rank n is spherical, and the Hecke polynomial acts on it by ∏_{l<n}(1 − q^l X). |
| `iwahoriDoubleCosetHom` | `iwahoriHeckeHom` | 2 | def | `Lib/Adelic/Unitary/CongruenceLevel.lean:342` | The monoid homomorphism t ↦ U_t from dominant torus elements to endomorphisms of the vectors fixed by the pro-p Iwahori subgroup. |
| `map_convolutionAction` | `map_heckeFun` | 2 | lemma | `Lib/Adelic/Hecke/HeckeBasic.lean:31` |  |
| `map_doubleCosetPolyOp` | `map_heckePolyOp` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:218` |  |
| `map_splitDoubleCosetOperator` | `map_heckeSplit` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:43` |  |
| `orthogonal_mem_invtSubmodule_doubleCoset` | `orthogonal_mem_invtSubmodule_hecke` | 2 | lemma | `New/Selmer/HeckeStableSubspaces.lean:112` |  |
| `partialCosetOperator` | `partialHecke` | 2 | def | `Lib/LocalGL/Iwahori/HeckeCounts.lean:73` | The sum of ρ(g) over the lattices g𝒪^N of `partialCosets` r j: |
| `partialCosetOperator_dual` | `partialHecke_dual` | 2 | lemma | `Lib/LocalGL/Iwahori/HeckeCounts.lean:172` | Duality of lattices. |
| `partialCosetOperator_hyperplane_count` | `partialHecke_hyperplane_count` | 2 | lemma | `Lib/LocalGL/Iwahori/HeckeCounts.lean:112` | Let T^r_j be the Hecke operator of `partialCosets` r j, x fixed by GL_N(𝒪_w), b diagonal with ϖ at index r (from 0), 1 elsewhere, and ψ linear, invariant under the k⁻¹ ∈  |
| `partialCosetOperator_mem_levelSpace` | `partialHecke_mem_levelSpace` | 2 | lemma | `Lib/LocalGL/Iwahori/HeckeCounts.lean:100` |  |
| `partialCosetOperator_top_eq_zero` | `partialHecke_top_eq_zero` | 2 | lemma | `Lib/LocalGL/Iwahori/HeckeCounts.lean:94` |  |
| `partialCosetOperator_zero_eq_doubleCosetOperatorGL` | `partialHecke_zero_eq_heckeGL` | 2 | lemma | `Lib/LocalGL/Iwahori/HeckeCounts.lean:90` | T⁰_j = T_j: |
| `partialCosetOperator_zero_right` | `partialHecke_zero_right` | 2 | lemma | `Lib/LocalGL/Iwahori/HeckeCounts.lean:103` |  |
| `splitDoubleCosetOperator` | `heckeSplit` | 2 | def | `Lib/Weil/Unramified/SphericalHecke.lean:24` | The Hecke operator T_{w,j} at a split place w: |
| `splitDoubleCosetOperator_adjoint` | `heckeSplit_adjoint` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:76` | The adjoint of T_{w,j} is T_{w̄,j}: |
| `splitDoubleCosetOperator_comm` | `heckeSplit_comm` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:90` | For split places w and u and a vector v fixed by the maximal compact groups at w, w̄ and at u, ū, the Hecke operators commute on v: |
| `splitDoubleCosetOperator_comm_of_atPlace_mem` | `heckeSplit_comm_of_atPlace_mem` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:68` |  |
| `splitDoubleCosetOperator_comm_of_trivialOn` | `heckeSplit_comm_of_trivialOn` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:47` |  |
| `splitDoubleCosetOperator_comp_baseChangeGf` | `heckeSplit_comp_baseChangeGf` | 2 | lemma | `Lib/GaloisRep/BaseChange/BaseChangeWeight.lean:46` |  |
| `splitDoubleCosetOperator_dual` | `heckeSplit_dual` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:65` |  |
| `splitDoubleCosetOperator_mem_levelSpace` | `heckeSplit_mem_levelSpace` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:84` | Let w be split, v spherical at w, K a subgroup of K₀ and χ a character of K. |
| `splitDoubleCosetOperator_mem_of_doubleCosetPolyOp` | `heckeSplit_mem_of_heckePolyOp` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:243` |  |
| `splitDoubleCosetOperator_star` | `heckeSplit_star` | 2 | lemma | `Lib/Weil/Unramified/SphericalHecke.lean:56` | For w split and v fixed by the maximal compact group at w, w̄, T_{w̄,j} v is the action on v, through GL_n(E_w) at w, of the function g ↦ indicator of the double coset of |
| `subspaceIsogeny` | `heckeIsogeny` | 2 | def | `Lib/Shimura/IntegralModel/NeatLevel.lean:125` | For a subspace U of k_vⁿ of dimension r, the conjugate of the r-th power of `unifNorm` at v, inverted, times `conjAtSplit` of the transpose of `basicCosetRep` U. |
| `subspaceIsogenySum` | `heckeSum` | 2 | def | `Lib/Shimura/IntegralModel/NeatLevel.lean:142` | The element τ_{v,j} of the group ring over k: |
| `subspaceIsogeny_inv_at_eq_basicCosetRep` | `heckeIsogeny_inv_at_eq_basicCosetRep` | 2 | lemma | `Lib/Shimura/IntegralModel/UniversalPoints.lean:82` |  |
| `subspaceIsogeny_inv_mulVec_of_ne` | `heckeIsogeny_inv_mulVec_of_ne` | 2 | lemma | `Lib/Shimura/IntegralModel/UniversalPoints.lean:86` |  |
| `subspaceIsogeny_mem_GUPlus` | `heckeIsogeny_mem_GUPlus` | 2 | lemma | `Lib/Shimura/HeckeTower/WildType.lean:114` | At a split place w, the element `subspaceIsogeny` attached to w and any subspace U is a similitude with integral inverse. |
| `subspaceIsogeny_torsionClass` | `heckeIsogeny_torsionClass` | 2 | lemma | `Lib/Shimura/IntegralModel/UniversalPoints.lean:96` |  |
| `sum_doubleCosetPolyCoeff_smul_pairOscillator` | `sum_heckePolyCoeff_smul_pairWeil` | 2 | lemma | `Lib/Weil/Unramified/HeckeTransfer.lean:61` | Let w be split, f vacuum at w, a, b unramified there. |
| `tauDoubleCosetElem` | `tauHecke` | 2 | def | `Lib/Shimura/HeckeTower/WildType.lean:144` | For a safe split place w and j in ℕ, the element τ_{w,j} as a member of the Hecke algebra of level K(𝔑) over k. |
| `trivialDoubleCosetPoly` | `trivialHecke` | 2 | abbrev | `Lib/Adelic/Adeles/IdeleHilbert90.lean:24` | For natural numbers q, m and a complex number X, the product of 1 − q^l·X over 0 ≤ l < m. |

## Weil representation (round 2) (113)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `ArrowPair.zeroTerm_splitting_tripleOscillator` | `ArrowPair.zeroTerm_splitting_tripleWeil` | 2 | lemma | `New/Seesaw/EdgePair.lean:179` | The constant term along `ArrowPair.splitting` intertwines the action of U(X) × U(X') × U(X₀) through V, V', V'' with the action of (g, g', D.embX k) for X, X', X'', both  |
| `AuxPair.pairOscillator_fockDatum` | `AuxPair.pairWeil_fockDatum` | 2 | lemma | `New/Forms/AuxiliaryPair.lean:147` | For x in the real group of V and k in the level of the auxiliary pair, ω(1, (x, k)) sends J(ξ) to χ(k) J(ρ(x)ξ), where J(ξ) is the datum `AuxPair.fockDatum` at the conjug |
| `AuxPair.pairOscillator_upsilon` | `AuxPair.pairWeil_upsilon` | 2 | lemma | `New/Forms/AuxiliaryPair.lean:51` | Let k, k' lie in K₀ for W, V, with k' reducing to diag(k, 1) at M, 1 at Q, times j in `auxLevel` (first block 1 at M). |
| `AuxPair.realPairOscillator_harmonicPoly` | `AuxPair.realPairWeil_harmonicPoly` | 2 | lemma | `New/Forms/AuxiliaryPair.lean:100` | In the real Weil representation of the auxiliary pair with weights r₋ and any γ', a real point y of U(V) sends the Fock vector of the harmonic polynomial P at conj(ξ) to  |
| `DividedLattice.oscillatorScalar` | `DividedLattice.weilScalar` | 2 | def | `New/Rows/GluedFormTheta.lean:161` | The number χ(δ)\|δ\|^(−r/2), with δ the idele equal to det γ at the chosen places and 1 elsewhere, r the rank of W, χ = `AutChar.spaceChar` of O.a and r. |
| `Heisenberg.IsVacuum.conj_delta_mul_oscillatorRep_vacElem` | `Heisenberg.IsVacuum.conj_delta_mul_weilRep_vacElem` | 2 | lemma | `Lib/Weil/Construction/WeilOperators.lean:84` |  |
| `Heisenberg.IsVacuum.continuous_oscillatorRep` | `Heisenberg.IsVacuum.continuous_weilRep` | 2 | lemma | `Lib/Weil/Construction/WeilOperators.lean:87` |  |
| `Heisenberg.IsVacuum.modelInner_oscillatorOp` | `Heisenberg.IsVacuum.modelInner_weilOp` | 2 | lemma | `Lib/Weil/Construction/WeilOperators.lean:53` |  |
| `Heisenberg.IsVacuum.modelInner_oscillatorRep` | `Heisenberg.IsVacuum.modelInner_weilRep` | 2 | lemma | `Lib/Weil/Construction/WeilOperators.lean:72` |  |
| `Heisenberg.IsVacuum.oscillatorOp` | `Heisenberg.IsVacuum.weilOp` | 2 | def | `Lib/Weil/Construction/WeilOperators.lean:23` | For an action B with any cocycle c and multiplier Δ, and g in G, the bounded operator v ↦ Δ(g) ∫ v(y) ρ(gy)vac dμ(y) on the reproducing space. |
| `Heisenberg.IsVacuum.oscillatorOp_mul` | `Heisenberg.IsVacuum.weilOp_mul` | 2 | lemma | `Lib/Weil/Construction/WeilOperators.lean:50` | Cocycle relation for the Weil operators ω attached to a vacuum e and an action with cocycle c: |
| `Heisenberg.IsVacuum.oscillatorOp_one` | `Heisenberg.IsVacuum.weilOp_one` | 2 | lemma | `Lib/Weil/Construction/WeilOperators.lean:45` |  |
| `Heisenberg.IsVacuum.oscillatorOp_triple` | `Heisenberg.IsVacuum.weilOp_triple` | 2 | lemma | `Lib/Weil/Construction/WeilOperators.lean:33` |  |
| `Heisenberg.IsVacuum.oscillatorRep` | `Heisenberg.IsVacuum.weilRep` | 2 | def | `Lib/Weil/Construction/WeilOperators.lean:69` | The Weil representation: |
| `Heisenberg.IsVacuum.oscillatorRep_eq_integral` | `Heisenberg.IsVacuum.weilRep_eq_integral` | 2 | lemma | `Lib/Weil/Construction/WeilOperators.lean:81` |  |
| `Heisenberg.IsVacuum.oscillatorRep_heisOp` | `Heisenberg.IsVacuum.weilRep_heisOp` | 2 | lemma | `Lib/Weil/Construction/WeilOperators.lean:77` |  |
| `Heisenberg.OrthogonalSum.oscillatorRep_tmul` | `Heisenberg.OrthogonalSum.weilRep_tmul` | 2 | lemma | `Lib/Weil/Construction/OrthogonalSum.lean:101` |  |
| `IsFrobeniusPowerPair` | `IsWeilPair` | 2 | def | `Lib/PadicHodge/Crystalline/Defs.lean:60` | (s, m) is a Weil pair: |
| `IsFrobeniusPowerPair.eq_pow_of_isFrob` | `IsWeilPair.eq_pow_of_isFrob` | 2 | lemma | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:33` | If (s, m) is a Weil pair and s⁻¹ acts as x ↦ x^q modulo the maximal ideal of the valuation ring of Q̄_p, then q = p^m; |
| `IsFrobeniusPowerPair.inv` | `IsWeilPair.inv` | 2 | lemma | `Lib/PadicHodge/Crystalline/RegularityFrobenius.lean:44` |  |
| `IsFrobeniusPowerPair.mul` | `IsWeilPair.mul` | 2 | lemma | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:24` | Weil pairs multiply: |
| `IsFrobeniusPowerPair.pow` | `IsWeilPair.pow` | 2 | lemma | `Lib/PadicHodge/WachKisin/KummerChartExists.lean:27` |  |
| `IsFrobeniusPowerPair.smul_eq_of_fixed_nearOne` | `IsWeilPair.smul_eq_of_fixed_nearOne` | 2 | lemma | `Lib/PadicHodge/Crystalline/RegularityFrobenius.lean:119` | Let j have open image and let (j(s), m) be a Weil pair. |
| `IsSplitLevel.pairOscillatorFinite_name` | `IsSplitLevel.pairWeilFinite_name` | 2 | lemma | `New/Seesaw/NamesAtSplitLevel.lean:430` | Let g, k be supported on P ∪ P̄ and f a function of residue matrices mod N. |
| `LValueData.theta_pairOscillator_fockDatum` | `LValueData.theta_pairWeil_fockDatum` | 2 | lemma | `New/Exchange/AlgebraicPartDefs.lean:178` |  |
| `Lift.TameChart.isFrobeniusPowerPair_tameGen` | `Lift.TameChart.isWeilPair_tameGen` | 2 |  | `New/Lift/SparseThickLetters.lean:30` |  |
| `Oscillator.normNegOne` | `Weil.normNegOne` | 2 | def | `Lib/Adelic/Witt/SpaceOperations.lean:180` | The chosen element of norm −1 of Ô, the finite part of `normNegOneIdele`, as a unit with inverse minus its conjugate. |
| `OscillatorData` | `WeilData` | 2 | class | `Lib/General/NumberTheory/UpsilonValues.lean:30` | Weil data on a stably unramified E: |
| `OscillatorData.baseChange_upsilonU1` | `WeilData.baseChange_upsilonU1` | 2 | lemma | `Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean:62` | The base change x ↦ υ(x/x̄) of the restriction of the splitting character υ to U(1)(𝔸) equals the Hecke character υ². |
| `OscillatorData.charUnramifiedAt_upsilon` | `WeilData.charUnramifiedAt_upsilon` | 2 | lemma | `Lib/ClassField/HeckeL/AutCharLFunction.lean:46` |  |
| `OscillatorData.conj_scaleIdele_mul` | `WeilData.conj_scaleIdele_mul` | 2 | lemma | `Lib/Weil/MixedModel/AdelicSum.lean:239` |  |
| `OscillatorData.exists_chiFin_pow_eq_prod` | `WeilData.exists_chiFin_pow_eq_prod` | 2 | lemma | `Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean:70` | For Weil data on E and a finite idele x, there are n > 0 and y ∈ E^× such that xⁿ and y have the same valuation at every finite place and (υ(x)\|x\|^(−1/2))ⁿ = ∏_v Φ_v(ȳ),  |
| `OscillatorData.hasWeight_upsilonU1_pow` | `WeilData.hasWeight_upsilonU1_pow` | 2 | instance | `Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean:49` |  |
| `OscillatorData.hasWeight_upsilonU1_zpow` | `WeilData.hasWeight_upsilonU1_zpow` | 2 | instance | `Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean:46` |  |
| `OscillatorData.im_pos` | `WeilData.im_pos` | 2 |  | `Lib/General/NumberTheory/UpsilonValues.lean:33` |  |
| `OscillatorData.isIntegral_traceOne` | `WeilData.isIntegral_traceOne` | 2 |  | `Lib/General/NumberTheory/UpsilonValues.lean:36` |  |
| `OscillatorData.j` | `WeilData.j` | 2 |  | `Lib/General/NumberTheory/UpsilonValues.lean:31` |  |
| `OscillatorData.j_ne_zero` | `WeilData.j_ne_zero` | 2 | lemma | `Lib/General/NumberTheory/UpsilonValues.lean:58` |  |
| `OscillatorData.norm_map_chiFin` | `WeilData.norm_map_chiFin` | 2 | lemma | `Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean:79` |  |
| `OscillatorData.scaleIdele` | `WeilData.scaleIdele` | 2 | def | `Lib/General/NumberTheory/UpsilonValues.lean:49` | The idele whose component at each infinite place τ is (2π Im τȷ)^(-1/2) and whose finite part is α. |
| `OscillatorData.self_dual` | `WeilData.self_dual` | 2 |  | `Lib/General/NumberTheory/UpsilonValues.lean:35` |  |
| `OscillatorData.star_j` | `WeilData.star_j` | 2 |  | `Lib/General/NumberTheory/UpsilonValues.lean:32` |  |
| `OscillatorData.traceOne` | `WeilData.traceOne` | 2 | def | `Lib/General/NumberTheory/UpsilonValues.lean:56` | The element c₀ = (1 − ȷ⁻¹)/2 of E, ȷ from the Weil data; |
| `OscillatorData.upsilonU1` | `WeilData.upsilonU1` | 2 | def | `Lib/Weil/Construction/PairDefs.lean:278` | The restriction of υ to the norm-one ideles, as a character of U(1)(𝔸) trivial on rational points. |
| `OscillatorData.upsilonU1_hasWeight` | `WeilData.upsilonU1_hasWeight` | 2 | instance | `Lib/ClassField/HeckeCharacter/SplittingCharOnU1.lean:43` |  |
| `OscillatorData.val_scaleIdele_fst` | `WeilData.val_scaleIdele_fst` | 2 | def | `Lib/General/NumberTheory/UpsilonValues.lean:49` | The idele whose component at each infinite place τ is (2π Im τȷ)^(-1/2) and whose finite part is α. |
| `OscillatorData.val_scaleIdele_snd` | `WeilData.val_scaleIdele_snd` | 2 | def | `Lib/General/NumberTheory/UpsilonValues.lean:49` | The idele whose component at each infinite place τ is (2π Im τȷ)^(-1/2) and whose finite part is α. |
| `OscillatorData.α` | `WeilData.α` | 2 |  | `Lib/General/NumberTheory/UpsilonValues.lean:34` |  |
| `OscillatorData.υ_inert` | `WeilData.υ_inert` | 2 |  | `Lib/General/NumberTheory/UpsilonValues.lean:37` |  |
| `PadicPlaceEmbedding.isFrobeniusPowerPair_zero_iff` | `PadicPlaceEmbedding.isWeilPair_zero_iff` | 2 | lemma | `Lib/GaloisRep/Main/LocalEmbedding.lean:74` |  |
| `Parameters.instOscillatorDataE` | `Parameters.instWeilDataE` | 2 | instance | `New/Data/WeilDataOfE.lean:214` | `-1/√(-d)`, `P.α s` and a splitting character `υ` are Weil data for `E`. |
| `Parameters.pairOscillator_mem_standardData` | `Parameters.pairWeil_mem_standardData` | 2 | lemma | `New/Curve/ConjugatesOfJets.lean:112` | For characters a, b with given weights and tame parts, the action ω of a pair (g,h) of finite points integral above p preserves the set Std_δ of data on Hom(I_n, I_{n'})  |
| `ReadsAt.pairOscillator_localDatum_of_mem_Kf` | `ReadsAt.pairWeil_localDatum_of_mem_Kf` | 2 | lemma | `Lib/Weil/DualPair/ThetaIntegralLaws.lean:63` |  |
| `Space.Splitting.homSource_zeroTerm_pairOscillator` | `Space.Splitting.homSource_zeroTerm_pairWeil` | 2 | lemma | `Lib/Weil/DualPair/PairSplitting.lean:299` | Suppose gk = km, m ∈ GL_p(𝔸), and gι = ιg₀ + kc. |
| `Space.Splitting.homTarget_zeroTerm_pairOscillator` | `Space.Splitting.homTarget_zeroTerm_pairWeil` | 2 | lemma | `Lib/Weil/DualPair/PairSplitting.lean:309` | Suppose gk = km, m ∈ GL_p(𝔸), and gι = ιg₀ + kc. |
| `Space.semilinear_intertwines_oscillator` | `Space.semilinear_intertwines_weil` | 2 | lemma | `Lib/CM/Reciprocity/SemilinearWeilLaw.lean:37` | Let L be σ-semilinear with values in 𝒲_f, Lϱ(x) = ϱ(bx)L on 𝒲_f, σψ₀(z) = ψ₀(bb̄z), R ∩ R̄ = ∅. |
| `Space.twistedPairOscillator` | `Space.twistedPairWeil` | 2 | abbrev | `Lib/Weil/Periods/BesselIntegral.lean:28` | The representation `pairOscillator` of U(V) × U(V′) on 𝒮(Hom(V, V′)) with twist (a ι)(det h)·(a ι′)(det g)⁻¹, where ι, ι′ index the bases of V, V′. |
| `Space.varrho_pairOscillator` | `Space.varrho_pairWeil` | 2 | lemma | `Lib/Weil/DualPair/PairSplitting.lean:201` |  |
| `arrowProduct_twistedPairOscillator` | `arrowProduct_twistedPairWeil` | 2 | lemma | `Lib/Weil/DualPair/TwoEdgesOnePair.lean:126` |  |
| `arrowTensor_map_liftOscillatorFin` | `arrowTensor_map_liftWeilFin` | 2 | lemma | `Lib/Weil/DualPair/TwoEdgesOnePair.lean:144` |  |
| `continuous_pairOscillator` | `continuous_pairWeil` | 2 | lemma | `Lib/Weil/DualPair/PairSplitting.lean:164` |  |
| `continuous_realPairOscillator` | `continuous_realPairWeil` | 2 | lemma | `Lib/Weil/DualPair/PairReal.lean:40` |  |
| `dataInner_pairOscillator` | `dataInner_pairWeil` | 2 | lemma | `Lib/Weil/DualPair/PairSplitting.lean:167` |  |
| `exists_level_pairOscillator` | `exists_level_pairWeil` | 2 | lemma | `Lib/Weil/DualPair/DatumLevel.lean:12` | Every f in the finite part of the data space of Hom(S,T) is fixed, under the representation `pairOscillator` with characters a, b, by K × K' for some open subgroups K, K' |
| `hasDerivAt_realOscillator` | `hasDerivAt_realWeil` | 2 | lemma | `Lib/Weil/Fock/OscillatorPair.lean:22` | If γ is a curve in U(ε) with γ(0) = 1 whose matrix has derivative Y at 0, then t ↦ ω₀(γ(t))v_P has derivative v_Q in 𝓕 at 0, where Q is the polynomial `oscillatorDeriv` ε |
| `isAdmissibleComb_oscillator_vacElem` | `isAdmissibleComb_weil_vacElem` | 2 | lemma | `New/Seesaw/MovedVacuumComb.lean:12` | Let g be finite, cC = Δ_f(g), and g(x + Ô^n) ⊂ A. |
| `isFrobeniusPowerPair_zero_iff` | `isWeilPair_zero_iff` | 2 | lemma | `Lib/PadicHodge/Crystalline/Defs.lean:64` | For s in G_p, (s, 0) is a Weil pair if and only if s lies in the inertia group of the valuation ring of Q̄_p. |
| `liftOscillatorFin` | `liftWeilFin` | 2 | abbrev | `Lib/Weil/DualPair/TwoEdgesOnePair.lean:98` | The Weil representation of the finite adelic U(V) × U(V') ∋ (g, h) on the finite part 𝒲_f of Hom(V,V'), twisted by (aυ^⌊rk V/2⌋)(det h) (aυ^⌊rk V'/2⌋)(det g)⁻¹. |
| `lineTerm_pairOscillator_levi` | `lineTerm_pairWeil_levi` | 2 | lemma | `Lib/Weil/DualPair/TwoLineTerms.lean:174` | If u = 1 or rk V = rk W, the Levi elements (u, g), (c, h) pass through `lineTerm`: |
| `mixedValue_splitOscillator` | `mixedValue_splitWeil` | 2 | lemma | `Lib/SiegelWeil/Formula/ZeroTermHeight.lean:105` |  |
| `nonempty_oscillatorData_of_unramified` | `nonempty_weilData_of_unramified` | 2 | lemma | `Lib/GaloisRep/BaseChange/WeilDataExtension.lean:100` | If E carries Weil data, so does every stably unramified CM extension L with compatible CM type such that no place v = v̄ of L divides the relative different. |
| `oscillatorDeriv` | `weilDeriv` | 2 | def | `Lib/General/LinearAlgebra/HuaIntegral.lean:57` | For signs ε, the complex-linear map from ι×ι matrices to operators on polynomials, u ↦ Σ_{a,b} u_{ab} A_a B_b. |
| `oscillatorMatrixCoeff` | `weilMatrixCoeff` | 2 | abbrev | `Lib/SiegelWeil/RallisInner/SharpData.lean:77` | The matrix coefficient g ↦ ⟨f′, ω(g, 1)f⟩ on the adelic unitary group of S, for ω = `pairOscillator` with characters 1 and b; |
| `oscillatorMultiplier` | `weilMultiplier` | 2 | def | `Lib/Weil/Construction/ThetaFunctional.lean:129` | The multiplier Δ(g) = Δ_f(g_f) ∏_τ conj(det d_τ) for g in G, d_τ the block of g_τ on the negative coordinates. |
| `oscillatorMultiplier_fromBlocks` | `weilMultiplier_fromBlocks` | 2 | lemma | `Lib/Weil/Construction/DataProduct.lean:108` | The multiplier Δ is multiplicative on blocks: |
| `oscillatorMultiplier_neg` | `weilMultiplier_neg` | 2 | lemma | `Lib/Weil/DualPair/PairSumNegation.lean:198` |  |
| `pairOscillator` | `pairWeil` | 2 | def | `Lib/Weil/Construction/PairDefs.lean:293` | The representation (g,h) ↦ a(det h) b(det g)⁻¹ ω(x ↦ hxg⁻¹) of the product of the two adelic unitary groups on the data space of Hom(S,T). |
| `pairOscillatorFinite` | `pairWeilFinite` | 2 | def | `Lib/Weil/CompactLift/BranchingPeriod.lean:39` | The representation of pairs (g, h) of finite adelic unitary elements on the finite part 𝒲_f of Hom(V,T), by restriction of `pairOscillator` with characters a, b. |
| `pairOscillatorFinite_apply_apply_coe` | `pairWeilFinite_apply_apply_coe` | 2 | def | `Lib/Weil/CompactLift/BranchingPeriod.lean:39` | The representation of pairs (g, h) of finite adelic unitary elements on the finite part 𝒲_f of Hom(V,T), by restriction of `pairOscillator` with characters a, b. |
| `pairOscillatorFinite_scalarFin` | `pairWeilFinite_scalarFin` | 2 | lemma | `New/Seesaw/NamesAtSplitLevel.lean:337` |  |
| `pairOscillator_apply` | `pairWeil_apply` | 2 | lemma | `Lib/Weil/DualPair/PairSplitting.lean:161` |  |
| `pairOscillator_boxProd_source` | `pairWeil_boxProd_source` | 2 | lemma | `Lib/Weil/DualPair/PairSumNegation.lean:236` | The Weil action of a pair respects a sum in the first space: |
| `pairOscillator_boxProd_target` | `pairWeil_boxProd_target` | 2 | lemma | `Lib/Weil/DualPair/PairSumNegation.lean:243` | If g is block diagonal with blocks g₁, g₂ along the splitting e of coordinates, then on Hom(T,V), ω_{a,bb'}(h,g)(f ⊠ f') = ω_{a,b}(h,g₁)f ⊠ ω_{a,b'}(h,g₂)f' for data f, f |
| `pairOscillator_eq_smul_of_projOn_eq` | `pairWeil_eq_smul_of_projOn_eq` | 2 | lemma | `Lib/Weil/DualPair/PairSumNegation.lean:75` |  |
| `pairOscillator_homHeisOp` | `pairWeil_homHeisOp` | 2 | lemma | `Lib/Weil/DualPair/TwoEdgesOnePair.lean:32` |  |
| `pairOscillator_integrated` | `pairWeil_integrated` | 2 | lemma | `Lib/Weil/DualPair/PairReal.lean:99` | If a has weight γ and b has weight γ' (with tame parts ψ, ψ'), then for real points x, y, ω_{a,b}(x,y)(v⊗f) = (Ω(x,y)v)⊗f, where Ω is the real Weil representation of the  |
| `pairOscillator_integrated_all` | `pairWeil_integrated_all` | 2 | lemma | `Lib/Weil/DualPair/PairReal.lean:114` |  |
| `pairOscillator_integrated_fin` | `pairWeil_integrated_fin` | 2 | lemma | `Lib/Weil/DualPair/PairReal.lean:104` |  |
| `pairOscillator_integrated_right` | `pairWeil_integrated_right` | 2 | lemma | `Lib/Weil/DualPair/PairReal.lean:110` |  |
| `pairOscillator_modDatum_Kf` | `pairWeil_modDatum_Kf` | 2 | lemma | `Lib/Weil/DualPair/TwoLineTerms.lean:67` | For integral finite k in U(S) and k′ in U(T), ω_{a,b}(k, k′) sends the datum (Ψ mod 𝔪, v) to a(det k′) b(det k)⁻¹ times the datum (x ↦ Ψ(k′⁻¹xk), v), with k, k′ reduced m |
| `pairOscillator_modDatum_single` | `pairWeil_modDatum_single` | 2 | lemma | `Lib/SiegelWeil/RallisInner/SharpData.lean:378` | Let k, k' be integral finite points of the two unitary groups and x = k'⁻¹yk modulo 𝔪. |
| `pairOscillator_name_of_mem` | `pairWeil_name_of_mem` | 2 | lemma | `Lib/Weil/DualPair/PairSumNegation.lean:100` | Let A ∩ Ā = ∅, Ψ be Schwartz–Bruhat above A, and g, h adelic with finite parts g_f, h_f integral at all finite places (in K₀). |
| `pairOscillator_name_on` | `pairWeil_name_on` | 2 | lemma | `Lib/Weil/DualPair/PairSumNegation.lean:88` | For A ∩ Ā = ∅, Ψ Schwartz–Bruhat above A, and finite g, h supported on A ∪ Ā: |
| `pairOscillator_negSource` | `pairWeil_negSource` | 2 | lemma | `Lib/Weil/DualPair/PairSumNegation.lean:209` | The negation map from data on Hom(S,T) to data on Hom(S⁻,T) carries ω_{a,b}(g,h) to ω_{a⁻¹υ^n, b⁻¹υ^(n')}(g.neg,h), with n, n' the ranks of S, T. |
| `pairOscillator_of_mem_Gamma` | `pairWeil_of_mem_Gamma` | 2 | lemma | `Lib/Weil/DualPair/PairSplitting.lean:172` | For rational points g of U(S) and h of U(T), every f in 𝒮(Hom(S,T)) and every adelic matrix x satisfy (ω_{a,b}(g,h)f)~(x) = f̃(h⁻¹xg). |
| `pairOscillator_stdRowDatum_eq_self` | `pairWeil_stdRowDatum_eq_self` | 2 | lemma | `Lib/SiegelWeil/Tower/LargeSideConstantTerm.lean:41` | A datum f with real part v, the standard function `stdRowDatum` at the places of 𝔠 and the vacuum elsewhere is fixed by the integral finite points k of U(V), when the cha |
| `projOn_pairOscillator` | `projOn_pairWeil` | 2 | lemma | `Lib/Weil/DualPair/PairSumNegation.lean:79` |  |
| `realInner_realPairOscillator_eq_holMinorsPi` | `realInner_realPairWeil_eq_holMinorsPi` | 2 | lemma | `Lib/Weil/Fock/ReproducingFormula.lean:36` |  |
| `realOscillator` | `realWeil` | 2 | abbrev | `Lib/Weil/Fock/FockTensor.lean:23` | The Weil representation of U(ε) on the Fock space 𝓕: |
| `realOscillator_piTensor` | `realWeil_piTensor` | 2 | lemma | `Lib/Weil/Fock/FockTensor.lean:191` |  |
| `realOscillator_vacVector_zero` | `realWeil_vacVector_zero` | 2 | lemma | `Lib/Weil/Fock/FockHarmonicCoeff.lean:40` |  |
| `realPairOscillator` | `realPairWeil` | 2 | def | `Lib/Weil/DualPair/PairReal.lean:35` | The real Weil representation of the pair with weights γ, γ′: |
| `realPairOscillator_apply_apply` | `realPairWeil_apply_apply` | 2 | def | `Lib/Weil/DualPair/PairReal.lean:35` | The real Weil representation of the pair with weights γ, γ′: |
| `realPairOscillator_fockLetters` | `realPairWeil_fockLetters` | 2 | lemma | `New/Forms/AuxiliaryPair.lean:91` | If the first weight is the number of negative signs of s, then (1, y), y in ∏_w U(n), acts on the Fock vector of `fockLetters` of F for sign c by substituting yᵀ (c = 1)  |
| `realPairOscillator_mem_span_pairedDetProd` | `realPairWeil_mem_span_pairedDetProd` | 2 | lemma | `Lib/Weil/Fock/ReproducingFormula.lean:64` |  |
| `realPairOscillator_polyVector` | `realPairWeil_polyVector` | 2 | lemma | `Lib/Weil/DualPair/PairReal.lean:55` | For x, y block diagonal for signs s, s′ of signatures (p,q), (p′,q′): |
| `realPairOscillator_schurCoeffPoly` | `realPairWeil_schurCoeffPoly` | 2 | lemma | `Lib/Weil/CompactLift/BranchingPeriod.lean:110` | For definite signs and κ satisfying `IsLiftWeight`, the real Weil representation of weights ea, eb at (x,y) sends the Fock vector of Aᵀ S_κ(z) ξ to that with A·conjWeylMa |
| `realPairOscillator_stackedDetProd` | `realPairWeil_stackedDetProd` | 2 | lemma | `New/Rows/RealMatching.lean:52` |  |
| `splitOscillator` | `splitWeil` | 2 | abbrev | `Lib/SiegelWeil/Formula/ZeroTermHeight.lean:21` | The Weil representation of the pair (S,T) on Hom(S,T) with characters υ^{⌊n/2⌋} and 1, where n is the rank of S. |
| `thetaIntegral_pairOscillator` | `thetaIntegral_pairWeil` | 2 | lemma | `Lib/Weil/DualPair/ThetaIntegralLaws.lean:68` |  |
| `theta_tripleOscillator_rat_mul` | `theta_tripleWeil_rat_mul` | 2 | lemma | `Lib/Weil/DualPair/TwoEdgesOnePair.lean:148` |  |
| `tripleOscillator` | `tripleWeil` | 2 | def | `Lib/Weil/DualPair/TwoEdgesOnePair.lean:89` | The Weil operator of (g₂, g₁ ⊕ g₃) on Hom(V', V⁻ ⊕ V''), times a_V(det g₂) a_{V'}(det g₁)⁻¹ b_{V'}(det g₃) b_{V''}(det g₂)⁻¹ υ(det g₁)^{rk V'} υ(det g₂)^{−rk V}, where a_ |
| `weightedNorm_realOscillator_le` | `weightedNorm_realWeil_le` | 2 | lemma | `Lib/Weil/Fock/MixedFockModel.lean:120` |  |

## Tate module (round 2) (12)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `IsAdmissible.cyclotomic_twist` | `IsAdmissible.tate_twist` | 2 | lemma | `Lib/PadicHodge/Crystalline/HodgeTateFrame.lean:83` | Tate twists: |
| `Lift.GalLattice.cyclotomicDual` | `Lift.GalLattice.tateDual` | 2 | abbrev | `Lib/PadicHodge/Herr/GaloisLattices.lean:35` | The twisted dual L^∨(1) = Hom_O(L, O(1)) of a lattice L, with Γ acting on O(1) through the cyclotomic character. |
| `Lift.exists_isKilledBy_cyclotomicDual_tensor` | `Lift.exists_isKilledBy_tateDual_tensor` | 2 | lemma | `Lib/PadicHodge/Crystalline/PairingDefs.lean:60` | Let j(s) lie in inertia, Y and L be potentially crystalline, and monic q, r in Z_p[X] kill (s,0) on Y and L. |
| `Lift.jump_cyclotomicDual` | `Lift.jump_tateDual` | 2 | lemma | `Lib/PadicHodge/Crystalline/PairingDefs.lean:21` | Let j(Γ) be open and L potentially crystalline. |
| `TorsionCoeff.rootsOfUnityAction` | `TorsionCoeff.tateAction` | 2 | def | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:93` | The action of the Tate module T on a coefficient M: |
| `TorsionCoeff.rootsOfUnityAction_comm` | `TorsionCoeff.tateAction_comm` | 2 | lemma | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:106` | For coefficients K along g and M' along g∘φ, every class T in total Ext(K∘φ, M') commutes with the actions `TorsionCoeff.rootsOfUnityAction` of the Tate module: |
| `TorsionCoeff.rootsOfUnityGen_comp_rootsOfUnityAction` | `TorsionCoeff.tateGen_comp_tateAction` | 2 | lemma | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:99` |  |
| `exists_cyclotomic_twist_unit` | `exists_tate_twist_unit` | 2 | lemma | `Lib/PadicHodge/Crystalline/HodgeTateFrame.lean:71` |  |
| `instHasFlatValuesRootsOfUnityModule` | `instHasFlatValuesTateModule` | 2 | instance | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:29` |  |
| `isCohomEquiv_rootsOfUnityGen` | `isCohomEquiv_tateGen` | 2 | lemma | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:62` | Let ℓ be invertible in A. |
| `rootsOfUnityGen` | `tateGen` | 2 | def | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:55` | The section of the Tate module `rootsOfUnityModule` given by a chosen χ: |
| `rootsOfUnityModule` | `tateModule` | 2 | abbrev | `Lib/Cohomology/ProjectiveLine/LineChernClass.lean:27` | The Tate module of the multiplicative group: |

## Hodge (round 2) (88)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `ExteriorCohomology` | `HodgeH` | 2 | abbrev | `Lib/Cohomology/Hodge/HodgeSite.lean:177` | Hodge cohomology: |
| `ExteriorCohomology.baseChange` | `HodgeH.baseChange` | 2 | def | `Lib/Cohomology/Hodge/HodgeSite.lean:209` | Base change: |
| `ExteriorCohomology.baseChange_map` | `HodgeH.baseChange_map` | 2 | lemma | `Lib/Cohomology/Hodge/HodgeSite.lean:213` |  |
| `ExteriorCohomology.map` | `HodgeH.map` | 2 | abbrev | `Lib/Cohomology/Hodge/HodgeSite.lean:179` | For α: |
| `ExteriorCohomology.map_comp` | `HodgeH.map_comp` | 2 | lemma | `Lib/Cohomology/Hodge/PointClass.lean:53` |  |
| `ExteriorCohomology.map_zero` | `HodgeH.map_zero` | 2 | lemma | `Lib/Cohomology/Hodge/PointClass.lean:56` |  |
| `ExteriorCohomology.scale` | `HodgeH.scale` | 2 | abbrev | `Lib/Cohomology/Hodge/HodgeSite.lean:189` | For t ∈ k, the endomorphism s_t of the degree-q Hodge cohomology of N induced by (a, m) ↦ (a, tm) on A ⊕ M. |
| `FreeModulePair` | `HodgeTest` | 2 | structure | `Lib/General/Geometry/OpenSubfunctors.lean:17` | A test for Hodge cohomology over k: |
| `FreeModulePair.Index` | `HodgeTest.Index` | 2 | structure | `Lib/General/Geometry/OpenSubfunctors.lean:17` | A test for Hodge cohomology over k: |
| `FreeModulePair.baseAlg` | `HodgeTest.baseAlg` | 2 | structure | `Lib/General/Geometry/OpenSubfunctors.lean:17` | A test for Hodge cohomology over k: |
| `FreeModulePair.baseComparison` | `HodgeTest.baseComparison` | 2 | def | `Lib/Cohomology/Hodge/HodgeSite.lean:204` | For an E-algebra k, the comparison from Hodge coefficients over E to those over k, given by restriction of scalars on pairs and the identity of ⋀_A M. |
| `FreeModulePair.baseProj` | `HodgeTest.baseProj` | 2 | abbrev | `Lib/Cohomology/Hodge/HodgeSite.lean:171` | For a test pair C=(A,M), the k-algebra projection A⊕M→A, (a,m)↦a, from the square-zero extension. |
| `FreeModulePair.existsUnique_lift_away` | `HodgeTest.existsUnique_lift_away` | 2 | lemma | `Lib/Cohomology/Hodge/HodgeSite.lean:192` |  |
| `FreeModulePair.fintypeIndex` | `HodgeTest.fintypeIndex` | 2 | structure | `Lib/General/Geometry/OpenSubfunctors.lean:17` | A test for Hodge cohomology over k: |
| `FreeModulePair.formBasis` | `HodgeTest.formBasis` | 2 | abbrev | `Lib/Cohomology/Hodge/HodgeSite.lean:156` | For a test (A, A^ι), the basis of the exterior algebra ⋀_A A^ι over A formed by the wedge products of standard basis vectors. |
| `FreeModulePair.hom_ext` | `HodgeTest.hom_ext` | 2 | lemma | `Lib/Cohomology/Hodge/HodgeSite.lean:173` |  |
| `FreeModulePair.linearOrderIndex` | `HodgeTest.linearOrderIndex` | 2 |  | `Lib/General/Geometry/OpenSubfunctors.lean:18` |  |
| `FreeModulePair.repr_withIndex_map` | `HodgeTest.repr_withIndex_map` | 2 | lemma | `Lib/Cohomology/Hodge/HodgeSite.lean:165` |  |
| `FreeModulePair.scaleModule` | `HodgeTest.scaleModule` | 2 | def | `Lib/Cohomology/Hodge/HodgeSite.lean:184` | For t in k and a functor F on the tests (A, M), the endomorphism of F induced by the identity of A and multiplication by t on M. |
| `FreeModulePair.sqZeroExt` | `HodgeTest.sqZeroExt` | 2 | def | `Lib/Cohomology/Hodge/HodgeSite.lean:135` | The functor sending a pair (A, M) to the square-zero extension A ⊕ M, as a k-algebra. |
| `FreeModulePair.withIndex` | `HodgeTest.withIndex` | 2 | abbrev | `Lib/Cohomology/Hodge/HodgeSite.lean:122` | For a finite set ι, the functor A ↦ (A, A^ι) from k-algebras to pairs, an algebra map acting coordinatewise on A^ι. |
| `HasCyclotomicWeight` | `HasHodgeTateWeight` | 2 | def | `Lib/PadicHodge/Crystalline/Defs.lean:85` | The element y of C_p⊗T (tensor product over Z_p) has Hodge–Tate weight u: |
| `IsCyclotomicWeightFrame` | `IsHodgeTateFrame` | 2 | abbrev | `Lib/PadicHodge/WachKisin/HodgeFrame.lean:311` | For square matrices N, P over C_p, integers k_i and g in G_p, the relation N·gP·diag(χ(g)^k_i) = P. |
| `IsPotCrys.exists_isCyclotomicWeightFrame` | `IsPotCrys.exists_isHodgeTateFrame` | 2 | lemma | `Lib/PadicHodge/Crystalline/HodgeTateFrame.lean:155` | For j of open image, R algebraic over Z_p, T potentially crystalline with finite basis: |
| `IsPotCrys.exists_tScaled_basis` | `IsPotCrys.exists_hodge_basis` | 2 | lemma | `Lib/PadicHodge/BlochKato/CocycleContinuity.lean:19` | Hodge decomposition: |
| `Lift.smul_mem_tAdicFil` | `Lift.smul_mem_hodgeFil` | 2 | lemma | `Lib/PadicHodge/WachKisin/DeRhamValues.lean:28` |  |
| `PadicFreeModulePair` | `HodgeTatePair` | 2 | structure | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:41` | A pair (S, M) of a p-adic test S and the free module M = T^n over T = S[1/p], given by S and the rank n. |
| `PadicFreeModulePair.GenericRing` | `HodgeTatePair.GenericRing` | 2 | abbrev | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:48` | For a pair (S,M), the k-algebra T = S[1/p]. |
| `PadicFreeModulePair.PairRing` | `HodgeTatePair.PairRing` | 2 | abbrev | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:70` | For a pair (S,M), the k-algebra B_S ×_T (T ⊕ M), with B_S as in `thickeningOver` and T ⊕ M the trivial square-zero extension. |
| `PadicFreeModulePair.act_comp_contractionPow` | `HodgeTatePair.act_comp_contractionPow` | 2 | lemma | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:126` |  |
| `PadicFreeModulePair.comp_fst` | `HodgeTatePair.comp_fst` | 2 | instance | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:50` |  |
| `PadicFreeModulePair.contractionCocycle` | `HodgeTatePair.contractionCocycle` | 2 | def | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:108` | The cocycle from Λ = ⋀M to itself that assigns to a morphism (f,(φ₀,φ₁)) the contraction with φ₀. |
| `PadicFreeModulePair.contractionPow` | `HodgeTatePair.contractionPow` | 2 | def | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:117` | For h ≥ 0, the element of total Ext(Λ,F) that is the h-th Yoneda power of the class of the contraction cocycle, followed by the projection ε to degree zero. |
| `PadicFreeModulePair.contractionPow_cup` | `HodgeTatePair.contractionPow_cup` | 2 | lemma | `Lib/PadicComparison/HodgeTate/HodgeTateMap.lean:67` | Binomial rule: |
| `PadicFreeModulePair.contractionPow_galTwist` | `HodgeTatePair.contractionPow_galTwist` | 2 | lemma | `Lib/PadicComparison/HodgeTate/GaloisTwist.lean:108` |  |
| `PadicFreeModulePair.cross` | `HodgeTatePair.cross` | 2 | def | `Lib/PadicComparison/HodgeTate/HodgeTateMap.lean:57` | For y in total Ext(L,F), the k-linear map x ↦ x × y from total Ext(M,F) to total Ext(M ⊗ L,F): |
| `PadicFreeModulePair.existsUnique_hom` | `HodgeTatePair.existsUnique_hom` | 2 | lemma | `Lib/PadicComparison/HodgeTate/GaloisTwist.lean:31` |  |
| `PadicFreeModulePair.formCoeff` | `HodgeTatePair.formCoeff` | 2 | abbrev | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:95` | The functor sending a pair (S,M) to the abelian group ⋀_T M, the restriction of the coefficients of Hodge cohomology. |
| `PadicFreeModulePair.galTwist` | `HodgeTatePair.galTwist` | 2 | def | `Lib/PadicComparison/HodgeTate/GaloisTwist.lean:101` | For g in the Galois group of Q̄_p/ℚ_p, the endofunctor of `PadicFreeModulePair` twisting the structure map of the underlying test by g and keeping all other data. |
| `PadicFreeModulePair.instActF` | `HodgeTatePair.instActF` | 2 | instance | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:101` |  |
| `PadicFreeModulePair.instCategory` | `HodgeTatePair.instCategory` | 2 | instance | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:50` |  |
| `PadicFreeModulePair.isSquareZero_toGeneric` | `HodgeTatePair.isSquareZero_toGeneric` | 2 | lemma | `Lib/PadicComparison/HodgeTate/GaloisTwist.lean:35` |  |
| `PadicFreeModulePair.pairAlg` | `HodgeTatePair.pairAlg` | 2 | def | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:74` | The functor (S,M) ↦ B_{S,M} = B_S ×_T (T ⊕ M) to k-algebras; |
| `PadicFreeModulePair.rank` | `HodgeTatePair.rank` | 2 | structure | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:41` | A pair (S, M) of a p-adic test S and the free module M = T^n over T = S[1/p], given by S and the rank n. |
| `PadicFreeModulePair.scalarCoeff` | `HodgeTatePair.scalarCoeff` | 2 | abbrev | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:99` | The coefficient functor `genericCoeff` on p-adic tests, restricted to pairs along (S,M) ↦ S. |
| `PadicFreeModulePair.scaleModule_comp_contractionPow` | `HodgeTatePair.scaleModule_comp_contractionPow` | 2 | lemma | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:135` |  |
| `PadicFreeModulePair.test` | `HodgeTatePair.test` | 2 | structure | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:41` | A pair (S, M) of a p-adic test S and the free module M = T^n over T = S[1/p], given by S and the rank n. |
| `PadicFreeModulePair.toFreeModulePair` | `HodgeTatePair.toHodgeTest` | 2 | def | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:64` | The functor (S,M) ↦ (T,M) to the tests of Hodge cohomology, sending (f,φ) to the ring map induced by f and the second component of φ. |
| `PadicFreeModulePair.toGeneric` | `HodgeTatePair.toGeneric` | 2 | def | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:91` | The natural map of k-algebras B_S ×_T (T ⊕ M) → T. |
| `PadicFreeModulePair.toSqZero` | `HodgeTatePair.toSqZero` | 2 | def | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:87` | The natural projection of k-algebras B_S ×_T (T ⊕ M) → T ⊕ M. |
| `PadicFreeModulePair.toTest` | `HodgeTatePair.toTest` | 2 | def | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:60` | The forgetful functor from pairs (S,M) to p-adic tests, sending (f,φ) to f. |
| `PadicFreeModulePair.twistForms` | `HodgeTatePair.twistForms` | 2 | def | `Lib/PadicComparison/HodgeTate/GaloisTwist.lean:105` | The identity of ⋀_T(T^n), T = S[1/p], at each pair (S, n), as a natural map from Λ = `PadicFreeModulePair.formCoeff` to Λ precomposed with the twist by g. |
| `PadicFreeModulePair.wedgePairing` | `HodgeTatePair.wedgePairing` | 2 | abbrev | `Lib/PadicComparison/HodgeTate/HodgeTatePairs.lean:123` | The natural map Λ ⊗ Λ → Λ given by the wedge product in ⋀_T M. |
| `PairRestrictBijective.exists_cyclotomicWeightMap_eq` | `PairRestrictBijective.exists_hodgeTateMap_eq` | 2 | lemma | `Lib/PadicComparison/HodgeTate/GaloisTwist.lean:26` | If restriction along B_{S,M} → T = S[1/p] is bijective on the cohomology of N (`PairRestrictBijective`), then for x ∈ Hdg^q(N) the class λ_h(x) is the restriction (`restr |
| `algebraMap_mem_tAdicFil_iff_xi_pow_dvd` | `algebraMap_mem_hodgeFil_iff_xi_pow_dvd` | 2 | lemma | `Lib/PadicHodge/TateSen/DeRhamFiltration.lean:39` |  |
| `algebraMap_mem_tAdicFil_one_iff` | `algebraMap_mem_hodgeFil_one_iff` | 2 | lemma | `Lib/PadicHodge/TateSen/DeRhamFiltration.lean:43` |  |
| `algebraMap_mem_tAdicFil_zero` | `algebraMap_mem_hodgeFil_zero` | 2 | lemma | `Lib/PadicHodge/TateSen/DeRhamFiltration.lean:32` |  |
| `cyclotomicWeightMap` | `hodgeTateMap` | 2 | def | `Lib/PadicComparison/HodgeTate/HodgeTateMap.lean:20` | The Hodge–Tate map λ_h: |
| `cyclotomicWeightMap_cup` | `hodgeTateMap_cup` | 2 | lemma | `Lib/PadicComparison/HodgeTate/HodgeTateMap.lean:105` | Product formula: |
| `cyclotomicWeightMap_galois_twist` | `hodgeTateMap_galois_twist` | 2 | theorem | `Lib/PadicComparison/HodgeTate/GaloisWeight.lean:16` | Let g ∈ G_p fix E, let t ∈ k equal χ(g⁻¹), and let x be a Hodge class over E with λ_h(x_k) = `restrictToPairs` ξ. |
| `cyclotomicWeightMap_map` | `hodgeTateMap_map` | 2 | lemma | `Lib/PadicComparison/HodgeTate/HodgeTateMap.lean:42` | The Hodge–Tate map λ_h is natural: |
| `cyclotomicWeightMap_scale` | `hodgeTateMap_scale` | 2 | lemma | `Lib/PadicComparison/HodgeTate/HodgeTateMap.lean:47` | For t in k and a Hodge class x of any degree, the Hodge–Tate map in weight h satisfies λ_h(s_t x) = t^h λ_h(x), where s_t is the scaling induced by (a, m) ↦ (a, tm). |
| `cyclotomicWeightMap_symbolClass` | `hodgeTateMap_symbolClass` | 2 | lemma | `Lib/Cohomology/PointClass/LinePointClass.lean:42` | For d = 1, λ₁[dT/T] is `restrictToPairs` of the boundary, for the pair (𝔸¹, 𝔸¹ ∖ 0), of the pull-back along T of the extension 0 → R[1/p] → B^× → R[1/p]^× → 0, with B = ` |
| `cyclotomicWeightMaps` | `hodgeTateMaps` | 2 | def | `Lib/PadicHodge/Crystalline/Defs.lean:90` | For γ from R to C_p and integer u, the Q̄_p-space of γ-semilinear f: |
| `cyclotomicWeightMaps.mem_span_same_weight` | `hodgeTateMaps.mem_span_same_weight` | 2 | lemma | `Lib/PadicHodge/WachKisin/HodgeFrame.lean:51` |  |
| `cyclotomicWeightMaps.pull` | `hodgeTateMaps.pull` | 2 | def | `Lib/PadicHodge/Crystalline/Jumps.lean:77` | For a φ-semilinear map i: |
| `exists_hasCyclotomicWeight` | `exists_hasHodgeTateWeight` | 2 | lemma | `Lib/PadicComparison/HodgeTate/HodgeTateVectors.lean:22` | Let Y (smooth, charted over Ω) and W be proper over R, A a place of Ω above p containing R, k ≅ Q̄_p compatibly over E. |
| `exists_tScaled_frame` | `exists_hodge_frame` | 2 | lemma | `Lib/PadicHodge/WachKisin/HodgeFrame.lean:328` | Hodge frame: |
| `exteriorCoeff` | `hodgeCoeff` | 2 | abbrev | `Lib/Cohomology/Hodge/HodgeSite.lean:147` | The functor (A, M) ↦ ⋀_A M with values in abelian groups: |
| `exteriorCohomology_excision` | `hodge_excision` | 2 | lemma | `Lib/Cohomology/Hodge/PointClass.lean:47` | Excision for Hodge cohomology: |
| `exteriorCohomology_vanishing_along_diagonal` | `hodge_vanishing_along_diagonal` | 2 | lemma | `Lib/Cohomology/Hodge/DepthVanishing.lean:85` | For a pair c = (R, M) over k and étale coordinates x_1, …, x_{2d} on R, the cohomology of h_c with coefficients ⋀M and supports in the common zeros of the x_i − x_{d+i} v |
| `finite_cyclotomicWeightMaps` | `finite_hodgeTateMaps` | 2 | instance | `Lib/PadicHodge/WachKisin/HodgeFrame.lean:64` |  |
| `hasZariskiDescent_exteriorCoeff` | `hasZariskiDescent_hodgeCoeff` | 2 | lemma | `Lib/Cohomology/Hodge/DepthVanishing.lean:98` | Open covers are dense for Hodge cohomology: |
| `instCategoryFreeModulePair` | `instCategoryHodgeTest` | 2 | instance | `Lib/Cohomology/Hodge/HodgeSite.lean:112` |  |
| `instModuleCarrierBaseAlgCarrierObjFreeModulePairAddCommGrpCatExteriorCoeff` | `instModuleCarrierBaseAlgCarrierObjHodgeTestAddCommGrpCatHodgeCoeff` | 2 | instance | `Lib/Cohomology/Hodge/GrothendieckSymbol.lean:32` |  |
| `inv_mul_apply_of_isCyclotomicWeightFrame` | `inv_mul_apply_of_isHodgeTateFrame` | 2 | lemma | `Lib/PadicHodge/Crystalline/HodgeTateFrame.lean:121` | If N·g(P)·diag(χ(g)^{k_i}) = P for matrices N, P over C_p with P invertible and g in G_p, then the (i,l) entry of P⁻¹N is χ(g)^{−k_i} times g applied to the (i,l) entry o |
| `isCyclotomicWeightFrame_of_tScaledMatrix` | `isHodgeTateFrame_of_hodgeMatrix` | 2 | lemma | `Lib/PadicHodge/WachKisin/HodgeFrame.lean:319` | Let W be a matrix over B_dR^+, k_i integers, N a matrix over Q̄_p and g in G_p. |
| `le_of_cyclotomicWeight_stable` | `le_of_hodgeTate_stable` | 2 | lemma | `Lib/PadicHodge/TateSen/NearOne.lean:96` | F a filter of neighbourhoods of 1 in G_p, ι finite; |
| `linearIndepOn_cyclotomicWeightMap_pointClass` | `linearIndepOn_hodgeTateMap_pointClass` | 2 | lemma | `Lib/Cohomology/PointClass/GaloisRep.lean:46` | Let k be an algebraically closed field mapping to Q̄_p, and Y projective over R with Y_k having an atlas of dimension d. |
| `mem_cyclotomicWeightMaps_of_span` | `mem_hodgeTateMaps_of_span` | 2 | lemma | `Lib/PadicHodge/WachKisin/HodgeFrame.lean:39` | Let R be algebraic over Z_p and let the s_i span T over R. |
| `mem_tAdicFil` | `mem_hodgeFil` | 2 | lemma | `Lib/PadicHodge/TateSen/DeRhamFiltration.lean:30` |  |
| `mul_mem_tAdicFil` | `mul_mem_hodgeFil` | 2 | lemma | `Lib/PadicHodge/TateSen/DeRhamFiltration.lean:36` |  |
| `projSpace.cyclotomicWeightMap_pointClass_ne_zero` | `projSpace.hodgeTateMap_pointClass_ne_zero` | 2 | lemma | `Lib/Cohomology/PointClass/ProjectivePointClass.lean:19` | For a field k with an embedding in Q̄_p and any k-point z of projective d-space `projSpace`, the Hodge–Tate map of weight d does not kill the class cl(z) ∈ Hdg^d. |
| `projSpace.exists_cyclotomicWeightMap_pointClass_line` | `projSpace.exists_hodgeTateMap_pointClass_line` | 2 | lemma | `Lib/Cohomology/PointClass/LinePointClass.lean:72` | For k embedded in Q̄_p, λ_1 of the class of [1:0] in ℙ¹ comes from a degree-2 class η on p-adic tests such that x ↦ x × η has zero kernel on Ext^n(N, R[1/p]) for every fl |
| `qpBar_mem_tAdicFil_iff` | `qpBar_mem_hodgeFil_iff` | 2 | lemma | `Lib/PadicHodge/TateSen/DeRhamFiltration.lean:46` |  |
| `tAdicFil` | `hodgeFil` | 2 | def | `Lib/PadicHodge/TateSen/DeRhamFiltration.lean:27` | The step tⁿB_dR^+ of the filtration of B_dR: |
| `tAdicFil_anti` | `hodgeFil_anti` | 2 | lemma | `Lib/PadicHodge/TateSen/DeRhamFiltration.lean:34` |  |
| `tScaledMatrix` | `hodgeMatrix` | 2 | def | `Lib/PadicHodge/WachKisin/HodgeFrame.lean:307` | For a square matrix W over B_dR^+ and integers k_i, the matrix W·diag(t^k_i) over B_dR. |

## Bessel (round 2) (157)

| functional name | original name | round | kind | declared in | doc comment |
|---|---|---|---|---|---|
| `Data.card_equivariantCoord_mul_factorial_le` | `Data.card_besselCoord_mul_factorial_le` | 2 | lemma | `New/Filling/DegreeBounds.lean:41` |  |
| `Data.exists_equivariantSystem` | `Data.exists_besselSystem` | 2 | lemma | `New/Filling/FillingData.lean:54` | For every infinite place v there is a Bessel system on G₁ with the formal degree and the reproducing property of the parameter ς(v) (doubled: |
| `Data.log_filling_equivariantDegree_mem_Icc` | `Data.log_filling_besselDegree_mem_Icc` | 2 | lemma | `New/Filling/DegreeBounds.lean:60` | With deg the degree `Filling.equivariantDegree` of `Data.filling` and w = `Data.nominalWeight`, the number log deg + f Σ_{k−1 ≤ l < r} log l! lies between m(k−1) Σ_v log  |
| `EquivariantSystem` | `BesselSystem` | 2 | structure | `New/Filling/BesselSystem.lean:102` | A full and a cut Bessel function on G₁ for an irreducible rep, with `IsCutPair`, Schur bounds \|I\|/deg for derivatives (`HasSchurBound`), 8·rank ≤ b, and band limits `HasB |
| `EquivariantSystem.I` | `BesselSystem.I` | 2 |  | `New/Filling/BesselSystem.lean:103` |  |
| `EquivariantSystem.W` | `BesselSystem.W` | 2 |  | `New/Filling/BesselSystem.lean:104` |  |
| `EquivariantSystem.bandLimit` | `BesselSystem.bandLimit` | 2 |  | `New/Filling/BesselSystem.lean:109` |  |
| `EquivariantSystem.band_limits` | `BesselSystem.band_limits` | 2 |  | `New/Filling/BesselSystem.lean:109` |  |
| `EquivariantSystem.deg` | `BesselSystem.deg` | 2 |  | `New/Filling/BesselSystem.lean:105` |  |
| `EquivariantSystem.deg_pos` | `BesselSystem.deg_pos` | 2 |  | `New/Filling/BesselSystem.lean:105` |  |
| `EquivariantSystem.eight_mul_rank_le` | `BesselSystem.eight_mul_rank_le` | 2 |  | `New/Filling/BesselSystem.lean:108` |  |
| `EquivariantSystem.fintype` | `BesselSystem.fintype` | 2 |  | `New/Filling/BesselSystem.lean:103` |  |
| `EquivariantSystem.hasSchurBound` | `BesselSystem.hasSchurBound` | 2 |  | `New/Filling/BesselSystem.lean:107` |  |
| `EquivariantSystem.irreducible` | `BesselSystem.irreducible` | 2 |  | `New/Filling/BesselSystem.lean:106` |  |
| `EquivariantSystem.nonempty` | `BesselSystem.nonempty` | 2 |  | `New/Filling/BesselSystem.lean:103` |  |
| `EquivariantSystem.open_cell` | `BesselSystem.open_cell` | 2 | lemma | `New/RealPlace/OpenCellBound.lean:16` | Open-cell bound. |
| `EquivariantSystem.orthonormal` | `BesselSystem.orthonormal` | 2 | lemma | `New/RealPlace/BesselOrthonormal.lean:10` | The coordinates W_i of the full function of a Bessel system are orthonormal in L²(𝖴∖G₁): |
| `EquivariantSystem.rep` | `BesselSystem.rep` | 2 |  | `New/Filling/BesselSystem.lean:105` |  |
| `EquivariantSystem.tail` | `BesselSystem.tail` | 2 |  | `New/Filling/BesselSystem.lean:105` |  |
| `Filling.EquivariantCoord` | `Filling.BesselCoord` | 2 | abbrev | `New/Filling/Setup.lean:95` | The set of tuples choosing, for each infinite place v, one coordinate index of the Bessel system at v. |
| `Filling.Fits.cutEquivariant` | `Filling.Fits.cutBessel` | 2 | def | `New/Filling/PoincareSeries.lean:99` | For a = (c, i), the function of adelic g equal to β_c(g_∞) W_i(g_∞) if f⁻¹(h_c⁻¹η) g_f lies in the level `Filling.stdPrincipalLevel`, and 0 otherwise; |
| `Filling.Fits.cutEquivariant_ratEquiv_mul` | `Filling.Fits.cutBessel_ratEquiv_mul` | 2 | lemma | `New/Filling/PoincareSeries.lean:102` |  |
| `Filling.Fits.measurable_cutEquivariant` | `Filling.Fits.measurable_cutBessel` | 2 | lemma | `New/Filling/PoincareSeries.lean:115` |  |
| `Filling.Fits.tsum_cutEquivariant_classUnip` | `Filling.Fits.tsum_cutBessel_classUnip` | 2 | lemma | `New/Filling/PoincareSeries.lean:119` | For a = (c, i) and adelic y, the sum over u ∈ 𝖴_c(g) of the cut-off function of a at uy equals W_i(y_∞) if h_c⁻¹ η f(y_f) ∈ K(g), and 0 otherwise; |
| `Filling.Fits.tsum_cutEquivariant_le` | `Filling.Fits.tsum_cutBessel_le` | 2 | lemma | `New/Filling/PoincareSeries.lean:129` | The sum over γ ∈ Γ of \|`cutEquivariant` a (γg)\| is bounded uniformly in g. |
| `Filling.IsAdmissible.card_equivariantCoord_le` | `Filling.IsAdmissible.card_besselCoord_le` | 2 |  | `New/Filling/Setup.lean:315` |  |
| `Filling.IsAdmissible.equivarianceEnergy_le` | `Filling.IsAdmissible.besselEnergy_le` | 2 |  | `New/Filling/Setup.lean:312` |  |
| `Filling.IsNear.mul_of_mem_frameFixingUnipotent` | `Filling.IsNear.mul_of_mem_besselU0` | 2 | lemma | `New/Filling/NearTerms.lean:269` |  |
| `Filling.amplitudeSum_equivarianceGroup_one` | `Filling.amplitudeSum_besselS_one` | 2 | lemma | `New/Filling/AmplitudeSums.lean:202` | Let T be the group of rational points of the Bessel subgroup 𝖴H. |
| `Filling.amplitudeSum_levelUnipotent_mul` | `Filling.amplitudeSum_besselU_mul` | 2 | lemma | `New/Filling/AmplitudeSums.lean:182` |  |
| `Filling.basisScale_frameIndices` | `Filling.basisScale_besselFrame` | 2 | lemma | `New/Filling/Setup.lean:170` |  |
| `Filling.card_reducedImage_equivarianceGroup` | `Filling.card_reducedImage_besselS` | 2 | lemma | `New/Filling/GlobalToLocal.lean:273` | The image of the Bessel subgroup in the finite level group has order \|image of H\|·`unipOrder`. |
| `Filling.chainMatrix` | `Filling.besselCharMatrix` | 2 | def | `Lib/DiscreteSeries/Bruhat/BigCell.lean:88` | The chain matrix C of T: |
| `Filling.continuous_equivariantFn` | `Filling.continuous_besselFn` | 2 | lemma | `New/Filling/LatticeChart.lean:14` |  |
| `Filling.continuous_equivariantKernel` | `Filling.continuous_besselKernel` | 2 | lemma | `New/Filling/LatticeChart.lean:17` |  |
| `Filling.energy_compl_equivarianceGroup_le` | `Filling.energy_compl_besselS_le` | 2 | lemma | `New/Filling/Moments.lean:190` | Second moment bound: |
| `Filling.enorm_equivariantKernel` | `Filling.enorm_besselKernel` | 2 | lemma | `New/Filling/LatticeChart.lean:21` |  |
| `Filling.eq_and_mem_classUnip_of_equivarianceGroup` | `Filling.eq_and_mem_classUnip_of_besselS` | 2 | lemma | `New/Filling/NearTerms.lean:145` | Under the standing hypotheses, a rational element γ of the Bessel subgroup S that is a term over (c, 1, c') forces c = c' and lies in 𝖴_c(g). |
| `Filling.equivarianceEnergy` | `Filling.besselEnergy` | 2 | def | `New/Filling/Setup.lean:291` | The real number 𝖽₁ (or d₁) = \|S̄\| · `Filling.columnDim`, where S̄ is the image of the Bessel subgroup S in Gq. |
| `Filling.equivariantDegree` | `Filling.besselDegree` | 2 | def | `New/Filling/Setup.lean:273` | The product over infinite places of the constants deg of the local Bessel systems. |
| `Filling.equivariantDegree_pos` | `Filling.besselDegree_pos` | 2 | lemma | `New/Filling/Setup.lean:275` |  |
| `Filling.equivariantFn` | `Filling.besselFn` | 2 | def | `New/Filling/Setup.lean:261` | For y in G_∞ and a tuple i of indices, the product over infinite places v of the i_v-th coordinate of the local Bessel function at y_v. |
| `Filling.equivariantFn_adelicToInf_mul` | `Filling.besselFn_adelicToInf_mul` | 2 | lemma | `New/Filling/LevelBridge.lean:92` | For adelic x in the unipotent group 𝖴, left translation by the archimedean part of x multiplies W(y) by ψ(−σ(x)/gϖ) divided by the finite character `Filling.unipotentChar |
| `Filling.equivariantFn_mul_of_mem_classUnip` | `Filling.besselFn_mul_of_mem_classUnip` | 2 | lemma | `New/Filling/AmplitudeSums.lean:41` |  |
| `Filling.equivariantFn_ratToInf_mul` | `Filling.besselFn_ratToInf_mul` | 2 | lemma | `New/Filling/LevelBridge.lean:102` |  |
| `Filling.equivariantKernel` | `Filling.besselKernel` | 2 | def | `New/Filling/Setup.lean:265` | For rational γ and y in G_∞, the tensor W(y) ⊗ W(γ⁻¹y)^*, with coordinates W_i(y) conj(W_j(γ⁻¹y)). |
| `Filling.equivariantKernel_levelUnipotent_mul` | `Filling.besselKernel_besselU_mul` | 2 | lemma | `New/Filling/AmplitudeSums.lean:46` |  |
| `Filling.equivariantSys` | `Filling.besselSys` | 2 |  | `New/Filling/Setup.lean:26` |  |
| `Filling.exists_equivarianceGroup_mem_termsOver` | `Filling.exists_besselS_mem_termsOver` | 2 | lemma | `New/Filling/NearTerms.lean:159` |  |
| `Filling.exists_levelUnipotent_approx` | `Filling.exists_besselU_approx` | 2 | lemma | `New/Filling/NearTerms.lean:124` | Strong approximation for 𝖴: |
| `Filling.frameImage_mul_of_mem_frameFixingUnipotent` | `Filling.frameImage_mul_of_mem_besselU0` | 2 | lemma | `New/Filling/NearTerms.lean:190` |  |
| `Filling.inCut_of_equivariantKernel_ne_zero` | `Filling.inCut_of_besselKernel_ne_zero` | 2 | lemma | `New/Filling/SchurTest.lean:114` |  |
| `Filling.inclHFin_mem_frameStabilizer` | `Filling.inclHFin_mem_besselH` | 2 | lemma | `New/Filling/LevelBridge.lean:48` |  |
| `Filling.instCountableSubtypeGeneralLinearGroupBasisIndexMemSubgroupG` | `Filling.instCountableSubtypeGeneralLinearGroupBesselIndexMemSubgroupG` | 2 | instance | `New/Filling/Setup.lean:330` |  |
| `Filling.instSigmaFiniteSubtypeGeneralLinearGroupBasisIndexComplexMemSubgroupG₁OrbitMeasureVolume` | `Filling.instSigmaFiniteSubtypeGeneralLinearGroupBesselIndexComplexMemSubgroupG₁OrbitMeasureVolume` | 2 | instance | `New/Filling/AmplitudeSums.lean:22` |  |
| `Filling.isStable_equivarianceGroup` | `Filling.isStable_besselS` | 2 | lemma | `New/Filling/AmplitudeSums.lean:16` |  |
| `Filling.link_levelUnipotent_mul` | `Filling.link_besselU_mul` | 2 | lemma | `New/Filling/StableCells.lean:51` |  |
| `Filling.mem_equivarianceGroup_iff_frameImage` | `Filling.mem_besselS_iff_frameImage` | 2 | lemma | `New/Filling/NearTerms.lean:279` | An isometry s lies in the Bessel subgroup S if and only if, for every vector f_a of the frame (e₁, …, e_ϱ, z), the difference s f_a − f_a lies in the span of the earlier  |
| `Filling.ratToFin_mem_levelUnipotent` | `Filling.ratToFin_mem_besselU` | 2 | lemma | `New/Filling/LevelBridge.lean:44` |  |
| `Filling.ratToFin_toFrameStabilizer` | `Filling.ratToFin_toBesselH` | 2 | lemma | `New/Filling/LevelBridge.lean:56` |  |
| `Filling.ratToInf_mem_frameFixingUnipotent` | `Filling.ratToInf_mem_besselU0` | 2 | lemma | `New/Filling/NearTerms.lean:239` |  |
| `Filling.re_trace_equivarianceGroup_le` | `Filling.re_trace_besselS_le` | 2 | lemma | `New/Filling/Moments.lean:40` | Let x be a central idempotent of ℂ[𝖦_i] with Re x(1) ≤ b⁻⁸/2. |
| `Filling.toLatBasis_mem_levelUnipotent` | `Filling.toLatBasis_mem_besselU` | 2 | lemma | `New/Filling/LevelBridge.lean:40` |  |
| `Filling.trace_chainMatrix_mul` | `Filling.trace_besselCharMatrix_mul` | 2 | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:93` |  |
| `Gauge.inner_equivariantCorrelation` | `Gauge.inner_besselCorrelation` | 2 | lemma | `New/RealPlace/LocalTheorem.lean:218` | For a Haar measure μ, a continuous cut Bessel function W, heads p, q of length ϱ and x in H_ϱ, ⟨J_W(w_p x), J_W(w_q x)⟩ is the μ×μ-integral of ⟨Wy, Wy'⟩ times the conjuga |
| `IntegralPlace.IsStdLevel.isCut_equivariantVector` | `IntegralPlace.IsStdLevel.isCut_besselVector` | 2 | lemma | `New/Filling/TopFloor.lean:141` |  |
| `IntegralPlace.IsStdLevel.unfold_levelUnipotent` | `IntegralPlace.IsStdLevel.unfold_besselU` | 2 | lemma | `New/Filling/StandardLevel.lean:219` |  |
| `IntegralPlace.IsStdLevel.unipotentMass_mul_inner_equivariantVector` | `IntegralPlace.IsStdLevel.unipotentMass_mul_inner_besselVector` | 2 | lemma | `New/Filling/TopFloor.lean:151` | For a standard level and K(g) ≤ Z ≤ K: |
| `IntegralPlace.exists_levelUnipotent_of_phase_ne_zero` | `IntegralPlace.exists_besselU_of_phase_ne_zero` | 2 | lemma | `New/Filling/TopFloor.lean:30` |  |
| `IntegralPlace.phase_equivarianceGroup_mul` | `IntegralPlace.phase_besselS_mul` | 2 | lemma | `New/Filling/TopFloor.lean:41` |  |
| `IntegralPlace.phase_levelUnipotent_mul` | `IntegralPlace.phase_besselU_mul` | 2 | lemma | `New/Filling/TopFloor.lean:55` |  |
| `IsCutEquivariant` | `IsCutBessel` | 2 | structure | `New/RealPlace/ComplexShells.lean:18` | A pair (F₀, F) of a Bessel function and its cut satisfying `IsCutPair` b n, with numerical conditions: |
| `IsCutEquivariant.continuous_sieveVector` | `IsCutBessel.continuous_sieveVector` | 2 | lemma | `New/RealPlace/BandLimits.lean:26` | If F satisfies `IsCutEquivariant`, the normalised Bessel integral Ξ(p) = `sieveVector` F p is a continuous function of p. |
| `IsCutEquivariant.exists_gauge_isHead` | `IsCutBessel.exists_gauge_isHead` | 2 | lemma | `New/RealPlace/ComplexShells.lean:37` | For F satisfying `IsCutEquivariant`, some L ≥ ρ makes p, q heads of length j for the gauge of size L, and L^K ≤ R^{(K+6)(2j+1)}·𝗁(p)𝗁(q), 𝗁 = `headWeight` K j, for every  |
| `IsCutEquivariant.formConst` | `IsCutBessel.formConst` | 2 | def | `New/RealPlace/ComplexShells.lean:26` | The number (vol U(k)/vol U(r))/(λ\|I\|)², with k, r the ranks of X₀ and the whole space, and λ = `RealPlaceSizes.invariantMeasureRatio` the ratio of 𝖬 to the Haar measure o |
| `IsCutEquivariant.formConst_mul_lintegral_le` | `IsCutBessel.formConst_mul_lintegral_le` | 2 | lemma | `New/RealPlace/ComplexShells.lean:55` | Let F be cut, j ≤ ϱ, p, q heads for L ≥ ρ, W Bessel, supported on points near at j, ‖W‖₂² ≤ ε²\|I\|, ε ≥ 0, t ≥ 1, f ≤ `Level.formMajorant`, and f² ≤ (π^kρ^{24k}t^{−s})²`Ga |
| `IsCutEquivariant.isCut_complexLevel` | `IsCutBessel.isCut_complexLevel` | 2 | lemma | `New/RealPlace/ComplexShells.lean:28` |  |
| `IsCutEquivariant.lintegral_formMajorant_ne_top` | `IsCutBessel.lintegral_formMajorant_ne_top` | 2 | lemma | `New/RealPlace/ComplexShells.lean:104` | If F satisfies `IsCutEquivariant`, j ≤ ϱ and p, q are sequences in ℂ^×, the majorant 𝓘_j⁺ (`Level.formMajorant`, both functions equal to F) has finite integral over G₁ fo |
| `IsCutEquivariant.norm_floorForm_le` | `IsCutBessel.norm_floorForm_le` | 2 | lemma | `New/RealPlace/ComplexShells.lean:112` | For a cut F, j ≤ ϱ, \|ω\| ≤ 1: |
| `IsCutEquivariant.volumeExponent_eq` | `IsCutBessel.volumeExponent_eq` | 2 | lemma | `New/RealPlace/ComplexShells.lean:32` |  |
| `IsCutPair.isEquivariantFunction` | `IsCutPair.isBesselFunction` | 2 |  | `New/Filling/BesselSystem.lean:86` |  |
| `IsEquivariantFunction` | `IsBesselFunction` | 2 | structure | `Lib/DiscreteSeries/CuspKernel/BesselSchurBound.lean:20` | Bessel function: |
| `IsEquivariantFunction.enorm_equivarianceGroup_mul` | `IsBesselFunction.enorm_besselS_mul` | 2 | lemma | `Lib/DiscreteSeries/Bessel/BesselNormInvariance.lean:22` |  |
| `IsEquivariantFunction.enorm_integral_equivarianceGroup_mul` | `IsBesselFunction.enorm_integral_besselS_mul` | 2 | lemma | `Lib/DiscreteSeries/Bessel/BesselNormInvariance.lean:15` |  |
| `IsEquivariantFunction.hasSchurBound_of_convolve_eq` | `IsBesselFunction.hasSchurBound_of_convolve_eq` | 2 | lemma | `New/RealPlace/BesselCut.lean:27` | Let F be Bessel, integrable on 𝖴\G₁, with F(y) = ∫ deg·ψ_λ(g⁻¹)F(yg) dg (unitary frame p, l = 2λ with `HCParam.HasLargeGap`, \|l_a\| ≤ L, rank N). |
| `IsEquivariantFunction.map_H` | `IsBesselFunction.map_H` | 2 |  | `Lib/DiscreteSeries/CuspKernel/BesselSchurBound.lean:22` |  |
| `IsEquivariantFunction.map_U` | `IsBesselFunction.map_U` | 2 |  | `Lib/DiscreteSeries/CuspKernel/BesselSchurBound.lean:21` |  |
| `IsNormalForm.levelUnipotent_mul` | `IsNormalForm.besselU_mul` | 2 | lemma | `New/Filling/StableCells.lean:46` |  |
| `Level.IntermediateGroup.equivariantVector` | `Level.IntermediateGroup.besselVector` | 2 | def | `New/Filling/TopFloor.lean:97` | The finite Bessel vector W(y): |
| `Level.exists_of_inner_equivariantVector_ne_zero` | `Level.exists_of_inner_besselVector_ne_zero` | 2 | lemma | `New/Filling/TopFloor.lean:103` |  |
| `Level.instSFiniteSubtypeGeneralLinearGroupBasisIndexMemSubgroupGFloorMeasure` | `Level.instSFiniteSubtypeGeneralLinearGroupBesselIndexMemSubgroupGFloorMeasure` | 2 | instance | `New/RealPlace/LevelGauge.lean:49` |  |
| `Membership.mem.termPosition_mem_levelUnipotent` | `Membership.mem.termPosition_mem_besselU` | 2 | lemma | `New/Filling/LevelBridge.lean:66` |  |
| `Shape.BasisIndex` | `Shape.BesselIndex` | 2 | abbrev | `Lib/General/LinearAlgebra/ExtendColumns.lean:49` | The index set of the basis of the whole space: |
| `Shape.Form.equivarianceGroup` | `Shape.Form.besselS` | 2 | abbrev | `Lib/Adelic/Poincare/BesselSubgroup.lean:20` | The Bessel subgroup 𝖲: |
| `Shape.Form.frameFixingUnipotent` | `Shape.Form.besselU0` | 2 | def | `Lib/General/LinearAlgebra/ExtendColumns.lean:164` | The subgroup 𝖴⁰ of the elements of 𝖴 that fix every vector of the frame (e_1, …, e_ϱ, z). |
| `Shape.Form.frameStabilizer` | `Shape.Form.besselH` | 2 | abbrev | `Lib/Adelic/Poincare/BesselSubgroup.lean:17` | The subgroup 𝖧 of the unitary group of the whole space fixing every e_j, every e*_j and z; |
| `Shape.Form.levelUnipotent` | `Shape.Form.besselU` | 2 | def | `Lib/General/LinearAlgebra/ExtendColumns.lean:161` | The unipotent group 𝖴: |
| `Shape.basisIndexEquiv` | `Shape.besselIndexEquiv` | 2 | def | `New/Trace/GoodIdempotent.lean:16` | The bijection from κ ⊔ {0, …, 2ϱ} to the basis indices: |
| `Shape.equivarianceGraph` | `Shape.besselGraph` | 2 | def | `New/DiscreteSeries/BesselExistence.lean:32` | The group S = H𝖴 as a graph: |
| `Shape.equivarianceGraphChart` | `Shape.besselGraphChart` | 2 | def | `New/DiscreteSeries/BesselExistence.lean:43` | The homeomorphism 𝖴 × U(κ) → S (S = `Shape.equivarianceGraph`) sending (u, h) to the pair (hu, h). |
| `Shape.equivarianceGraphMeasure` | `Shape.besselGraphMeasure` | 2 | def | `New/DiscreteSeries/BesselExistence.lean:48` | The measure on S = `Shape.equivarianceGraph` that is the image, under (u, h) ↦ (hu, h), of the product of `Shape.levelUnipotentMeasure` on 𝖴 and the compact dual measure  |
| `Shape.equivarianceGraphMeasure_finiteOnCompacts` | `Shape.besselGraphMeasure_finiteOnCompacts` | 2 | instance | `New/DiscreteSeries/BesselExistence.lean:52` |  |
| `Shape.equivarianceGraphMeasure_isMulRightInvariant` | `Shape.besselGraphMeasure_isMulRightInvariant` | 2 | instance | `New/DiscreteSeries/BesselExistence.lean:55` |  |
| `Shape.frameIndices` | `Shape.besselFrame` | 2 | def | `Lib/General/LinearAlgebra/ExtendColumns.lean:86` | The indices of the frame (f_1, …, f_n) = (e_1, …, e_ϱ, z) in the basis of the whole space. |
| `apply_inr_of_mem_levelUnipotent` | `apply_inr_of_mem_besselU` | 2 | lemma | `Lib/Adelic/Witt/FrameAction.lean:169` | For x' in 𝖴, the entries in rows outside the first block and columns outside the last block are those of the identity: |
| `continuous_equivarianceSize` | `continuous_besselSize` | 2 | lemma | `New/RealPlace/FrameNorm.lean:53` |  |
| `eq_one_of_mem_levelUnipotent_of_fix` | `eq_one_of_mem_besselU_of_fix` | 2 | lemma | `Lib/Adelic/Witt/FrameAction.lean:174` | An element of the unipotent group 𝖴 that fixes ϱ vectors whose coordinates at e*₁, …, e*_ϱ form the identity matrix is 1. |
| `equivarianceGraph_fst_mem_equivarianceGroup` | `besselGraph_fst_mem_besselS` | 2 | lemma | `New/DiscreteSeries/BesselExistence.lean:63` |  |
| `equivarianceGraph_trace_mul_sub_eq_zero` | `besselGraph_trace_mul_sub_eq_zero` | 2 | lemma | `New/DiscreteSeries/BesselExistence.lean:79` | Let s = (g, h) lie in `Shape.equivarianceGraph`, that is g ∈ h𝖴 with h in U(κ) embedded in G₁. |
| `equivarianceGroup_le_normalizer_frameFixingUnipotent` | `besselS_le_normalizer_besselU0` | 2 | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:193` | If the Gram matrix of the whole space is hermitian and invertible, the Bessel subgroup 𝖲 of the unitary group normalises the subgroup 𝖴⁰ of elements of 𝖴 fixing the frame |
| `equivarianceGroup_le_normalizer_levelUnipotent` | `besselS_le_normalizer_besselU` | 2 | lemma | `Lib/Adelic/Poincare/BesselSubgroup.lean:40` |  |
| `equivarianceSize` | `besselSize` | 2 | def | `New/Filling/BesselSystem.lean:29` | For y in G₁, the infimum of ‖sy‖ + 1 (operator norm) over s in the Bessel subgroup S. |
| `equivarianceSize_equivarianceGroup_mul` | `besselSize_besselS_mul` | 2 | lemma | `New/RealPlace/FrameNorm.lean:44` |  |
| `equivarianceSize_le` | `besselSize_le` | 2 | lemma | `New/RealPlace/FrameNorm.lean:33` |  |
| `equivarianceSize_le_norm_mul` | `besselSize_le_norm_mul` | 2 | lemma | `New/RealPlace/FrameNorm.lean:48` |  |
| `equivarianceSize_le_of_dual` | `besselSize_le_of_dual` | 2 | lemma | `New/RealPlace/FrameNorm.lean:100` | Let V_0, …, V_{2ϱ} have lengths at most M ≥ 1, with V_a = x⁻¹f_{a+1} for a ≤ ϱ, and h(V_a, V_b) = −1 if a+b = 2ϱ, 0 if a+b < 2ϱ. |
| `equivariantCorrelation` | `besselCorrelation` | 2 | def | `New/Filling/BesselSystem.lean:49` | The tensor J(γ) = ∫ W(y) ⊗ W(γ⁻¹y)^* dμ(y), with coordinates ∫ W_i(y) conj(W_j(γ⁻¹y)) dμ(y), for a vector-valued function W on a group G. |
| `equivariantValueRep` | `besselValueRep` | 2 | def | `Lib/DiscreteSeries/CuspKernel/BesselSchurBound.lean:25` | The unitary matrix representation rep of U(κ), read as a homomorphism to the continuous linear operators on the Euclidean space ℂ^I. |
| `exists_isEquivariantFunction` | `exists_isBesselFunction` | 2 | lemma | `New/DiscreteSeries/BesselExistence.lean:185` | For continuous rep with ⟨v, rep(·)v⟩ = ψ_u, l `HCParam.HasLargeGap`, b ≥ 16, phase σ − σ̄ at x, ν right Haar on `Shape.equivarianceGraph`, ν(‖p⁻¹x⁻¹sxp − 1‖ ≤ 1) ≤ bⁿ\|∫θ  |
| `exists_levelUnipotent_mul_toFrameStabilizer` | `exists_besselU_mul_toBesselH` | 2 | lemma | `Lib/Adelic/Poincare/MiddleGroupEmbedding.lean:35` |  |
| `exists_mem_levelUnipotent_eq_eichlerMap` | `exists_mem_besselU_eq_eichlerMap` | 2 | lemma | `New/Filling/EichlerFlag.lean:166` | Let x = r∑_b j_b f_b with j_b = 0 for b ≥ a, and m = h(v, ·) vanish at f_b for b < a. |
| `exists_norm_le_of_equivarianceSize_le` | `exists_norm_le_of_besselSize_le` | 2 | lemma | `New/RealPlace/FrameNorm.lean:38` | If `equivarianceSize` y ≤ T, then some u in the Bessel unipotent group 𝖴 has operator norm ‖uy‖ ≤ T. |
| `exists_toFrameStabilizer_eq` | `exists_toBesselH_eq` | 2 | lemma | `Lib/Adelic/Poincare/MiddleGroupEmbedding.lean:28` |  |
| `floorGroup_apply_frameIndices` | `floorGroup_apply_besselFrame` | 2 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:197` | For 0 ≤ b ≤ ϱ, σ in H_b and s in Q_{b+1}, the vector σf_{b+1} has coordinate zero at e_a and e*_a for a ≤ b, and the coordinate of σs f_{b+1} at every other basis vector. |
| `floorOf_frameIndices` | `floorOf_besselFrame` | 2 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:100` |  |
| `frameFixingUnipotent_sup_frameStabilizer_le_equivarianceGroup` | `besselU0_sup_besselH_le_besselS` | 2 | lemma | `Lib/Adelic/Poincare/BesselSubgroup.lean:37` |  |
| `frameIndices_castSucc` | `besselFrame_castSucc` | 2 | lemma | `Lib/Adelic/Witt/FrameAction.lean:148` |  |
| `frameIndices_injective` | `besselFrame_injective` | 2 | lemma | `Lib/Adelic/Witt/FrameAction.lean:156` |  |
| `frameIndices_last` | `besselFrame_last` | 2 | lemma | `Lib/Adelic/Witt/FrameAction.lean:151` |  |
| `frameMatrix_mul_frameStabilizer` | `frameMatrix_mul_besselH` | 2 | lemma | `Lib/Adelic/Poincare/BesselSubgroup.lean:34` |  |
| `frameStabilizer_apply_eq_or` | `besselH_apply_eq_or` | 2 | lemma | `Lib/Adelic/Poincare/BesselSubgroup.lean:64` |  |
| `hasBandLimits_of_isCutEquivariant` | `hasBandLimits_of_isCutBessel` | 2 | lemma | `New/RealPlace/BandLimits.lean:43` | Let W, F be a cut pair of Bessel functions with the numerical conditions of `IsCutEquivariant`. |
| `injective_freeEntries_levelUnipotent` | `injective_freeEntries_besselU` | 2 | lemma | `Lib/DiscreteSeries/Bessel/RealMeasures.lean:153` | The free-entry coordinates for `IsFreeEntry` are injective on the unipotent group U (`levelUnipotent`) of G₁. |
| `instIsHermUnitComplexBasisIndexJ₁` | `instIsHermUnitComplexBesselIndexJ₁` | 2 | instance | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:105` |  |
| `instSFiniteSubtypeGeneralLinearGroupBasisIndexMemSubgroupGAscConv` | `instSFiniteSubtypeGeneralLinearGroupBesselIndexMemSubgroupGAscConv` | 2 | instance | `Lib/DiscreteSeries/Bruhat/BigCell.lean:387` |  |
| `instSFiniteSubtypeGeneralLinearGroupBasisIndexMemSubgroupGDescConv` | `instSFiniteSubtypeGeneralLinearGroupBesselIndexMemSubgroupGDescConv` | 2 | instance | `Lib/DiscreteSeries/Bruhat/BigCell.lean:385` |  |
| `levelUnipotentQuotMeasure` | `besselQuotMeasure` | 2 | abbrev | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:247` | The measure on G₁ that computes integrals over 𝖴\G₁: |
| `levelUnipotent_dense` | `besselU_dense` | 2 | lemma | `New/Filling/NearTerms.lean:94` | Strong approximation for the unipotent group 𝖴 of the form H^ϱ ⊥ T, with T invertible hermitian over E: |
| `level_frameIndices` | `level_besselFrame` | 2 | lemma | `Lib/Adelic/Witt/FrameAction.lean:153` |  |
| `liftUnitri_mem_levelUnipotent` | `liftUnitri_mem_besselU` | 2 | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:213` | For every family x of entries above the diagonal of a (ϱ+1)×(ϱ+1) complex matrix, the lift of x lies in the subgroup 𝖴 (`Shape.Form.levelUnipotent`) of G₁. |
| `lintegral_unfold_equivarianceGraphMeasure` | `lintegral_unfold_besselGraphMeasure` | 2 | lemma | `New/DiscreteSeries/BesselExistence.lean:69` | Unfolding: |
| `mem_equivarianceGroup` | `mem_besselS` | 2 | lemma | `Lib/DiscreteSeries/Bruhat/BigCell.lean:186` | 𝖲 = 𝖴𝖧: |
| `mem_frameFixingUnipotent_iff` | `mem_besselU0_iff` | 2 | lemma | `Lib/Adelic/Witt/FrameAction.lean:162` |  |
| `mem_frameFixingUnipotent_iff_apply` | `mem_besselU0_iff_apply` | 2 | lemma | `Lib/DiscreteSeries/Bessel/RealMeasures.lean:23` |  |
| `mem_frameFixingUnipotent_iff_unipotentOf` | `mem_besselU0_iff_unipotentOf` | 2 | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:231` |  |
| `mem_levelUnipotent` | `mem_besselU` | 2 | lemma | `Lib/General/LinearAlgebra/ColumnLattices.lean:69` |  |
| `mem_unitaryLevel_of_levelUnipotent_mul` | `mem_unitaryLevel_of_besselU_mul` | 2 | lemma | `Lib/Adelic/Poincare/BesselSubgroup.lean:67` |  |
| `mem_unitriGroup_of_mem_levelUnipotent` | `mem_unitriGroup_of_mem_besselU` | 2 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:122` |  |
| `simpleRootSum_eq_zero_of_mem_frameStabilizer` | `simpleRootSum_eq_zero_of_mem_besselH` | 2 | lemma | `Lib/Adelic/Poincare/BesselSubgroup.lean:61` |  |
| `submatrix_mul_frameIndices` | `submatrix_mul_besselFrame` | 2 | lemma | `Lib/Adelic/Witt/FrameAction.lean:180` |  |
| `toFrameStabilizer` | `toBesselH` | 2 | def | `Lib/Adelic/Poincare/MiddleGroupEmbedding.lean:17` | The embedding of the unitary group of the identity form on A^κ into the unitary group of the whole space with middle form `Shape.middlePairingMatrix` N, acting on X₀ and  |
| `toFrameStabilizer_mem` | `toBesselH_mem` | 2 | lemma | `Lib/Adelic/Poincare/MiddleGroupEmbedding.lean:25` |  |
| `unipotentBelow_eq_levelUnipotent` | `unipotentBelow_eq_besselU` | 2 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:127` | For l ≥ ϱ, the block unitriangular group 𝒩_{<l} (`unipotentBelow`) equals the Bessel unipotent group 𝖴. |
| `unipotentBelow_le_levelUnipotent` | `unipotentBelow_le_besselU` | 2 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:130` |  |
| `unipotentOf_mem_frameFixingUnipotent` | `unipotentOf_mem_besselU0` | 2 | lemma | `Lib/DiscreteSeries/Bessel/UnipotentCoords.lean:204` |  |
| `unitriGroup_top_eq_levelUnipotent` | `unitriGroup_top_eq_besselU` | 2 | lemma | `Lib/DiscreteSeries/Bruhat/FloorGroups.lean:145` | The top group Q_{ϱ+2} equals the Bessel unipotent group 𝖴. |
| `val_toFrameStabilizer_apply_coe` | `val_toBesselH_apply_coe` | 2 | def | `Lib/Adelic/Poincare/MiddleGroupEmbedding.lean:17` | The embedding of the unitary group of the identity form on A^κ into the unitary group of the whole space with middle form `Shape.middlePairingMatrix` N, acting on X₀ and  |

Renamed, but with no declaration line of its own in the reference files (a field, an instance or a generated name): `Grading.instIsMulRightInvariantSubtypeGMemSubgroupBesselGroupHaar` to `Grading.instIsMulRightInvariantSubtypeGMemSubgroupBesselGroupInvariantMeasure`, `instIsClosedProdSubtypeGeneralLinearGroupBesselIndexComplexMemSubgroupG₁κUOfNatMatrixCoeBesselGraph` to `instIsClosedProdSubtypeGeneralLinearGroupBasisIndexComplexMemSubgroupG₁κUOfNatMatrixCoeBesselGraph`, `instIsOpenPosMeasureSubtypeProdGeneralLinearGroupBesselIndexComplexMemSubgroupG₁κUOfNatMatrixBesselGraphBesselGraphMeasure` to `instIsOpenPosMeasureSubtypeProdGeneralLinearGroupBasisIndexComplexMemSubgroupG₁κUOfNatMatrixBesselGraphBesselGraphMeasure`.

## Eponyms that are still in names (left open on purpose)

Declarations of the project whose full name still contains the word.  A word can have several meanings in the authors' text (a "Weil pair" is an element of the Weil group, not the Weil representation), so each family needs its own reading before it is renamed; this list is the to-do list.

| word | declarations |
|---|---|
| Galois | 57 |
| Schur | 53 |
| Bessel | 39 |
| Frobenius | 34 |
| Bruhat | 28 |
| Haar | 27 |
| Kisin | 22 |
| Weyl | 17 |
| Fourier | 16 |
| Cartan | 16 |
| Poincare | 15 |
| Euler | 12 |
| Mellin | 8 |
| Eichler | 7 |
| Dirichlet | 6 |
| Siegel | 6 |
| Jacobi | 5 |
| Kummer | 5 |
| Iwasawa | 5 |
| Hilbert | 5 |
| Tate | 4 |
| Weil | 3 |
| Fontaine | 3 |
| Gram | 2 |
| Selberg | 2 |
| Eisenstein | 1 |
| Hecke | 1 |
