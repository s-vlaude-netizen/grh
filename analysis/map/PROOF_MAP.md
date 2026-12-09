# Map of the proof (round-2 tree, verified 2026-12-09)

A reading guide to the Lean development, in two parts: what the Lean text of the top says (read by hand), and a mechanical map of all 794 modules (`proof_map.py`, output in [`data_depth2.md`](data_depth2.md)). It is the first step of the structural simplification: before extracting shared lemmas or splitting strands, one needs to see the strands.

Source: the verified snapshot of the round-2 tree (branch `backup/round2-verified`, `src/`). The proof is Levent Alpöge's, formalized with Claude (comment in `Main.lean`).

## Size

794 modules, 10,935 declarations, 4,499,652 non-whitespace characters. `Lib` (the library the argument rests on): 573 modules, 67.6 % of the characters. `New` (the new argument): 219 modules, 32.4 %. The longest chain of imports between project modules is 55 modules long.

## The top of the proof, read from `New/Main.lean`

The file is 2.9 k characters. Its five declarations are the whole skeleton:

1. **`New.zeta_zeros_on_line` and `New.zeros_on_line`** derive the two "zeros on the line" statements from `DirichletLNonvanishingRightOfHalf` (every Dirichlet L-function is non-zero to the right of Re s = 1/2, apart from the pole). They use the functional equation (`LFunction_one_sub_eq_zero`, `completedRiemannZeta_one_sub`, the Γ-factor): a zero in the strip would be mirrored at s ↦ 1 − s, so it can only sit on the line. The Riemann case is the modulus-1 character (`h 1 1 s`, `h 1 1 (1 - s)`).
2. **`New.grh : DirichletLNonvanishingRightOfHalf`** takes ρ with Re ρ > 1/2, sets ε = (min(Re ρ, 1) − 1/2)/51 and β = 8ε + 1/2, moves the character to a level that is a multiple of 18480, and applies the library lemma `entireL_ne_zero_of_primeError_le`. That lemma turns a bound `primeError ≤ x^(β−1)` into non-vanishing of the L-function to the right of β.
3. **`eventually_primeError_le_rpow`** supplies that bound: for parameters P and 0 < ε < 1/100, eventually (x → ∞) `primeError P.d P.N₀ x ≤ x^(8ε + 1/2 − 1)`. It picks a `Data P` (the package of choices built in `New/Data`), a point x in a suitable window, and reduces the bound to the next lemma.
4. **`star_inequality`**: for `D : Data P`, `D.m * D.remainder ≤ D.logB ^ 2 * D.budget`. Its proof combines `integral_forms_long` (from `New.Endgame.LongForms`: integral forms are long) with the family produced by `exists_family_covolumeSq_le` (short forms, index bound), which come from `New.Endgame.ShortAndEnough` (`short_forms`, `enough_forms`). Reading of the names: a lower bound for the size of integral forms is squeezed against an upper bound for a family of short forms.
5. Everything else, in `New.Seesaw`, `New.Filling`, `New.Trace`, `New.Exchange`, `New.Selmer`, `New.Columns`, `New.Rows`, `New.Data` and so on, builds `Data` and proves the facts these two modules need, resting on `Lib`.

So the argument has the shape: **prime-error bound with exponent just above 1/2 ⇒ no zeros to the right of that exponent ⇒ zeros on the line by symmetry.** This matches the informal picture of the zeros as frequencies of the prime-counting function. The classical equivalence with the prime-counting function is not formalized; the project proves the direction it needs for its own `primeError`.

What I have not read yet: the definitions of `primeError`, `Data`, `entireL` and the modules behind steps 4 and 5. The descriptions above of steps 4 and 5 rest on declaration names and on the shape of the statements, not on the proofs.

## The longest chain of imports (reading order from the top)

From `Main` down: `New.Main`, `New.Endgame.LongForms`, `New.Endgame.ShortAndEnough`, `New.Seesaw.SeesawTheorem`, `New.Filling.FillingTheorem`, `New.Filling.RowDimension`, `New.Trace.GoodFormTransfer`, `New.Trace.LabelRigidity`, `New.Exchange.*`, `New.Seesaw.PairTensorData`, `New.Selmer.FitTwists`, `New.Columns.ColumnDefs`, `New.Data.ChosenPlaceLevels`, then into `Lib.SiegelWeil.Formula`, `Lib.Weil.*` (Weil representation: `Unramified`, `Lift`, `DualPair`, `MixedModel`, `Construction`, `Fock`) and further. The full chain with sizes is in `data_depth2.md`.

## What the map shows (facts)

- Almost every group of modules imports from and is imported by other groups: directories are not layers. The module graph itself is acyclic; the table gives each group's range of depths (longest import chain below a module).
- No module is imported by more than 11 others. There is no hub of shared lemmas; repeated structure has to be found by the shape of statements and proofs, not by import counts.
- The new argument (`New`) is a third of the text. The library groups `Lib.Weil`, `Lib.Shimura`, `Lib.Cohomology`, `Lib.General`, `Lib.ClassField` and `Lib.PadicHodge` are each 5–8 % of the characters.

## What the groups are about, and how they line up with the author's remark (name-based, not verified)

The tree has no comments at all (no module docstrings, no `--` lines), so what a group is about has to come from its declaration names. [`group_words.py`](group_words.py) lists, per group, the words that its declaration names use often and other groups rarely use; the table is in [`words.md`](words.md). Examples: `Lib.Shimura` (theta, appell, humbert, torsion), `Lib.Weil` (heis, vac, grading: a Weil-representation / Heisenberg setting), `Lib.PadicHodge` (ainf, witt, crys, frob: p-adic Hodge theory), `Lib.ClassField` (artin, idele, tame), `New.Filling` (bessel, amplitude, energy, frame), `New.Selmer` (selmer, ribet, pencil), `New.Lift` (kummer, kisin, pairing), `New.Columns` (marked, collision, loss), `New.Endgame` (prime, error, remainder, lambda, polar).

Levent Alpöge's four-page remark (https://alpo.ge/remark.pdf, read 2026-12-09) is an informal timeline of twenty ideas, not a proof outline. It says the argument is "incredibly long", that he expects it "will be massively simplified, likely immediately", and that Lean is the actual statement of the argument. Matching its items to the module groups by the words above gives this *hypothesis*; no row has been checked by reading the Lean text.

| Idea in the remark (item number) | Groups whose names point to it | Evidence from names only |
|---|---|---|
| Stepanov-type determinant; a derivation on a CM curve (1, 2, 4) | `New.Curve`, `Lib.CM` | `jet`, `parameters`, `vacuum`; `lattice`, `taylor`, `deriv` |
| Iterated theta lifts, their norms and divisibility (8, 9, 10) | `New.Lift`, `New.TwistedHecke`, `Lib.Shimura`, `Lib.Weil` | `theta` (84 in `Lib.Shimura`), `kummer`, `kisin`, `pairing`; `heis`, `grading` |
| Seesaw; period of the lift is a Bessel period (12) | `New.Seesaw`, `New.Filling`, `Lib.Adelic` | `bessel` (61 in `New.Filling`), `grading`, `adapted` |
| Cost of each lift; gluing an integral structure across Hecke characters (14, 15) | `New.Exchange`, `New.Filling` | `grid`, `datum`, `tidy`, `exchange`; unclear |
| Relative trace formula; norm of a projected Poincaré series; approximate orthogonality of columns (16) | `New.Columns`, `New.Rows`, `New.Trace` | `marked`, `collision`, `carrier`, `splitting`, `rigid` |
| Classes in H¹ that twisting cannot kill; a weakening of Vandiver (17) | `New.Selmer`, `Lib.Cohomology`, `Lib.ClassField`, `Lib.PadicHodge` | `selmer`, `ribet`; `leray`, `hodge`; `artin` |
| Covolumes, index of theta series, congruences between lifts and forms (18) | `New.Heights`, `New.Rows`, `New.RealPlace` | `height`, `dyad`; `volume`; `measure`, `gauge` |
| Positivity from a determinant; von Mangoldt sums, explicit-formula test function (4, 5, 6) | `New.Endgame`, `Lib.Analytic`, `Lib.SiegelWeil` | `prime`, `error`, `lambda`, `polar`; `mellin`, `gaussian` |
| Iwasawa tower; choice of tower (11, 19) | unclear (`Lib.Cyclotomic`, `New.Patching`?) | `stickelberger`, `weighted` |

What this does and does not give. It says where the ideas of the remark probably live, so a reader of the Lean text knows which of the 40 groups to open first for which idea. It does not show that any group is needed in this form, and it gives no simplification by itself.

## Next steps for the simplification (none done yet)

1. Read the definitions on the spine (`Data`; `primeError` and `entireL` were read 2026-12-09, from the Lean text of `New/Endgame/PrimeError.lean` and `Lib/General/NumberTheory/QuadField.lean`: `entireL χ` is the Dirichlet L-function of χ made entire (the trivial character is replaced by Mathlib's version without the pole). With `λ(k) = residueClass M 1 k · (1 − χ_d(k))`, where `residueClass` is Mathlib's, judging by the lemmas used to bound it the von Mangoldt function restricted to k ≡ 1 mod M, which I did not read, and `χ_d` the quadratic character mod the prime `d`, the file defines `primeError d M x = Σ_{k≤x} λ(k)/k − (1/x)·Σ_{k≤x} λ(k) − log x / φ(M) − Re(logDerivMean d M 1)`, where `logDerivMean d M s = (Σ_ξ (L'/L(quadTwist ξ d) − L'/L(ξ))(s) − 1) / φ(M)` and ξ runs over the characters mod M. So `primeError` is the error term in an asymptotic for weighted von Mangoldt sums in a residue class; the bound `primeError ≤ x^(8ε − 1/2)` is what the proof feeds back into the L-functions) and the statements of the spine theorems, and write one plain sentence per spine module. Rename nothing in the record tree; the functional-name table (`notes/NAMING.md`) is for the readable edition.
2. Search for families of near-duplicate declarations by statement shape (for example parallel `Rows` and `Columns` constructions), then extract shared lemmas. The extraction of exact repeats was done in round 1; near-duplicates are what remains.
3. For each extraction, rebuild and replay through the kernels before claiming anything.
