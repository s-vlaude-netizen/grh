# Readable edition, v0

The code of [`../shortest`](../shortest/), token for token, with the authors' documentation put back: **6,177 of their 6,182 doc comments** (on declarations) and the **module doc
of every file** that has one upstream. Nothing else changed: no renaming, no new lemmas, no layout change. It is the shortest edition's text plus the explanations that
the shortening had removed; the next steps (functional names, extracted lemmas, a longer map) are listed at the end.

## How to read it

1. **What is claimed.** Read `src/Statements.lean` (it imports only Mathlib), the five statements in `src/Main.lean`, and the axioms `#print axioms` reports
   (`propext`, `Classical.choice`, `Quot.sound`). Everything else lives inside the proof.
2. **Order of reading.** [`GUIDE.md`](GUIDE.md) is the authors' guide to the compact edition (unchanged copy): the three main theorems A, B, C, the folders, the letters `P`, `D`, `x`, `m`, ...
   [`MAP.md`](MAP.md) is generated from the module docs and the imports (`proofmap.py`): the files below `Main` with the size of what each one needs, and a table of 292 strands.
   [`REFERENCES.md`](REFERENCES.md) lists the literature behind the files (unchanged copy).
3. **Each file** opens with a module doc: the part of the proof it belongs to (`Part of: ...`, `Known result: ...`, `Set-up for this proof: ...`) and `This file: ...`.
   56.5 % of the declarations carry a doc comment, in the authors' words; the rest are plain.

## What the numbers say

`readability.py` counts documentation, the size of declarations, layout and names (files that `Main` reaches, comments blanked except for the documentation columns):

| edition | with doc comment % | files with module doc % | doc chars per 100 code chars | decl length median | decl length p90 | longest decl | lines over 100 chars % | mean name length | names with a surname % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| authors' compact | 56.5 | 99.9 | 26.3 | 3 | 14 | 155 | 0.1 | 20.1 | 10.4 |
| `../shortest` | 0.0 | 0.0 | 0.0 | 3 | 14 | 155 | 0.1 | 20.1 | 10.4 |
| readable v0 | 56.5 | 99.9 | 26.4 | 3 | 14 | 155 | 0.1 | 20.1 | 10.4 |

Declaration length is in code lines up to the next declaration. The tool has no verdict on readability; it says that this edition reads like the authors' compact edition,
and that it still has long declarations (155 lines at most) and 10 % names with a surname.

## How it was made and checked

```
python3 riemann-lean/compact-tools/restore_docs.py BASE OURS THEIRS OUT
```
with `BASE` the comment-free tree both come from (`grh-compacter`), `OURS` the shortest edition's `src`, `THEIRS` the authors' compact `src`: a three-way merge per file, then a second pass that puts a doc
comment in front of every declaration that lacks one but has one upstream under the same keyword and name, then a check that the tokens, once comments are removed, are exactly those of
`OURS` (all 794 files passed; 0 fell back). Doc comments that no longer sit in front of a declaration after the shortening were dropped (6).

**Status of the proof check (docs-only stage, "v0", 2026-12-11):** `edition_chain.sh` built this tree with the pinned Lean and Mathlib (793 modules, exit code 0, no errors),
`lake build Challenge` passed, and the five theorems depend only on `propext`, `Classical.choice` and `Quot.sound`. The export of `Challenge` is byte-identical to the shortest edition's
(`20eb99a0…`); the export of `Main` is not (`5cfbe57f…` against `4ea53551…`), so this stage inherits no kernel verdict and was not sent through the kernels itself. Reason: the exported constants depend on the source text (byte offsets inside `match` annotations, numbering of auxiliary names), which the documentation changes (details and tests in
[`../../notes/LAYOUT_AND_EXPORT.md`](../../notes/LAYOUT_AND_EXPORT.md)). Checked so far: the code lines of all 794 files equal the shortest edition's (comments blanked; 3 whitespace-only
differences) and the referenced constants of all 794 modules are the same; in 20 modules recompiled from this tree, 17 have identical constants and 3 differ in those annotations and
numbers. That is evidence, not a proof of equality. The edition to cite is the next stage, with the functional names; it gets its own six-kernel run.

## Next

- functional names with an alias table (`../../notes/NAMING.md`), applied to the proof's own declarations,
- shared lemmas extracted from repeated proof steps, with a proof map that follows them,
- documentation for the 43 % of declarations that have none, starting with those on the path from `Main`.

Licence and attribution: Apache 2.0, see `LICENSE`, `NOTICE`, `ATTRIBUTION.md` (as in the authors' edition; they are Anthropic's, not ours).
