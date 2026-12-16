# The numbered names in the Alpöge–Anonymous–Claude Lean sources

Text-level analysis, 2026-12-15, plus compile tests, 2026-12-16 (`shortening.md` sections 7 and 9): the import closure of the rational abc statement (project-11, 2,511 modules)
compiles with plain `lean` 4.35.0 on Mathlib `56a00585` after 14 small text patches in 11 modules, with larger resource limits and a raised Linux `vm.max_map_count`; the
authors' pin is Lean 4.34.1 / Mathlib d13f23b7, which I did not use. The 15 projects have 14.6 million lines (here: 4 cores, 15 GB). I make no claim about the other 14 projects and
no claim of an independent confirmation of the proofs. The same closure also compiles with the declarations its statement never reaches removed (2,372 modules, -9.2 % of the characters, section 9), alone and together with the short names (-19.7 % of the characters, -23.2 % non-whitespace). The MIT verification page (<https://math.mit.edu/~drew/alpoge-anon-claude/index.html>) reports the checks MIT ran, and I did not reproduce them.
Source: the 14 tarballs listed on <https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html>, every SHA-256 checked against
the published `tarballs.sha256`; unpacked into fresh directories, read as text, nothing executed. The X post that started the
discussion could not be fetched; I only had a screenshot of a third-party text, so I answer its concrete claims and nothing else.
I found no explanation of the numbering on MIT's pages or on the author's homepage, and the files cannot show why it was done.

## 1. The corpus

| | |
|---|---|
| `.lean` files in the 14 tarballs | 100,481 (15 projects) |
| distinct file contents | 39,600 (61 % of the files are byte-identical copies shared between projects) |
| distinct lines / characters | 6,004,532 / 315,497,891 |
| numbered atoms (`w`/`v` + 6 digits) | 282,309 distinct (278,066 `w`, 4,243 `v`), 6,446,202 occurrences |
| declarations (not namespaces) | 402,380, of which 387,293 (96.3 %) end in a numbered name (a lower bound: other prefixes such as `tow058570`, `E291425` also occur) |
| comments and docstrings (`--`, `/-`, `/--`, `/-!`) | **0** in all 39,600 files |

The statement files (`Statements/*.lean`) are readable. Everything inside the proof modules `P/M#####.lean` is numbered.

## 2. What the numbers are

* They are uniform random 6-digit numbers (project-01: deciles of 0–999,999 all ≈ 7.3k) with **no relation to definition order**
  (Spearman correlation between position in file and number: 0.001 over 1,031 files with ≥ 20 numbered declarations). `w` and `v`
  numbers overlap 117 times, as expected for independent draws (109), so it is not one shuffled counter.
* One number is **one name component, reused everywhere**: `v121055` ends 424 different declarations, `v921748` ends 39 with
  unrelated meanings (a germ type, a lexicographic product of `Fin`s, a valuation structure). So naming must be done per
  declaration in context; a rename by number alone is only valid for the certain names below.
* Module numbers `P.M#####` carry a weak dependency signal (70.9 % of 17,135 import edges point to a higher number); identifiers do not.
* Of the plain (non-numbered) declared names left, 92 % are at most 5 characters long.
* The same module name has identical content in different projects in 89 % of the cases (1,520 of 1,707 names shared between
  project-01 and projects 11–13), so a name table carries over between projects.

So this is **not** an AI numbering functions as it goes: it looks like a scripted, consistent renaming pass plus comment stripping.
Why it was done is not something the files can tell.

## 3. What the authors' own bridge files give back (certain names)

Each of the 41 statements has at least one `Statements/<Name>Proved*.lean` (56 files). In all 56 the last theorem is stated with a
readable name (`AbcInequalityRationals.Statement`, …); if Lean accepts the file, that readable statement is proved whatever the
internal names are. In 41 of the 52 plain Proved files there are also `rfl` bridges between readable and numbered definitions
(crude text match), e.g. for abc over ℚ:

```lean
theorem w072955.w685450 :
    @AbcInequalityRationals.AbcStatement.naturalRadical = @_root_.w351061.w856042 ∧ …  := ⟨rfl, rfl, rfl, rfl⟩
theorem w072955.w118672 : AbcInequalityRationals.Statement = (type_of% w439130.w398142) := rfl
theorem w072955.w765667 : AbcInequalityRationals.Statement := w439130.w398142
```

The readable name has exactly one more component than the numbered one (the statement's own namespace) in all 415 distinct
pairs, and the rest lines up component by component: of 370 aligned numbers, **367 map to exactly one readable component**
(`names_certain.tsv`; 3 ambiguous: `v819083`, `v992012`, `w330191`). `alpoge_rename.py` applies them:

```lean
-- before                                          -- after
namespace w439130                                  namespace Arithmetic
theorem w398142 : w351061.w773498 :=               theorem w398142 : AbcStatement.AbcInequality :=
  w873140.v942309.1                                  w873140.v942309.1
```

The anchored numbers cover at least 3.7 % of all occurrences (239,107 of 6,446,202); `w439130` = `Arithmetic` alone is 61,258.

| number | reading | basis |
|---|---|---|
| `w439130` | `Arithmetic` (root namespace) | 269 anchors agree |
| `w351061` | `AbcStatement` | 20 anchors |
| `w351061.w856042`, `.w481361`, `.w719260`, `.w773498` | `naturalRadical`, `NaturalInequalityAt`, `tower`, `AbcInequality` | `rfl` bridge |
| `w439130.w398142` | the theorem proving `AbcInequality` (module `P.M51623`, a 42-line hub that derives it and two other statements from the `w873140.*` family) | Proved file |
| `w072955.w765667` | bridge theorem: readable `Statement` := `Arithmetic.w398142` | Proved file |
| `w403962` | `ExplicitBounds` | 5 anchors |
| `w340002` / `v506607` | `AlgebraicNumbers` / `Space` (ℂⁿ) | 1 anchor each; the bodies (`(algebraicClosure ℚ ℂ).toSubfield`, `Fin n → ℂ`) agree |
| `v921748 k F` | normalised discrete valuations of `F` that are trivial on `k` (a place of `F/k`) | read: `P.M84431`, in the import closure of `P.M22562` |
| `v121985` | order of vanishing: `P.v121985 f = -WithZero.log (P.1 f)` | read, same module |

## 4. The example from the screenshot, `w143389`

```lean
theorem w143389 {y : F} (hy : ∀ P : v921748 k F, 0 ≤ P.v121985 x → 0 ≤ P.v121985 y)
    (hgen : IntermediateField.adjoin k {x, y} = ⊤) (f : F)
    (hf : ∀ P : v921748 k F, 0 ≤ P.v121985 x → 0 ≤ P.v121985 f) :
    Polynomial.aeval y (Polynomial.derivative (minpoly k⟮x⟯ y)) * f ∈ Algebra.adjoin k {x, y}
```

With `v921748 → Place`, `v121985 → ord` (scoped names in `names_inferred.tsv`) it reads as a normal Mathlib lemma. Meaning: `F` is a
function field over an algebraically closed `k` with a separating element `x` (hypotheses `hx` in the module; `hx.1` gives
`FiniteDimensional k⟮x⟯ F`, `hx.2` separability). If `y` and `f` have no pole at any place where `x` has none, then `g′(y)·f ∈ k[x, y]`,
with `g` the minimal polynomial of `y` over `k(x)`. That is the classical fact that the derivative of the minimal polynomial (Dedekind's
different) clears denominators of the integral closure of `k[x]`. A descriptive name: `derivative_minpoly_mul_mem_adjoin_of_ord_nonneg`.

## 5. Static hygiene scan (`hygiene.txt`, `macros.txt`) — not a verification

Over all 39,600 distinct files: `sorry` 0, `axiom` 0, `native_decide`/`ofReduceBool` 0, `unsafe`/`implemented_by`/`extern` 0, `opaque` 0,
`#eval`/`run_cmd` 0, `initialize` 0, `IO.`/`Lean.Elab`/`Lean.Meta` 0. Meta-code: 46 definitions in 30 files (42 tactic `macro`s,
2 `syntax`, 2 `macro_rules`, all for tactics). `set_option` appears in 9,209 files, `notation`/`infix` in 117.

## 6. What this does not do, and how to extend it

* Compiled: only the closure of one statement (2,511 of the roughly 40,000 distinct files), with patches (`shortening.md` sections 7 and 9; the pruned variant is a derived text that I do not redistribute, only the removal lists and tools). No second kernel, no claim that the proofs or the formal statements are correct. Static checks cannot replace the kernel check.
* 99.9 % of the numbers stay unnamed: 282,309 atoms; the 1,000 most used cover 39.1 % of all occurrences (top 100: 14.9 %, top 10,000: 68.5 %;
  2,269 atoms for 50 %, 29,016 for 80 %). `atoms_top3000.tsv` is the work list (best declaration site and header per atom).
* Naming beyond the certain names needs reading in context: `alpoge_dossier.py --closure PROJECT MODULE ROOT… -- ATOM…` prints the
  declarations an atom can refer to from a given module. Names are only valid inside the scope they were read in (`names_inferred.tsv` has a scope column).
* The cheapest complete fix is on the authors' side: publish the name dictionary that the renaming step must have used.

## 7. Why numbered? What the files can and cannot say

Two readings of the numbering were tested against the data. A renaming script leaves the same traces whatever its
purpose, so the files cannot settle it, and nothing here asserts intent.

| Measurement | Value |
|---|---|
| Numbered names are fixed width (`w`/`v` + 6 digits), all 282,309 distinct ones | 7 characters |
| Ids are uniform over 0..999,999 | project-01 deciles about 7.3k each |
| Spearman(definition order, id), 1,031 files with at least 20 numbered declarations | 0.0011 |
| Spearman(occurrence count, id), all 282,309 names | -0.0022 |
| Numbers shared by a `w` and a `v` name | 117 observed, 109 expected for independent draws |
| Comments or docstrings in the 39,600 distinct files | 0 |
| Mean length of the 367 recovered readable names | 11.8 characters (10.7 weighted by use), against 7 for the ids |

* **"The numbering shortens the text."** Renaming the anchored names removes about 3.7 characters per occurrence, and
  stripping every comment shortens the files too. But the ids are fixed width and not ordered by frequency (a scheme
  aimed at size would give the most frequent names the shortest ids). Compressed size before and after was not
  measured, so shortening is a side effect that fits the data, not a demonstrated aim.
* **"The numbering anonymises or protects."** Equally consistent: one dictionary (the same number always stands for
  the same name component), applied before elaboration. The `tow...`/`tov...` names are Lean's own projections, `to`
  plus a renamed parent structure, which shows the renaming happened before Lean ran.
* **What can be said.** A dictionary exists on the authors' side and the release contains no key. The readable
  statements are tied to the numbered proofs by the authors' own `*Proved.lean` files (section 3). Why the names are
  numbered is not visible in the files.
* **`v` and `w`.** No documented meaning. `v` names tend to be recurring generic names (among the top 30,000: 1,944 `v`
  names with median 103 occurrences, 67 % ending at least 5 declarations; 28,056 `w` names with median 46, 17 %);
  `v` is 13 % of all occurrences. A tendency, not a rule.

## 8. Architecture of the abc proof (read from the definitions; the names are mine)

The statement side is readable (`Statements/AbcInequalityRationals.lean`): `AbcInequality := forall n,
NaturalInequalityAt (1/(n+1)) (tower 3 (12 n + 90))`, with `naturalRadical m = prod of the primes of m` and
`tower 0 x = x`, `tower (h+1) x = 2^tower h x`. The hub `P/M51623.lean` proves it by one call of the master theorem
`w053171` (`P/M95433.lean:21`, here `abc_of_uniformBound`). It concludes `AbcInequality` and the triple-log form, and has
four hypotheses (my reading):

1. `w570589`: for every explicit uniform bound `B` of a Diophantine-approximation-type property (`v285448`), the
   inequality "above a height" holds for every `j >= 2` (the arithmetic input; supplied in the hub);
2. `SizeBound`: the auxiliary data has size at most `2^(48 j (depth j + 1))`;
3. `UniformOfAboveHeight`: from the above-height inequality below `tower 2 x` get `NaturalInequalityAt (1/(n+1))
   (tower 3 (x+1))` (turns a threshold statement into a uniform constant);
4. `TripleLogOfTowerBounds`: tower bounds on the thresholds give the triple-log form.

The same file proves `w586686`, the explicit uniform bound, from an auxiliary-datum hypothesis `w779380 w885786` and an
explicit approximation statement `E.w969710.w734085`. Scoped names for these are in `names_inferred.tsv` (scope
`P.M51623,P.M95433,P.M09223,P.M41697,P.M23522,P.M62387`); they are readings of the definitions, not authors' names.

## Files

`names_certain.tsv` (367 atoms), `names_inferred.tsv`, `rosetta_pairs.tsv` (415 pairs), `atoms_top3000.tsv`, `summary.txt`, `hygiene.txt`, `macros.txt`.
Tools in `math/riemann-lean/compact-tools/`: `alpoge_index.py` (index), `alpoge_names.py` (certain names), `alpoge_dossier.py`, `alpoge_rename.py`,
`alpoge_hygiene.py`. Reproduce: unpack the tarballs into one directory each, then
`python3 -I alpoge_index.py OUT ROOT…` → `python3 -I alpoge_names.py OUT OUT` (about 25 s on 4 cores).
- `shortening.md` with `shorten_summary.txt`, `clones_across_files_*.tsv`, `clones_in_project*`, `dead_*`, `closures.tsv`: size, redundancy, closure sizes per statement, the mirror check, the compile test of one closure (original and short names) with its patches, summaries and the two failure classes of a renaming, and the pruning of unreached declarations with its lists (`compile/`, `compile/prune/`).
