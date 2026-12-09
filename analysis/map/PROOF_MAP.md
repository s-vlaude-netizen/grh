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

## Next steps for the simplification (none done yet)

1. Read the definitions on the spine (`Data`, `primeError`, `entireL`) and the statements of the spine theorems, and write one plain sentence per spine module. Rename nothing in the record tree; the functional-name table (`notes/NAMING.md`) is for the readable edition.
2. Search for families of near-duplicate declarations by statement shape (for example parallel `Rows` and `Columns` constructions), then extract shared lemmas. The extraction of exact repeats was done in round 1; near-duplicates are what remains.
3. For each extraction, rebuild and replay through the kernels before claiming anything.
