The checking is of two kinds, and only the second is a verdict on the tree as it stands.

**Per edit, while the tree was made.** Each edited module was compiled as the real module in a private source tree, and the constants it declares were compared with those of the previous verified
build (`compact-tools/OleanDiff.lean`: the same constants, alpha-equivalent types, equal values for every non-theorem; the values of theorems are not compared). That certificate cannot see simp sets,
instances, notations or attribute registrations (`COMPACT_LOG.md` section 6a: the first full rebuild of round 1 failed on an edit that the certificate had passed). Its limits are the reason for the second kind.

**On the finished tree.**

1. `lake build` of all 9,843 jobs with Lean v4.35.0 and Mathlib `56a00585`: no errors. The container was restarted at 04:26 UTC and the build was killed at module 9,550 of 9,843; Lake resumed from the finished
   modules. No source file was edited between the commit that fixes the tree (03:39:28 UTC) and the end of the build: {{CLEAN_CHECK}} A resumed build is not one clean run: the modules that were finished before the restart were not compiled again.
2. `#print axioms` on the five theorems: `propext`, `Classical.choice`, `Quot.sound`, and no `sorryAx`.
3. The comparator's statement comparison against `Challenge.lean` and its axiom check passed; the export of `Challenge` is byte-identical to the stored one.
4. The export of `Main` was accepted by nanoda 0.4.33 and Lean's own kernel (`lake comparator`), by con-ron, con-leche and lean4lean (each on the export file), and then by one complete `lake comparator` run
   with all five external kernels and Lean's own kernel: `Your solution is okay!`. Times and counts: `KERNEL_CHECK.md` section 9; the logs are in `compact-log/round2/final-verify/`.

**What happened on the way.** The first lean4lean attempt was killed by the container's memory limit after four minutes (peak 7,079 MB; `direct_d5.oom_killed.log`), because a search job of mine ran next to it. The pipeline
looks for running golf jobs only when it starts, and I had started the search afterwards. It is not a verdict of the checker: I stopped the search, ran the stage again alone, and no search ran during the stages after it.

**What this does not cover.** The kernels check the exported terms. That Lean's elaborator, the exporter and the Mathlib that is imported are right is trusted (`KERNEL_CHECK.md` sections 3 and 8 say what the trusted base is). The comparison
of the statements is the comparator's; I did not audit the statements again in this round, and `Statements.lean`, `Main.lean` and `Challenge.lean` are {{STATEMENTS_IDENTICAL}}
