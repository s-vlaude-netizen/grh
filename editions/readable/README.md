# Readable edition, v1

The code of [`../shortest`](../shortest/) with two things added, so that it can be read: the authors' documentation (**6,177 of their 6,182 doc comments** on declarations and the **module doc of
every file** that has one upstream) and **functional names** for 560 declarations (10 families of eponyms, [`NAMES.md`](NAMES.md)): a Gram matrix is a `pairingMatrix`, an Artin map a reciprocity map,
a Haar measure an `invariantMeasure`, a Hecke character an `IdeleClassChar`, and so on. The proof is the same, names and comments are the only difference. A generated map ([`MAP.md`](MAP.md)) lists the
793 files in 292 strands.

## How to read it

1. **What is claimed.** Read `src/Statements.lean` (it imports only Mathlib), the five statements in `src/Main.lean`, and the axioms `#print axioms` reports
   (`propext`, `Classical.choice`, `Quot.sound`). Everything else lives inside the proof.
2. **Order of reading.** [`MAP.md`](MAP.md) is generated from the module docs and the imports (`proofmap.py`): the files below `Main` with the size of what each one needs, and a table of 292 strands.
   [`NAMES.md`](NAMES.md) is the alias table: new name, old name, where it is declared, the authors' first sentence about it, and the list of eponyms that are still in names.
   [`GUIDE.md`](GUIDE.md) and [`REFERENCES.md`](REFERENCES.md) are the authors' texts, unchanged (they use the old names; `NAMES.md` translates).
3. **Each file** opens with a module doc: the part of the proof it belongs to (`Part of: ...`, `Known result: ...`, `Set-up for this proof: ...`) and `This file: ...`.
   56.4 % of the declarations carry a doc comment, in the authors' words; the rest are plain.

## What the numbers say

`readability.py` counts documentation, the size of declarations, layout and names (files that `Main` reaches, comments blanked except for the documentation columns):

| edition | files | declarations | with doc comment % | files with module doc % | doc chars per 100 code chars | decl length median | decl length p90 | longest decl | decls over 40 lines % | mean line width | lines over 100 chars % | mean name length | names with a surname % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| authors' compact | 793 | 10931 | 56.5 | 99.9 | 26.3 | 3 | 14 | 155 | 2.6 | 72.4 | 0.1 | 20.1 | 10.4 |
| ../shortest | 793 | 10931 | 0.0 | 0.0 | 0.0 | 3 | 14 | 155 | 2.5 | 72.0 | 0.1 | 20.1 | 10.4 |
| readable v0 | 793 | 10931 | 56.4 | 99.9 | 26.4 | 3 | 14 | 155 | 2.6 | 72.0 | 0.1 | 20.1 | 10.4 |
| readable v1 | 793 | 10931 | 56.4 | 99.9 | 26.3 | 3 | 14 | 155 | 2.6 | 72.3 | 1.1 | 20.4 | 7.7 |

Declaration length is in code lines up to the next declaration. The tool has no verdict on readability. What moved: names with a surname fell from 10.4 % to 7.7 %, the mean name grew by 0.3 characters, and
1.1 % of the lines are now longer than 100 characters (0.1 % before; longer names push some lines over). Declarations are as long as before (155 lines at most): the structure has not been touched yet.

## How it was made and checked

```
python3 riemann-lean/compact-tools/restore_docs.py BASE OURS THEIRS OUT                # documentation (v0): three-way merge, every file's tokens checked
python3 riemann-lean/compact-tools/make_name_map.py GLOSSARY BUILD SRC MAP TABLE       # old name -> functional name, component by component
python3 riemann-lean/compact-tools/rename_consts.py SRC BUILD MAP OUT                  # the exact rename (see below)
python3 riemann-lean/compact-tools/rename_docs.py CODE OUT MAP                         # names inside comments
python3 riemann-lean/compact-tools/apply_fixups.py OUT riemann-lean/maps/rename_fixups.tsv
python3 riemann-lean/compact-tools/leftover_scan.py OUT MAP --allow=haar               # no old name may be left in the code
```
`rename_consts.py` does not search and replace. The reference files (`.ilean`) that the build of the v0 tree wrote give the exact range of every use and declaration of every constant; each range is re-spelled,
the `namespace`, `end` and `open` commands are followed through the files, and a tactic block that starts after `by` on the same line keeps its column. The edited file must have the same tokens as before except for renamed
identifiers. Five places the reference files do not record were found by builds and the scan, and are fixed by hand in `maps/rename_fixups.tsv` (a name inside `simp [..]` and `aesop (add simp [..])` lists, a named
argument, the twin name of an `@[to_additive]` lemma). Rules: `maps/functional_glossary.tsv`; names that echo a Mathlib term (`IsHaarMeasure`, `HaarChar`, ...) keep it.

**Status of the proof check (2026-12-11):** the tree builds with the pinned Lean and Mathlib (793 modules, exit code 0, no errors), `lake build Challenge` passed, and the five theorems depend only on `propext`,
`Classical.choice` and `Quot.sound`. The export of `Challenge` is byte-identical to the shortest edition's (`20eb99a0...`), so the statements are the same. The export of `Main` is not (`fb864424...` against `4ea53551...`:
names, like comments, reach the exported constants, see [`../../notes/LAYOUT_AND_EXPORT.md`](../../notes/LAYOUT_AND_EXPORT.md)), so this edition inherits no kernel verdict and gets its own run.
**Verdict (2026-12-11, 08:05 UTC): verified.** The complete comparator run, with all six kernels in one `lake comparator` run, accepted this export: nanoda 0.4.33, nanoda_bin 0.4.19, con-ron, con-leche, lean4lean (204,701 declarations checked) and Lean's own kernel ("Your solution is okay!"; the run took 2 h 11 min). Before it, four separate runs had accepted the same export: nanoda 0.4.33 with Lean's own kernel (through `lake comparator`, 04:04 UTC), con-ron and con-leche (204,704 declarations each) and lean4lean (47 min). The logs, the pipeline protocol and the alias map are in [`verification/`](verification/).

**Quick build for reading and editing:** `lake -f lakefile.fast.toml build` builds the same sources with `debug.skipKernelTC` (the build skips its own kernel check), about 14 % faster per module (measured on two modules, see [`../../analysis/fast_edition_levers.md`](../../analysis/fast_edition_levers.md)). It is no evidence for anything; the verdict above was made with `lakefile.toml`.

## Next

- the open eponyms (the last table of [`NAMES.md`](NAMES.md): Bessel, Hecke, Weil, Hodge, Tate, ...): each family needs its own reading, a word can mean several things in the authors' text,
- shared lemmas extracted from repeated proof steps, with a proof map that follows them,
- documentation for the 43.6 % of declarations that have none, starting with those on the path from `Main`.

Licence and attribution: Apache 2.0, see `LICENSE`, `NOTICE`, `ATTRIBUTION.md` (as in the authors' edition; they are Anthropic's, not ours).
