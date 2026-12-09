#!/usr/bin/env python3
"""python3 -I apply_docs.py FINAL_SENTENCE  : edit README.md, HANDOFF.md, SESSIONS.md in /home/user/math after the last stage has finished.
FINAL_SENTENCE = the exact words for the end of the comparator run, e.g.  ended with `Your solution is okay!`   (no '@@')"""
import sys
fin = sys.argv[1]
assert '@@' not in fin
R = '/home/user/math/riemann-lean/README.md'; H = '/home/user/math/HANDOFF.md'; S = '/home/user/math/SESSIONS.md'
def edit(path, pairs):
    s = open(path, encoding='utf8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (path, old[:80], s.count(old))
        s = s.replace(old, new)
    open(path, 'w', encoding='utf8').write(s)
chain = "nanoda 0.4.33 and 0.4.19, con-ron, con-leche, lean4lean and Lean's own replay"
edit(R, [
 ("and the statement comparison and axiom check of the toolchain's `lake comparator` passed. What stays:",
  "and the statement comparison and axiom check of the toolchain's `lake comparator` passed. On a mechanically shortened copy (comments and blank lines removed, 112,827 to 76,159 lines) the whole chain of the comparator's kernels (" + chain + ") ran through and the comparator " + fin + ". What stays:"),
 ("A challenge export with one numeral of a statement changed (the 2 of the critical line 1/2) is rejected as well (\"Const does not match between challenge and target 'PrimitiveDirichletLZerosOnLine'\"). `KERNEL_CHECK.md` section 4. |",
  "A challenge export with one numeral of a statement changed (the 2 of the critical line 1/2) is rejected as well (\"Const does not match between challenge and target 'PrimitiveDirichletLZerosOnLine'\"). A second run from export files, on the compacter copy, ran through every kernel (" + chain + ") and the comparator " + fin + ". `KERNEL_CHECK.md` section 4. |"),
 ("On its own export, the comparator's statement comparison and axiom check passed and nanoda 0.4.33, nanoda 0.4.19, con-ron and con-leche accepted; lean4lean and Lean's plain replay were still running at the time of this commit. |",
  "All 99 lines come from the module doc comments of eight modules: deleting only the module doc of those eight files reproduces them (`results/comment_bisect.txt`). On its own export the full comparator chain ran through (statement comparison and axiom check, then " + chain + ") and the comparator " + fin + ". |"),
])
edit(H, [
 ("(kept current; last updated 2026-12-06, interim)", "(kept current; last updated 2026-12-06)"),
 ("Compacter copy (comments stripped, -32.5 % lines) builds, same axioms, its export differs from the original's in 99 of 94.9 M lines (names only) and is accepted by the same kernels; dead-code removal does not work.",
  "Compacter copy (comments stripped, -32.5 % lines; sent to the user as a tarball) builds, same axioms, its export differs from the original's in 99 of 94.9 M lines (names only, caused by the module doc comments of eight modules); the full `lake comparator` chain on it (" + chain + ") " + fin + "; dead-code removal does not work."),
 ("Nothing needs resuming except what `riemann-lean/KERNEL_CHECK.md` marks as pending.", "Nothing needs resuming."),
])
edit(S, [
 ("Large exports: stream them through `sha256sum` instead of keeping them (disk is a fixed allowance, `df` misleads).",
  "Large exports: stream them through `sha256sum` instead of keeping them (disk is a fixed allowance, `df` misleads). Before relaunching a background batch, check with `pgrep -af` that the first launch is not still running: I started the same batch twice, both runners wrote the same output files, and the mixed results had to be thrown away and redone."),
])
print('docs updated')
