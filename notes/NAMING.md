# Functional names instead of eponyms (idea from the human, 2026-12-09)

**Idea.** Name definitions and theorems after what they are or state, not after who found them. An eponym says who, not what; for learning a proof and for working on it, the name should tell the content. The historical name stays as an alias or docstring, so the literature can still be matched.

## Scheme

1. **Say what it is or states.** Definitions: a noun for the object (`reciprocalPowerSum`), a predicate for a property (`ZerosOnCriticalLine`). Theorems follow Mathlib's convention, which already describes the statement: conclusion first, then `_of_` and the hypotheses (`zeta_ne_zero_of_one_lt_re`).
2. **Accuracy before cleverness.** The name must be true of the formal statement. An analogy is not a name: "Fourier transform of the prime distribution" describes Riemann's explicit formula (the prime-counting step function is x minus a sum over zeros of x^ρ/ρ, so the zeros act as frequencies), but the formal Riemann hypothesis is the statement that these zeros have real part 1/2. The classical equivalence with the prime-counting function (RH if and only if its error is O(√x log²x)) is not formalized here. What the project does contain is the direction it needs, for its own `primeError` term: `entireL_ne_zero_of_primeError_le` turns a bound `primeError ≤ x^(β−1)` into non-vanishing of the L-function to the right of β, and `eventually_primeError_le_rpow` proves such a bound (see `analysis/map/PROOF_MAP.md`). So the analogy goes into a docstring or the proof map, and the name follows the formal statement.
3. **Keep the eponym as an alias**, in a table (below), so each functional name maps to the original one.
4. **One concept, one word.** A controlled vocabulary (`Zero`, `Nonvanishing`, `OnLine`, `RightOf`, `Strip`, …) used the same way everywhere.
5. **No length limit in the readable edition.** The packed (line-score) edition re-shortens from a name table (our own run of the first-version renamer in the PR #3 author's `tools/`, or their `maps/names.tsv`), with hand fixes where elaboration changes.
6. **Check each name against the Lean definition, not memory.** The table carries the pretty-printed statement or definition next to the name, so a wrong name is visible.

## The five headline statements

Names of the five theorems and their statement constants are fixed by the challenge, so the entry keeps them. The functional reading:

| Theorem | Functional name of the statement | Says |
|---|---|---|
| `riemannHypothesis` (Mathlib's `RiemannHypothesis`) | `NontrivialZetaZerosHaveRealPartOneHalf` | every zero of ζ that is not a negative even integer (and not the point 1) has real part 1/2 |
| `riemannZeta_eq_zero_re` (`RiemannZetaZerosOnLine`) | the same statement, project's own definition | as above |
| `LFunction_ne_zero_of_half_lt_re` (`DirichletLNonvanishingRightOfHalf`) | `CharacterSeriesNonvanishingRightOfHalf` | for every Dirichlet character χ mod N and every s with Re s > 1/2, L(χ,s) ≠ 0, except the pole s = 1 of the trivial character |
| `LFunction_eq_zero_re` (`DirichletLZerosOnLine`) | `CharacterSeriesZerosOnLine` | every zero of L(χ,·) in the strip 0 < Re s < 1 has Re s = 1/2 |
| `LFunction_eq_zero_re_of_isPrimitive` (`PrimitiveDirichletLZerosOnLine`) | `PrimitiveCharacterSeriesZerosOnLine` | the same for primitive characters |

The project's own statement names are already close to this scheme; the eponyms come from Mathlib and from the declarations inside the proof.

## First glossary (Mathlib names the statements use)

| Eponym | What it is | Functional name |
|---|---|---|
| `riemannZeta` | Σ n^{-s} (n ≥ 1) for Re s > 1, continued to all s ≠ 1; equals the product over primes of 1/(1 − p^{-s}) | `reciprocalPowerSum` |
| `DirichletCharacter.LFunction χ` | Σ χ(n) n^{-s}, with χ multiplicative and periodic mod N, continued | `characterSeries χ` |
| `DirichletCharacter R N` | `MulChar (ZMod N) R`: a multiplicative character of the residues mod N | `MulChar (ZMod N) R` (already functional) |
| "trivial zeros" | the negative even integers | `negativeEvenIntegers` |
| "critical line" / "critical strip" | Re s = 1/2 / 0 < Re s < 1 | `realPartOneHalfLine` / `realPartBetweenZeroAndOne` |

## Scale (measured)

`analysis/naming/name_census.py` counts declared names that contain a mathematician's surname (list in the script). On the round-2 tree: **10,380 declarations, 1,086 (10.5 %) with an eponym word**. The largest words: bessel 162, hecke 142, gram 111, weyl 101, weil 95, tate 66, artin 44, haar 32, riemann 30, galois 30. So about nine in ten names are not eponyms, and the renaming is concentrated in a dozen concept families. Names of Mathlib objects used inside the proofs are not counted.

## Plan

1. **Now:** this scheme, the census and the headline statements. Done.
2. **Glossary by family** (hecke, weil, tate, artin, bessel, gram, weyl, haar, …), derived from each family's Lean definitions, as `maps/functional_names.tsv` (functional name, current name, kind, definition text, status). A suggester that proposes theorem names from the statement's shape, per Mathlib's convention, would speed this up; every name still needs review.
3. **Readable edition (decided 2026-12-10: the names go into the same proof as the documentation):** one tree with the authors' doc comments, the proof map and the functional names, so that a reader gets all three at once. Procedure: build the documented tree (v0), read the exact references from its `.ilean` files, apply the glossary (`riemann-lean/maps/functional_glossary.tsv` in the math repository) with `rename_consts.py`, build the result (v1) and replay it through the kernels with its own export, because renamed constants change the export. The record tree keeps the original names, because renaming is not a shortening tool under our rules and functional names are longer. The readable tree is the base for the structural simplification and the proof map (task #70).
   **Done 2026-12-11 (verified by all six kernels):** 560 declarations in 10 families renamed, exactly, through the compiler's reference files; the alias table is [`../editions/readable/NAMES.md`](../editions/readable/NAMES.md). The first builds found what the reference files miss (declarations written `lemma _root_.foo` inside a namespace, `@[to_additive]` twins, named arguments, names inside `simp [..]` and `aesop (add simp [..])` lists, `namespace A.B.C` below the first renamed component, multi-line `open`, a tactic block that starts after `by` and loses its column when the name before it grows); each is fixed in the tool (`rename_consts.py`, `leftover_scan.py` as a check) or in `maps/rename_fixups.tsv`. The verdict of the kernels on the renamed tree is in [`../editions/readable/README.md`](../editions/readable/README.md).
   **Round 2, done 2026-12-18 (verified by all six kernels, 20:21 UTC):** 523 more constants renamed (`riemann-lean/maps/functional_glossary_v2.tsv` in the math repository): the Hecke operator is a double coset operator, the Weil representation an oscillator representation, the Tate module a roots-of-unity module, the Hodge filtration a t-adic filtration, and the Bessel function and its system an equivariant function and system; names whose meaning the authors' docs do not settle stay. Declarations with a surname in the name fell from 7.7 % (v1) to 3.9 % (v2). Two more things the exact rename could not know, both found by the first build and fixed: (a) a longer name moves a `let`/`have`/`by` column and the lines below it no longer parse (`compact-tools/layout_scan.py` finds such places by comparing both trees token by token and cuts the line; exactly one in the whole tree), (b) `simp` with permutation lemmas orders factors by the lexicographic order of constant names, so a rename can change a normal form (one `simp` step in `Lib/Weil/Construction/Projections.lean` had to state its fact in an order-free form). Left open on purpose: Galois, Schur, Bessel (the objects whose docs say only "Bessel"), Frobenius, Bruhat, Haar, Kisin, ... (list at the end of [`../editions/readable/NAMES.md`](../editions/readable/NAMES.md)).
4. **Packed edition:** the PR #3 author published the layout scripts and a first version of the renamer, not the final renamer or merger (their `tools/README.md`); their `maps/names.tsv` records the final names. A renaming run on our tree needs hand fixes where elaboration changes (`simp` orders by name), so the two name tables (functional names for reading, short names for lines) are separate steps from the original names.
