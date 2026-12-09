Checks on the compacter copy (`grh-compacter`), 2026-12-06, same toolchain and Mathlib revision as the original:

* **It builds.** `lake build` of the 794 stripped modules: "Build completed successfully (9843 jobs)", 0 errors, no `sorry`. A full replay of the
  finished build prints 290 warning lines (264 deprecations), exactly the number that the comparator's replay of the original prints (the build ran
  in four segments: a first try with a 3 GB memory limit that made no progress, one that the 2-hour task limit killed at 9,786 of 9,843 jobs, and two short continuations,
  so its raw log is not a clean count).
  `lake build Challenge` gives the five `sorry` warnings. `Statements.lean` and `Main.lean` are byte-identical to the originals.
* **Same axioms.** `#print axioms` of the five theorems: `[propext, Classical.choice, Quot.sound]` for all five, as in the original.
* **Same export, up to names.** The exports of `Challenge` with the comparator's exporter are byte-identical (sha256 `20eb99a0...1694`). The
  export of `Main` (`leanexport`, same target list) is not: 5,172,274,527 bytes against 5,172,274,528, sha256 `6edf436e...749b` against
  `ab7b4223...115b`; the `lean4export` file differs as well (`2470d27b...c1b0` against `e4e38359...297a`). I compared the two `leanexport` files line by line
  (`scripts/linediff.py`, `scripts/classify.py`, `results/export_diff_classes.txt`): both have 94,888,225 lines, and **99 lines differ and nothing else**:
  17 are names of auxiliary private constants of the form `_private.<module>.0._auto_N`, whose index is one lower in the compacter
  (5 modules: `Lib.ClassField.GaloisCohomology.ContinuousCocycles`, `Lib.General.Groups.ValuationPair`, `New.Data.Magnitudes`,
  `Lib.DiscreteSeries.Haar.CompactDualMeasure`, `Lib.DiscreteSeries.CuspKernel.BumpConvolution`), and 82 are `lam`/`forallE` records that are identical except
  that the *bound-variable name* is `fwd` in one file and `fwd_1` in the other (74 and 8 in the two directions). Names of bound variables and a
  consistent renumbering of auxiliary constants are not part of what the kernel judges, but I did not want to rest on that argument, so the kernels were run on the
  compacter's own export (next point).
* **Where the 99 lines come from, tested.** `scripts/finddecl.py` attributes the 82 binder lines to four declarations in three modules
  (`results/export_diff_declarations.txt`); with the five modules of the `_auto_N` records that makes eight modules. I compiled each of the eight again (with the options
  of `lakefile.toml`) in three versions: the original file, the original with **only its module doc comment `/-! ... -/` deleted**, and the compacter's file
  (`scripts/comment_bisect/`, `results/comment_bisect.txt`). In all eight, the version with only the module doc deleted gives exactly the numbers or names of the compacter's
  file, and the original gives the exported ones: every `_auto_N` index of the module is lower by exactly one without the module doc (for example `8, 11, 17, 20, 25, 28` becomes
  `7, 10, 16, 19, 24, 27` in `BumpConvolution`); `fwd_1` becomes `fwd` in `Data.le_jetExponent` (4 occurrences, and 58 in its proof term `Data.le_jetExponent._proof_1_42`) and in `Data.exists_isFrobPacking` (12), and `fwd` becomes `fwd_1`
  in `CMLattice.naiveHeight_spec` (8). In `BumpConvolution`, deleting all doc comments `/-- ... -/`, or all blank lines, changes nothing. So a module doc is not inert for the
  elaborator, and these 99 lines are exactly its effect on auxiliary and binder names; I did not trace the mechanism in Lean's source, and I do not claim to know why
  the effect on `fwd` goes in both directions.
@@COMPACTER_KERNELS@@
