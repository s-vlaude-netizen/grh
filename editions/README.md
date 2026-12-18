# Editions

Three versions of the same proof, each in its own folder with its own complete source tree, its own `lakefile.toml` (so `cd editions/<name> && lake build` builds it alone)
and its own checks. They prove the same five theorems (`src/Statements.lean` and `src/Main.lean` are identical), and all of them rest on the authors' proof
([lsernau/grh-lean](https://github.com/lsernau/grh-lean), Apache 2.0, notices kept in every folder).

| edition | goal | what changes against the authors' compact edition | status (2026-12-18) |
|---|---|---|---|
| [`shortest`](shortest/) | fewest Lean tokens and characters in ordinary layout | content ideas only: Mathlib lemmas for hand-made ones, shared lemmas, dropped unused material. No renaming, no merged files, no packed lines. Comments removed. | verified: build, axioms, six kernels (round 3) |
| [`readable`](readable/) | to be read by a person | the shortest edition's code with the authors' doc comments and module docs put back, functional names for 1,055 declarations in 15 families, in two rounds (alias table `NAMES.md`), a generated map | v2 verified 2026-12-18: build exit 0 (794 modules), axioms ok, all six kernels accept (logs in `readable/verification/v2/`); v1 (560 declarations, verified 2026-12-11): logs in `readable/verification/v1/`, tree in git history |
| fast | least compile time | not built as a tree: the measured levers are small (about -25 % of the CPU time at best, see [`../analysis/fast_edition_levers.md`](../analysis/fast_edition_levers.md)); the readable edition has `lakefile.fast.toml` for quick builds (full build 83 min against 94 min, identical `.olean` files) | measured, no tree |

**How an edition is checked.** Every edition is built with the pinned Lean and Mathlib, the five theorems are checked for their axioms, and the constants of `Challenge` and
`Main` are exported. If the export is byte-identical to the one of a tree that passed the six kernels (nanoda 0.4.33, nanoda_bin 0.4.19, con-ron, con-leche, lean4lean and Lean's own),
the edition inherits that verdict, because the kernels would be shown the same file. Otherwise it gets its own kernel run. Comments and layout do reach the export, harmlessly for the kernel but visibly in the hash: exported constants carry source byte offsets (inside `match` annotations) and the numbering of auxiliary names moves, so even a pure comment edit changes the export hash (`../notes/LAYOUT_AND_EXPORT.md`). In practice an edition inherits a verdict only if its source text is byte-identical.

**Why three folders.** One tree cannot be shortest, most readable and fastest at once: documentation, layout, long names and extra lemmas cost characters; the fewest characters cost
readers; the cheapest elaboration may cost both. Each folder says what it optimises and what it gave up.

The tools that make and measure the editions are in the `math` repository, folder `riemann-lean/compact-tools/`:
`restore_docs.py` (puts the authors' documentation into a tree), `proofmap.py` (the generated map), `readability.py` (documentation and layout counts), `tokenscore.py` and `xzscore.py`
(size measures that renaming and packing cannot move much), `edition_chain.sh` (build, axioms, export hash).
