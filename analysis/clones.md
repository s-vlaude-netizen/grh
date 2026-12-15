# Clone survey of the record tree: is there copy-and-paste to factor out?

Question (2026-12-15): did software-engineering methods such as finding repeated patterns or exact line sequences, which could become a lemma or a function, shorten the proof, and if not, try more.

Short answer: the tree has almost no repeated text to factor out. The authors' compaction (and our own earlier rounds) already removed it. What is left is at most a few tenths of a percent, and most of that is not extractable.

Tree measured: the verified round-3 tree (`editions/shortest`, 794 files, 4,494,809 non-whitespace characters, 66,568 non-blank lines inside declarations). Tool: `compact-tools/clones.py` (modes `lines`, `decls`, `binders`), `repeats.py`, `shape_repeats.py`. All of this is text analysis; nothing was compiled.

## 1. Exact and same-shape line sequences

A block of consecutive lines, indentation ignored, occurring at least twice inside declarations ("shape" = identifiers and numerals replaced by a placeholder).

| block length (lines) | exact: repeated windows | exact: characters | shape: repeated windows | shape: characters | shape: share | shape: bound for the saving |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 76 | 5,072 | 0.12 % | 2,819 chars (0.07 %) |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4, 6, 10 | 0 | 0 | 0 | 0 | 0 | 0 |

Of 66,568 lines in declarations, 66,331 are distinct. Only 112 distinct lines occur more than once (349 occurrences), and they are single tactics: `simp` and `grind` (18 each), `gcongr` (12), `rfl` (10), `congr!` and `aesop` (9 each), `by_contra` (7), `instance :` (8).

## 2. Near-duplicate declarations (type-3 clones)

4,598 declarations of at least 60 tokens (1,179,864 tokens). Every declaration is turned into the set of its 8-token shingles over the shape token stream; two declarations are clone candidates when the Jaccard similarity of the sets is high. Clusters are connected components.

| Jaccard threshold | clusters | members | ideal saving (tokens) | realistic saving (tokens, minus 25 per call) |
|---:|---:|---:|---:|---:|
| 0.9 | 0 | 0 | 0 | 0 |
| 0.7 | 1 | 2 | 68 (0.006 %) | 43 |
| 0.5 | 1 | 2 | 68 (0.006 %) | 43 |

The one pair is two instances of 68 tokens in `Lib/Cohomology/Hodge/CupProduct.lean`. The detector was tested on planted copies of real declarations (variables renamed, a fifth of the lines removed, tactics swapped): it found all three planted groups, at all three thresholds, so the empty result is a property of the tree.

## 3. Exact repeated token windows (upper bound for any extraction)

From `repeats.py`; the windows include the `import` and `open` lines, which repeat across files and cannot be extracted without merging files.

| window (tokens) | occurrences at least | characters covered |
|---:|---:|---:|
| 16 | 3 | 0.91 % |
| 16 | 2 | 2.19 % |
| 24 | 2 | 0.83 % |
| 40 | 2 | 0.22 % |

Even if every repeated window could be turned into one lemma or macro, at most about half of this could go: one copy has to stay and each use costs a call. The shape-level windows (identifiers erased) cover far more (22.6 % of the tokens at 16 tokens, 5.3 % at 24, 0.86 % at 40), but the short ones are lists of lemma names and binder lists with the same punctuation, not repeated reasoning; the long ones vanish quickly.

## 4. Repeated runs of binders in statements

10,610 declaration headers hold 21,444 binders (156,538 tokens, about 10.5 % of the text). Runs of at least two binders that occur at least five times with the same identifiers:

| run length | kinds | tokens in them | bound for the saving |
|---:|---:|---:|---:|
| 2 | 95 | 6,163 | 5,617 tokens (0.38 %) |
| 3 | 19 | 1,888 | 1,676 tokens (0.11 %) |
| 4 | 2 | 296 | 265 tokens (0.02 %) |

The most frequent: `[Field E] [CMType E]` (73 times), `[Field E] [NumberField E]` (36), `[Field E] [CMType E] [WeilData E]` (28), `{E} [Field E]` (40). The authors already moved shared binders into `variable` lines (1,910 of them); what is left would need new bundled classes with instances (a `class` that extends the four structures, plus an instance from the parts) and risks instance-resolution trouble, for at most 0.38 %.

## 5. What this says

* There is no cheap pattern-extraction gain: the largest bound in this note is 0.38 %, and the realistic part is much smaller than the bound.
* Repeats are not the only kind of duplication: a lemma whose statement is an instance of another lemma needs no text match. That is the semantic scan in `compact-tools/Specialise.lean` (section 6, filled in when the run finishes).
* The test-driven loop that protects every refactoring already exists: the build plus `lake comparator` against the unchanged `Challenge` statements, the allowed axioms and six kernels; per-edit tests are single-module compiles (`golf.py`).
