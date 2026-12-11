# Comments and layout reach the export (found 2026-12-11)

**Finding.** The exported constants, which are what the six kernels see, depend on the text of the source files and not only on the proof: adding doc comments to a tree whose code is
unchanged gave a different export of `Main` (`5cfbe57f…` against `4ea53551…`), while the export of `Challenge` stayed the same (`20eb99a0…`). The kernels are not affected in any way that
matters (an annotation is ignored by the kernel), but the hash is no longer a certificate that two trees contain the same proof.

**What was measured** (Lean 4.35.0, Mathlib `56a00585`, the round-3 tree against the readable tree, which has the same code and the authors' doc comments):

| test | result |
|---|---|
| Recompile a module with the setup file Lake saved for it (`--setup`), twice | byte-identical to each other and to the Lake-built `.olean` (3 modules, one with 34 theorems, async elaboration on): builds are reproducible |
| Same, with the profiler flags of the v0 lakefile | constants identical (4 modules) |
| Code lines of all 794 files, comments blanked | identical, except 3 whitespace-only differences (two inline doc comments move a declaration to another column) |
| Constants referenced by each of the 794 modules (`.ilean`), definition flags, usage counts | identical |
| Constants of 20 modules recompiled from the readable tree against the round-3 build (`compare_variant_modules.sh`, without `mdata`) | 17 identical, 3 differ |

**Where the difference sits** (the 3 modules):
- `match` helper definitions (`foo.match_3`) carry the byte offsets of the pattern in an `mdata` annotation: `DataValue.ofSyntax (Syntax.node (SourceInfo.synthetic {byteIdx := 5012} …)))`,
  and `6680` once the comments are in. The kernel treats `mdata` as transparent.
- Auto-parameter syntax constants (`_private.<Module>.0._auto_N`) store `Syntax` data.
- The numbering of auxiliary constants moves: `_auto_30` becomes `_auto_31`, `_proof_1_18` and `_simp_1_1` appear under other numbers. The cause is not found: the same source compiles
  deterministically (two builds, byte-identical), and only the added comments change the numbering.

**Consequences.**
1. An edition inherits an earlier kernel verdict only if its export is byte-identical, which in practice means byte-identical source text. Every edition with other comments or layout (readable, fast, packed
   line-score variants) gets its own kernel run. The challenge's CI replays every entry itself in any case.
2. "The export is the same" is a stricter statement than "the proof is the same". For the second one this repository relies on the token comparison (`tokenscore.py`), the line comparison above, and
   `compare_variant_modules.sh` (constants of a module recompiled from a variant source against the finished build; it reports the kind of difference listed here, which has to be read, not just counted).
3. Open: why comments shift the numbering of auxiliary names. A tool that proves equality up to these annotations and renumbering would turn the second statement into a check.

Tools: `riemann-lean/compact-tools/ConstDump.lean`, `compare_variant_modules.sh` (in the `math` repository).
